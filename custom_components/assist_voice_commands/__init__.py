"""Install the Assist Voice Commands catalog and user-defined requests."""

import asyncio
import logging
from collections.abc import Callable
from dataclasses import dataclass, field
from functools import partial
from typing import Any

from aiohttp import ClientError, ClientTimeout
from hassil.recognize import RecognizeResult
from homeassistant.components.conversation.agent_manager import get_agent_manager
from homeassistant.components.conversation.models import ConversationInput
from homeassistant.config_entries import ConfigEntry
from homeassistant.const import ATTR_ENTITY_ID, STATE_ON
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import ConfigEntryError, HomeAssistantError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers import entity_registry as er
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.script import SCRIPT_MODE_PARALLEL, Script
from homeassistant.helpers.template import Template

from .catalog import (
    Catalog,
    async_load_catalog,
    normalize_sentence,
    spoken_slots,
    with_polite_wording,
)
from .const import DOMAIN, SETTINGS, SUBENTRY_ALIAS, SUBENTRY_COMMAND

_LOGGER = logging.getLogger(__name__)


@dataclass(slots=True)
class Runtime:
    """Track sentence registrations and their Home Assistant scripts."""

    removers: list[Callable[[], None]] = field(default_factory=list)
    scripts: list[Script] = field(default_factory=list)
    custom_sentences: set[str] = field(default_factory=set)
    active: bool = True

    async def async_unload(self) -> None:
        """Remove sentences before shutting down their actions."""
        self.active = False
        for remove in reversed(self.removers):
            remove()
        await asyncio.gather(*(script.async_unload() for script in self.scripts))


type AssistVoiceConfigEntry = ConfigEntry[Runtime]


@dataclass(frozen=True, slots=True)
class Lookup:
    """Fetch a dictionary or Wikipedia result for a single request."""

    slot: str
    response_variable: str
    url: Template
    headers: dict[str, str]
    timeout: ClientTimeout

    async def async_fetch(
        self, hass: HomeAssistant, slots: dict[str, Any]
    ) -> dict[str, Any]:
        """Return the same response fields as the original REST commands."""
        term = slots[self.slot]
        if self.slot == "word":
            term = term.lower()
        url = self.url.async_render({self.slot: term}, parse_result=False)
        session = async_get_clientsession(hass)
        try:
            async with session.get(
                url, headers=self.headers, timeout=self.timeout, allow_redirects=False
            ) as response:
                content = await response.json() if response.status == 200 else None
                return {"status": response.status, "content": content}
        except (ClientError, TimeoutError, ValueError):
            return {}


async def async_setup_entry(hass: HomeAssistant, entry: AssistVoiceConfigEntry) -> bool:
    """Set up the built-in catalog and the integration's saved commands."""
    catalog = await async_load_catalog(hass)
    registry = er.async_get(hass)
    for group in catalog.groups:
        entity_id = registry.async_get_entity_id(
            "automation", "automation", group["id"]
        )
        if entity_id and hass.states.is_state(entity_id, STATE_ON):
            raise ConfigEntryError(
                translation_domain=DOMAIN, translation_key="legacy_automations_active"
            )

    aliases: dict[str, list[str]] = {}
    for subentry in entry.get_subentries_of_type(SUBENTRY_ALIAS):
        if preset := catalog.presets.get(subentry.data["preset"]):
            aliases.setdefault(preset.key, []).extend(
                preset.expand_alias(phrase) for phrase in subentry.data["phrases"]
            )
        else:
            _LOGGER.warning("Preset for voice alias %s is unavailable", subentry.title)

    custom_commands = entry.get_subentries_of_type(SUBENTRY_COMMAND)
    runtime = Runtime(
        custom_sentences={
            normalize_sentence(phrase)
            for subentry in custom_commands
            for phrase in subentry.data["phrases"]
        }
    )
    agent_manager = get_agent_manager(hass)
    try:
        for group in catalog.groups:
            script, lookup = _create_script(hass, entry, catalog, group)
            runtime.scripts.append(script)
            for preset in catalog.for_group(group):
                runtime.removers.append(
                    agent_manager.register_trigger(
                        sentences=with_polite_wording(
                            (*preset.sentences, *aliases.get(preset.key, ()))
                        ),
                        trigger_callback=partial(
                            _async_run_request,
                            hass,
                            runtime,
                            script,
                            preset.request_id,
                            lookup,
                        ),
                    )
                )

        for subentry in custom_commands:
            runtime.removers.append(
                agent_manager.register_trigger(
                    sentences=list(subentry.data["phrases"]),
                    trigger_callback=partial(
                        _async_run_custom_command,
                        hass,
                        subentry.data.get("script"),
                        subentry.data.get("response"),
                    ),
                )
            )
    except (Exception, asyncio.CancelledError):
        await runtime.async_unload()
        raise

    entry.runtime_data = runtime
    entry.async_on_unload(entry.add_update_listener(_async_reload_entry))
    return True


def _create_script(
    hass: HomeAssistant,
    entry: AssistVoiceConfigEntry,
    catalog: Catalog,
    group: dict[str, Any],
) -> tuple[Script, Lookup | None]:
    """Reuse the package's response templates and Home Assistant actions."""
    actions = []
    lookup = None
    for action in group["actions"]:
        service = action.get("action", "")
        if service.startswith("rest_command."):
            request = catalog.lookups[service.split(".", 1)[1]]
            lookup = Lookup(
                slot=next(iter(action["data"])),
                response_variable=action["response_variable"],
                url=Template(request["url"], hass),
                headers=request.get("headers", {}),
                timeout=ClientTimeout(total=request["timeout"]),
            )
        else:
            actions.append(action)

    variables = dict(group.get("variables", {}))
    for key in (*SETTINGS, "sensor_label", "low_battery_percent"):
        if key in variables and key in entry.data:
            variables[key] = entry.data[key]
            if key in SETTINGS and (
                entity := er.async_get(hass).async_get(entry.data[key])
            ):
                variables[key] = entity.entity_id

    return (
        Script(
            hass,
            cv.SCRIPT_SCHEMA(actions),
            group["alias"],
            DOMAIN,
            script_mode=group.get("mode", SCRIPT_MODE_PARALLEL),
            variables=cv.SCRIPT_VARIABLES_SCHEMA(variables),
        ),
        lookup,
    )


async def _async_run_request(
    hass: HomeAssistant,
    runtime: Runtime,
    script: Script,
    request_id: str,
    lookup: Lookup | None,
    user_input: ConversationInput,
    result: RecognizeResult,
) -> str | None:
    """Run the bundled script with the values captured by Assist."""
    if normalize_sentence(user_input.text) in runtime.custom_sentences:
        return None
    slots = spoken_slots(result)
    variables = {"trigger": {"id": request_id, "slots": slots}}
    try:
        if lookup is not None:
            variables[lookup.response_variable] = await lookup.async_fetch(hass, slots)
        if not runtime.active:
            return None
        response = await script.async_run(variables, context=user_input.context)
    except HomeAssistantError:
        _LOGGER.exception("Unable to run voice request %s", request_id)
        return "I couldn't complete that voice request."
    if response and isinstance(response.conversation_response, str):
        return response.conversation_response
    return None


async def _async_run_custom_command(
    hass: HomeAssistant,
    script_entity: str | None,
    response: str | None,
    user_input: ConversationInput,
    _result: RecognizeResult,
) -> str:
    """Run the selected script and return the configured spoken reply."""
    if script_entity:
        if entity := er.async_get(hass).async_get(script_entity):
            script_entity = entity.entity_id
        if (state := hass.states.get(script_entity)) is None or state.state in (
            "unavailable",
            "unknown",
        ):
            return "That Home Assistant script is unavailable."
        try:
            await hass.services.async_call(
                "script",
                "turn_on",
                {ATTR_ENTITY_ID: script_entity},
                blocking=True,
                context=user_input.context,
            )
        except HomeAssistantError:
            _LOGGER.exception("Unable to start voice command script %s", script_entity)
            return "I couldn't start that Home Assistant script."
    return response or "Done."


async def _async_reload_entry(
    hass: HomeAssistant, entry: AssistVoiceConfigEntry
) -> None:
    """Apply settings and voice command edits immediately."""
    await hass.config_entries.async_reload(entry.entry_id)


async def async_unload_entry(
    hass: HomeAssistant, entry: AssistVoiceConfigEntry
) -> bool:
    """Unload the integration's voice requests."""
    await entry.runtime_data.async_unload()
    return True

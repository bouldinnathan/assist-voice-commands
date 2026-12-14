"""Set up Assist Voice Commands and manage voice request subentries."""

from typing import Any

import probatio
from hassil.util import normalize_text, remove_punctuation
from homeassistant.components.conversation.trigger import TRIGGER_SCHEMA
from homeassistant.config_entries import (
    ConfigEntry,
    ConfigFlow,
    ConfigFlowResult,
    ConfigSubentry,
    ConfigSubentryFlow,
    SubentryFlowResult,
)
from homeassistant.core import callback
from homeassistant.helpers.selector import (
    EntitySelector,
    NumberSelector,
    SelectSelector,
    TextSelector,
)

from .catalog import SENTENCE_SLOT_PATTERN, SLOT_PATTERN, Catalog, async_load_catalog
from .const import DOMAIN, SETTINGS, SUBENTRY_ALIAS, SUBENTRY_COMMAND, TITLE

SETTINGS_SCHEMA = probatio.Schema(
    {
        **{
            probatio.Optional(key): EntitySelector({"domain": domain})
            for key, domain in SETTINGS.items()
        },
        probatio.Optional("sensor_label", default="Assist status"): TextSelector(),
        probatio.Optional("low_battery_percent", default=20): NumberSelector(
            {"min": 0, "max": 100, "step": 1, "unit_of_measurement": "%"}
        ),
    }
)


class AssistVoiceCommandsFlow(ConfigFlow, domain=DOMAIN):
    """Configure the entities used by built-in voice requests."""

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Create a single integration entry."""
        self._async_abort_entries_match({})
        if user_input is not None:
            return self.async_create_entry(title=TITLE, data=user_input)
        return self.async_show_form(step_id="user", data_schema=SETTINGS_SCHEMA)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> ConfigFlowResult:
        """Update the entities and other integration settings."""
        entry = self._get_reconfigure_entry()
        if user_input is not None:
            return self.async_update_and_abort(entry, data=user_input)
        return self.async_show_form(
            step_id="reconfigure",
            data_schema=self.add_suggested_values_to_schema(
                SETTINGS_SCHEMA, entry.data
            ),
        )

    @classmethod
    @callback
    def async_get_supported_subentry_types(
        cls, config_entry: ConfigEntry
    ) -> dict[str, type[ConfigSubentryFlow]]:
        """Expose command and phrase management on the integration page."""
        return {SUBENTRY_COMMAND: VoiceRequestFlow, SUBENTRY_ALIAS: VoiceRequestFlow}


class VoiceRequestFlow(ConfigSubentryFlow):
    """Add a new voice command or add phrases to an existing request."""

    async def async_step_user(
        self, user_input: dict[str, Any] | None = None
    ) -> SubentryFlowResult:
        """Add a new command or alias."""
        return await self._async_form("user", user_input)

    async def async_step_reconfigure(
        self, user_input: dict[str, Any] | None = None
    ) -> SubentryFlowResult:
        """Edit a saved command or alias."""
        return await self._async_form("reconfigure", user_input)

    async def _async_form(
        self, step: str, user_input: dict[str, Any] | None
    ) -> SubentryFlowResult:
        """Build the correct form and validate phrases before saving."""
        entry = self._get_entry()
        existing = self._get_reconfigure_subentry() if step == "reconfigure" else None
        catalog = await async_load_catalog(self.hass)
        alias = self.handler[1] == SUBENTRY_ALIAS

        if alias:
            fields = {
                probatio.Required("preset"): SelectSelector(
                    {
                        "options": [
                            {"value": preset.key, "label": preset.name}
                            for preset in sorted(
                                catalog.presets.values(), key=lambda preset: preset.name
                            )
                        ]
                    }
                ),
            }
        else:
            fields = {
                probatio.Optional("response"): TextSelector({"multiline": True}),
                probatio.Optional("script"): EntitySelector({"domain": "script"}),
            }
        schema = probatio.Schema(
            {
                probatio.Required("name"): TextSelector(),
                probatio.Required("phrases"): TextSelector({"multiline": True}),
                **fields,
            }
        )

        errors = {}
        suggested: dict[str, Any] = {}
        if existing:
            suggested.update(existing.data)
            suggested["phrases"] = "\n".join(existing.data["phrases"])
        if user_input is not None:
            suggested = dict(user_input)
            phrases = [
                line.strip()
                for line in user_input["phrases"].splitlines()
                if line.strip()
            ]
            name = user_input["name"].strip()
            if not name:
                errors["name"] = "empty_name"
            if (
                phrase_error := self._validate_phrases(
                    phrases, user_input, catalog, entry, existing
                )
            ) is not None:
                errors["phrases"] = phrase_error
            response = user_input.get("response", "").strip()
            script = user_input.get("script")
            if not alias and not (response or script):
                errors["base"] = "missing_action"

            if not errors:
                data = {"name": name, "phrases": phrases}
                if alias:
                    data["preset"] = user_input["preset"]
                else:
                    if response:
                        data["response"] = response
                    if script:
                        data["script"] = script
                if existing:
                    return self.async_update_and_abort(
                        entry, existing, title=name, data=data
                    )
                return self.async_create_entry(title=name, data=data)

        return self.async_show_form(
            step_id=step,
            data_schema=self.add_suggested_values_to_schema(schema, suggested),
            errors=errors,
        )

    def _validate_phrases(
        self,
        phrases: list[str],
        user_input: dict[str, Any],
        catalog: Catalog,
        entry: ConfigEntry,
        existing: ConfigSubentry | None,
    ) -> str | None:
        """Prevent duplicate phrases and require the preset's wildcard slots."""
        preset = (
            catalog.presets[user_input["preset"]]
            if self.handler[1] == SUBENTRY_ALIAS
            else None
        )
        expected_slots = set(preset.slots) if preset else set()
        if any(
            set(SLOT_PATTERN.findall(phrase)) != expected_slots
            or any(char in SLOT_PATTERN.sub("", phrase) for char in "[]{}()|<>;")
            for phrase in phrases
        ):
            return "wrong_slots" if expected_slots else "invalid_phrase"
        try:
            TRIGGER_SCHEMA(
                {
                    "platform": "conversation",
                    "command": [preset.expand_alias(phrase) for phrase in phrases]
                    if preset
                    else phrases,
                }
            )
        except probatio.Invalid:
            return "invalid_phrase"

        used = {
            _phrase_key(phrase)
            for preset in catalog.presets.values()
            for phrase in preset.sentences
        }
        used.update(
            _phrase_key(phrase)
            for subentry in entry.subentries.values()
            if subentry is not existing
            for phrase in subentry.data["phrases"]
        )
        for phrase in phrases:
            key = _phrase_key(phrase)
            if key in used:
                return "duplicate_phrase"
            used.add(key)
        return None


def _phrase_key(text: str) -> str:
    """Normalize phrase matching for duplicate detection."""
    text = SENTENCE_SLOT_PATTERN.sub(r"{\1}", text)
    return normalize_text(remove_punctuation(text)).casefold()

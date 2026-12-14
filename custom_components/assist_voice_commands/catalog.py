"""Load the shared voice command catalog and derive its editable presets."""

import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from homeassistant.core import HomeAssistant
from homeassistant.util.yaml.loader import load_yaml_dict

CATALOG_FILE = Path(__file__).with_name("assist_voice_commands.yaml")
SLOT_PATTERN = re.compile(r"\{([a-z_][a-z0-9_]*)\}")
SENTENCE_SLOT_PATTERN = re.compile(r"\{(?:\d+\.\.\d+:)?([a-z_][a-z0-9_]*)\}")


@dataclass(frozen=True, slots=True)
class Preset:
    """A voice request handled by a bundled script."""

    key: str
    request_id: str
    name: str
    sentences: tuple[str, ...]

    @property
    def slots(self) -> dict[str, str]:
        """Return the syntax used for each wildcard or number slot."""
        return {
            match[1]: match[0]
            for match in SENTENCE_SLOT_PATTERN.finditer(self.sentences[0])
        }

    def expand_alias(self, phrase: str) -> str:
        """Give aliases the same number ranges as their bundled request."""
        slots = self.slots
        return SLOT_PATTERN.sub(lambda match: slots.get(match[1], match[0]), phrase)


@dataclass(frozen=True, slots=True)
class Catalog:
    """Definitions shared by the original YAML package and this integration."""

    groups: list[dict[str, Any]]
    lookups: dict[str, dict[str, Any]]
    presets: dict[str, Preset]

    def for_group(self, group: dict[str, Any]) -> list[Preset]:
        """Get all requests that use one bundled script."""
        return [
            self.presets[f"{group['id']}.{trigger['id']}"]
            for trigger in group["triggers"]
        ]


def load_catalog() -> Catalog:
    """Read the packaged definitions from disk."""
    config = load_yaml_dict(CATALOG_FILE)
    groups = config["automation"]
    presets = {}
    for group in groups:
        for trigger in group["triggers"]:
            key = f"{group['id']}.{trigger['id']}"
            presets[key] = Preset(
                key, trigger["id"], trigger["alias"], tuple(trigger["command"])
            )
    return Catalog(groups, config["rest_command"], presets)


async def async_load_catalog(hass: HomeAssistant) -> Catalog:
    """Load the catalog off the event loop."""
    return await hass.async_add_executor_job(load_catalog)

"""Load the shared voice command catalog and derive its editable presets."""

import re
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from hassil.recognize import RecognizeResult
from hassil.util import normalize_text, remove_punctuation
from homeassistant.core import HomeAssistant
from homeassistant.util.yaml.loader import load_yaml_dict

CATALOG_FILE = Path(__file__).with_name("assist_voice_commands.yaml")
SLOT_PATTERN = re.compile(r"\{([a-z_][a-z0-9_]*)\}")
SENTENCE_SLOT_PATTERN = re.compile(r"\{(?:\d+\.\.\d+:)?([a-z_][a-z0-9_]*)\}")
_TRAILING_WILDCARD = re.compile(SLOT_PATTERN.pattern + r"$")
_POLITE_OPENING = "[(please|(can|could|would|will) you [please])]"
_POLITE_ENDING = "(for me please|please for me|please|for me)"
_TRAILING_COURTESY = re.compile(rf"\s+{_POLITE_ENDING}$", re.IGNORECASE)


def normalize_sentence(text: str) -> str:
    """Compare sentences using Assist's text normalization."""
    return normalize_text(remove_punctuation(text)).casefold()


def with_polite_wording(sentences: Iterable[str]) -> list[str]:
    """Allow conversational wording without competing for a wildcard's last word."""
    return [
        f"{_POLITE_OPENING} {sentence}"
        + ("" if _TRAILING_WILDCARD.search(sentence) else f" [{_POLITE_ENDING}]")
        for sentence in dict.fromkeys(sentences)
    ]


def spoken_slots(result: RecognizeResult) -> dict[str, Any]:
    """Remove a polite closing from a final lookup while preserving task titles."""
    slots = {
        name: entity.value.strip() if isinstance(entity.value, str) else entity.value
        for name, entity in result.entities.items()
    }
    sentence = result.intent_sentence.text if result.intent_sentence else None
    if sentence and (wildcard := _TRAILING_WILDCARD.search(sentence)):
        name = wildcard[1]
        if name != "item" and isinstance(value := slots.get(name), str):
            slots[name] = _TRAILING_COURTESY.sub("", value) or value
    return slots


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

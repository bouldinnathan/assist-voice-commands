"""Check phrase routing and captured values with Home Assistant's recognizer."""

from unittest import TestCase

from hassil import Intents, recognize_all

from custom_components.assist_voice_commands.catalog import (
    SLOT_PATTERN,
    load_catalog,
    spoken_slots,
    with_polite_wording,
)


class VoicePhraseTests(TestCase):
    @classmethod
    def setUpClass(cls):
        catalog = load_catalog()
        phrases = {
            key: with_polite_wording(preset.sentences)
            for key, preset in catalog.presets.items()
        }
        cls.intents = Intents.from_dict(
            {
                "language": "en",
                "intents": {
                    key: {"data": [{"sentences": sentences}]}
                    for key, sentences in phrases.items()
                },
                "lists": {
                    slot: {"wildcard": True}
                    for sentences in phrases.values()
                    for sentence in sentences
                    for slot in SLOT_PATTERN.findall(sentence)
                },
            }
        )

    def test_polite_wording_routes_to_one_request(self):
        examples = (
            ("Weather tomorrow?", "weather_forecast.tomorrow_summary", {}),
            (
                "Could you please show me what's on my calendar today?",
                "calendar.today_agenda",
                {},
            ),
            (
                "Would you start a five minute home timer for me?",
                "home_timer.start_minutes",
                {"minutes": 5},
            ),
            (
                "Could you please read the humidity in the living room?",
                "home_sensors.room_humidity",
                {"room": "the living room"},
            ),
            (
                "Please tell me how to use NATO to spell coffee",
                "spelling.nato",
                {"word": "coffee"},
            ),
        )
        for phrase, preset, slots in examples:
            with self.subTest(phrase=phrase):
                self.assert_single_request(phrase, preset, slots)

    def test_wording_does_not_change_the_spoken_values(self):
        examples = (
            (
                "Spell out the word Mississippi for me, please",
                "spelling.spell",
                {"word": "Mississippi"},
            ),
            ("Spell the word please", "spelling.spell", {"word": "please"}),
            (
                "Look up the definition of resilient for me",
                "dictionary.definition",
                {"word": "resilient"},
            ),
            (
                "Could you please look up Please Please Me on Wikipedia?",
                "wikipedia.summary",
                {"topic": "Please Please Me"},
            ),
            (
                "Please add a task called say please",
                "shopping.task_add",
                {"item": "say please"},
            ),
            (
                "Could you add buy batteries to my to-do list, please?",
                "shopping.task_add",
                {"item": "buy batteries"},
            ),
        )
        for phrase, preset, slots in examples:
            with self.subTest(phrase=phrase):
                self.assert_single_request(phrase, preset, slots)

    def test_everyday_questions(self):
        examples = (
            (
                "Do I need an umbrella tomorrow?",
                "weather_forecast.tomorrow_precipitation",
                {},
            ),
            ("When will it rain next?", "weather_forecast.next_rain", {}),
            ("What am I doing tomorrow morning?", "calendar.tomorrow_morning", {}),
            ("What's due tomorrow?", "shopping.task_due_tomorrow", {}),
            (
                "Is milk already on my shopping list?",
                "shopping.contains",
                {"item": "milk"},
            ),
            (
                "Is buy batteries on my task list?",
                "shopping.task_contains",
                {"item": "buy batteries"},
            ),
            ("How do you spell the name Julia?", "spelling.spell", {"word": "Julia"}),
            (
                "What time will it be in twenty minutes?",
                "date.minutes_ahead",
                {"minutes": 20},
            ),
            ("How many tablespoons are in half a cup?", "conversions.half", {}),
            (
                "Convert 350 degrees Fahrenheit to Celsius",
                "conversions.fahrenheit",
                {"degrees": 350},
            ),
        )
        for phrase, preset, slots in examples:
            with self.subTest(phrase=phrase):
                self.assert_single_request(phrase, preset, slots)

    def assert_single_request(self, phrase, preset, slots):
        results = list(recognize_all(phrase, self.intents))
        self.assertEqual(
            {result.intent.name for result in results}, {f"assist_voice_{preset}"}
        )
        self.assertEqual(spoken_slots(results[0]), slots)

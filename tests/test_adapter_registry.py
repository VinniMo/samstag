import unittest
from unittest.mock import patch

from samstag.collection.adapters import registry
from samstag.collection.registry import SOURCES


class AdapterRegistryTests(unittest.TestCase):
    def test_registry_is_explicit_and_matches_the_configured_families(self):
        expected = {
            **dict.fromkeys(
                ("SRC_L001", "SRC_L002", "SRC_L003", "SRC_L006", "SRC_L007", "SRC_E006"),
                "samstag.collection.adapters.venues:collect_venue",
            ),
            **dict.fromkeys(
                (
                    "SRC_L004", "SRC_L005", "SRC_N001", "S020", "SRC_E002", "SRC_E005",
                    "SRC_L028", "SRC_E014", "SRC_L019", "SRC_L029", "SRC_L023", "SRC_E007",
                ),
                "samstag.collection.adapters.expanded:collect_expanded",
            ),
            **dict.fromkeys(
                ("SRC_L009", "SRC_N019", "SRC_B008", "SRC_B019", "SRC_L018"),
                "samstag.collection.adapters.programme:collect_programme",
            ),
            **dict.fromkeys(
                ("SRC_E001", "SRC_B001", "SRC_B002", "SRC_B006"),
                "samstag.collection.adapters.bars:collect_bar",
            ),
            **dict.fromkeys(
                ("SRC_B007", "SRC_B023"),
                "samstag.collection.adapters.hango:collect_hango",
            ),
        }
        self.assertEqual(registry.ADAPTER_TARGETS, expected)

    def test_every_registered_identifier_exists_and_is_enabled(self):
        configured = {source["id"]: source for source in SOURCES}
        self.assertTrue(set(registry.ADAPTER_TARGETS) <= set(configured))
        self.assertTrue(all(configured[source_id]["enabled"] for source_id in registry.ADAPTER_TARGETS))

    def test_resolution_is_dynamic_and_unknown_sources_use_generic_parsers(self):
        marker = object()
        with patch("samstag.collection.adapters.programme.collect_programme", marker):
            self.assertIs(
                registry.adapter_for("https://www.vidy.ch/fr/calendrier/"),
                marker,
            )
        self.assertIsNone(registry.adapter_for("https://example.test/programme"))


if __name__ == "__main__":
    unittest.main()

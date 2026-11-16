import unittest
from pathlib import Path

from samstag.collection import registry, result, runner, worker
from samstag.collection.parsers import html, ical, jsonld


class CollectionPackageTest(unittest.TestCase):
    def test_legacy_python_entry_points_are_removed(self):
        root = Path(__file__).resolve().parents[1]
        names = {
            "agenda.py", "app.py", "bar_adapters.py", "collection_quality.py",
            "collection_result.py", "collection_worker.py", "db.py",
            "expanded_adapters.py", "feedback.py", "hango_adapter.py",
            "programme_adapters.py", "scraper.py", "source_registry.py",
            "venue_adapters.py",
        }
        self.assertEqual([name for name in sorted(names) if (root / name).exists()], [])

    def test_packaged_modules_expose_the_runtime_entry_points(self):
        self.assertTrue(callable(runner.scrape_sources))
        self.assertTrue(callable(registry.active_sources))
        self.assertTrue(callable(worker.run_cycle))
        self.assertTrue(hasattr(result, "CollectionResult"))

    def test_generic_parser_exports_are_the_packaged_functions(self):
        self.assertIs(runner._extract_jsonld_events, jsonld._extract_jsonld_events)
        self.assertIs(runner.parse_ics, ical.parse_ics)
        self.assertIs(runner._extract_html_events, html._extract_html_events)

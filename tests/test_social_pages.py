import unittest
from dataclasses import replace
from unittest.mock import patch

from samstag.web.social import DEFAULT_DESCRIPTION, event_social_metadata


class SocialMetadataTests(unittest.TestCase):
    def test_uses_public_description_and_valid_image(self):
        metadata = event_social_metadata({
            "id": "event-1", "title": "Concert", "description": "Une description vérifiée.",
            "image": "https://example.test/poster.jpg", "source_url": "https://private.test/",
        })
        self.assertEqual(metadata, {
            "title": "Concert · Samstag",
            "description": "Une description vérifiée.",
            "image": "https://example.test/poster.jpg",
        })

    def test_falls_back_only_to_known_facts_and_rejects_invalid_image(self):
        metadata = event_social_metadata({
            "id": "event-1", "title": "Concert", "date": "2026-11-20",
            "time": "20:30", "location": "Les Docks", "image": "javascript:alert(1)",
        })
        self.assertEqual(metadata["description"], "2026-11-20 · 20:30 · Les Docks")
        self.assertEqual(metadata["image"], "")

    def test_generic_fallback_contains_no_invented_event_fact(self):
        self.assertEqual(event_social_metadata({"id": "e", "title": "Sortie"})["description"],
                         DEFAULT_DESCRIPTION)

    def test_normalizes_and_bounds_long_description(self):
        description = "  Une   description  fiable " + "très longue " * 30
        result = event_social_metadata({
            "id": "event-1", "title": "Concert", "description": description,
        })
        self.assertLessEqual(len(result["description"]), 200)
        self.assertTrue(result["description"].endswith("…"))
        self.assertNotIn("  ", result["description"])


class SocialPageTests(unittest.TestCase):
    def test_home_page_has_default_canonical_and_no_empty_image_tag(self):
        from samstag.web import routes
        from samstag.web.app import create_app
        with patch.object(routes, "ensure_demo_events"):
            response = create_app().test_client().get("/")
        html = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn('<link rel="canonical" href="http://localhost/">', html)
        self.assertIn('property="og:title" content="samstag · Les sorties à Lausanne"', html)
        self.assertNotIn('property="og:image"', html)

    def test_event_page_has_specific_escaped_social_metadata(self):
        from samstag.web import routes
        from samstag.web.app import create_app
        event = {
            "id": "event-1", "title": "Concert & invités",
            "description": "Description <fiable> & publique.",
            "image": "https://example.test/poster.jpg",
        }
        with patch.object(routes, "ensure_demo_events"), \
             patch.object(routes.db, "list_public_events", return_value=[event]):
            response = create_app().test_client().get("/events/event-1")
        html = response.get_data(as_text=True)
        self.assertEqual(response.status_code, 200)
        self.assertIn("<title>Concert &amp; invités · Samstag</title>", html)
        self.assertIn('property="og:description" content="Description &lt;fiable&gt; &amp; publique."', html)
        self.assertIn('property="og:image" content="https://example.test/poster.jpg"', html)
        self.assertIn('rel="canonical" href="http://localhost/events/event-1"', html)

    def test_unknown_or_non_public_event_is_404(self):
        from samstag.web import routes
        from samstag.web.app import create_app
        with patch.object(routes, "ensure_demo_events"), \
             patch.object(routes.db, "list_public_events", return_value=[]), \
             patch.object(routes, "config", replace(routes.config, DEMO_ENABLED=False)):
            response = create_app().test_client().get("/events/missing")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()

import unittest
from unittest.mock import patch
from xml.etree import ElementTree


class DiscoveryRouteTests(unittest.TestCase):
    def setUp(self):
        from samstag.web import routes
        from samstag.web.app import create_app

        self.routes = routes
        self.app = create_app()

    def test_robots_allows_pages_blocks_api_and_declares_sitemap(self):
        response = self.app.test_client().get("/robots.txt")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "text/plain")
        self.assertEqual(response.get_data(as_text=True), (
            "User-agent: *\n"
            "Allow: /\n"
            "Disallow: /api/\n"
            "Sitemap: http://localhost/sitemap.xml\n"
        ))

    def test_sitemap_contains_only_home_and_public_event_urls(self):
        events = [
            {"id": "event-2", "title": "Deux"},
            {"id": "event&1", "title": "Un"},
            {"id": "event-2", "title": "Doublon"},
        ]
        with patch.object(self.routes.db, "list_public_events", return_value=events), \
             patch.object(self.routes.db, "list_all_events", return_value=[
                 {"id": "private-event", "title": "Interne"},
             ]):
            response = self.app.test_client().get("/sitemap.xml")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.mimetype, "application/xml")
        root = ElementTree.fromstring(response.data)
        namespace = {"s": "http://www.sitemaps.org/schemas/sitemap/0.9"}
        locations = [node.text for node in root.findall("s:url/s:loc", namespace)]
        self.assertEqual(locations, [
            "http://localhost/",
            "http://localhost/events/event&1",
            "http://localhost/events/event-2",
        ])
        self.assertNotIn("private-event", response.get_data(as_text=True))
        self.assertIn("event&amp;1", response.get_data(as_text=True))


if __name__ == "__main__":
    unittest.main()

import unittest
from unittest.mock import patch

from samstag.web.public_api import (
    API_VERSION,
    INTERNAL_EVENT_FIELDS,
    PUBLIC_EVENT_FIELDS,
    PublicApiError,
    public_event,
    public_programme,
)


class PublicEventContractTests(unittest.TestCase):
    def test_allowlists_display_facts_and_removes_internal_provenance(self):
        internal = {
            "id": "event-1",
            "title": "Concert",
            "date": "2026-11-20",
            "time": "20:30",
            "location": "Les Docks",
            "description": "Description publiée",
            "url": "https://example.test/event",
            "source_url": "https://example.test/calendar",
            "evidence_url": "https://example.test/proof",
            "evidence_urls": ["https://example.test/proof"],
            "checked_at": "2026-11-16T12:00:00+01:00",
            "venue_id": "L001",
            "adapter": "private-adapter-name",
            "unexpected_internal_field": "secret",
        }

        result = public_event(internal)

        self.assertEqual(result["id"], "event-1")
        self.assertEqual(result["description"], "Description publiée")
        self.assertFalse(result["overnight"])
        self.assertTrue(result.keys() <= PUBLIC_EVENT_FIELDS | {"overnight"})
        self.assertFalse(result.keys() & INTERNAL_EVENT_FIELDS)
        self.assertNotIn("unexpected_internal_field", result)

    def test_derives_overnight_without_exposing_internal_timestamp_or_type(self):
        result = public_event({
            "id": "night-1",
            "title": "Club night",
            "date": "2026-11-20",
            "end_date": "2026-11-21",
            "event_kind": "ClubNight",
            "end_at": "2026-11-21T05:00:00+01:00",
        })

        self.assertTrue(result["overnight"])
        self.assertNotIn("event_kind", result)
        self.assertNotIn("end_at", result)

    def test_requires_public_identity(self):
        for event in ({"title": "Concert"}, {"id": "event-1"}):
            with self.subTest(event=event), self.assertRaises(PublicApiError):
                public_event(event)


class PublicProgrammeContractTests(unittest.TestCase):
    def test_projects_coherent_programme_without_mutating_it(self):
        programme = {
            "today": "2026-11-20",
            "weekend": ["2026-11-21", "2026-11-22"],
            "moments": [{
                "key": "tonight", "label": "Aujourd’hui", "count": 1,
                "days": [{"date": "2026-11-20", "ids": ["event-1"]}],
            }],
            "events": [{
                "id": "event-1", "title": "Concert",
                "source_url": "https://example.test/private-source",
            }],
        }

        result = public_programme(programme)

        self.assertEqual(API_VERSION, 1)
        self.assertNotIn("source_url", result["events"][0])
        self.assertIn("source_url", programme["events"][0])

    def test_rejects_dangling_event_reference(self):
        with self.assertRaisesRegex(PublicApiError, "absent"):
            public_programme({
                "today": "2026-11-20",
                "weekend": [],
                "moments": [{"days": [{"ids": ["missing"]}]}],
                "events": [],
            })

    def test_events_route_exposes_versioned_projection(self):
        from samstag.web import routes
        from samstag.web.app import create_app

        internal_programme = {
            "today": "2026-11-20",
            "weekend": ["2026-11-21", "2026-11-22"],
            "moments": [{
                "key": "tonight", "label": "Aujourd’hui", "count": 1,
                "days": [{"date": "2026-11-20", "ids": ["event-1"]}],
            }],
            "events": [{
                "id": "event-1", "title": "Concert", "date": "2026-11-20",
                "source_url": "https://example.test/private-source",
                "evidence_urls": ["https://example.test/private-proof"],
                "checked_at": "2026-11-16T12:00:00+01:00",
            }],
        }
        with (
            patch.object(routes, "maybe_refresh_from_scraper"),
            patch.object(routes, "ensure_demo_events"),
            patch.object(routes.db, "list_public_events", return_value=[{"id": "event-1"}]),
            patch.object(routes.db, "last_scrape_time", return_value=0),
            patch.object(routes.agenda, "build_night_programme", return_value=internal_programme),
        ):
            response = create_app().test_client().get("/api/events")

        self.assertEqual(response.status_code, 200)
        payload = response.get_json()
        self.assertEqual(payload["api_version"], API_VERSION)
        self.assertEqual(payload["events"][0]["id"], "event-1")
        self.assertFalse(payload["events"][0].keys() & INTERNAL_EVENT_FIELDS)


if __name__ == "__main__":
    unittest.main()

import gzip
import json
import unittest

from flask import Flask, jsonify, request

from samstag.web.http_delivery import (
    EVENTS_CACHE_CONTROL,
    MIN_GZIP_BYTES,
    prepare_events_response,
)


def test_app(payload):
    app = Flask(__name__)

    @app.get("/api/events")
    def events():
        return prepare_events_response(jsonify(payload), request)

    return app


class HttpDeliveryTests(unittest.TestCase):
    def setUp(self):
        self.payload = {"events": [
            {"id": f"event-{index}", "title": "Concert " + "x" * 120}
            for index in range(20)
        ]}
        self.assertGreater(len(json.dumps(self.payload)), MIN_GZIP_BYTES)
        self.client = test_app(self.payload).test_client()

    def test_identity_response_has_bounded_cache_etag_and_vary(self):
        response = self.client.get("/api/events")

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json(), self.payload)
        self.assertNotIn("Content-Encoding", response.headers)
        self.assertEqual(response.headers["Cache-Control"], EVENTS_CACHE_CONTROL)
        self.assertIn("Accept-Encoding", response.headers.get("Vary", ""))
        self.assertTrue(response.headers.get("ETag"))

    def test_gzip_response_is_smaller_and_decodes_to_same_payload(self):
        identity = self.client.get("/api/events")
        compressed = self.client.get("/api/events", headers={"Accept-Encoding": "gzip"})

        self.assertEqual(compressed.headers["Content-Encoding"], "gzip")
        self.assertLess(len(compressed.data), len(identity.data))
        self.assertEqual(json.loads(gzip.decompress(compressed.data)), self.payload)
        self.assertNotEqual(compressed.headers["ETag"], identity.headers["ETag"])

    def test_revalidation_returns_empty_304_for_same_representation(self):
        first = self.client.get("/api/events", headers={"Accept-Encoding": "gzip"})
        response = self.client.get("/api/events", headers={
            "Accept-Encoding": "gzip",
            "If-None-Match": first.headers["ETag"],
        })

        self.assertEqual(response.status_code, 304)
        self.assertEqual(response.data, b"")
        self.assertEqual(response.headers["ETag"], first.headers["ETag"])
        self.assertIn("Accept-Encoding", response.headers.get("Vary", ""))

    def test_small_response_stays_uncompressed(self):
        response = test_app({"events": []}).test_client().get(
            "/api/events", headers={"Accept-Encoding": "gzip"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertNotIn("Content-Encoding", response.headers)
        self.assertTrue(response.headers.get("ETag"))

    def test_explicit_gzip_refusal_is_respected(self):
        response = self.client.get(
            "/api/events", headers={"Accept-Encoding": "gzip;q=0, identity;q=1"},
        )

        self.assertNotIn("Content-Encoding", response.headers)


if __name__ == "__main__":
    unittest.main()

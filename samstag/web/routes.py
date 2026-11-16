"""Web routes and their bounded application services."""
from __future__ import annotations

import logging
import os
import secrets
import threading
import time
from collections import Counter
from datetime import datetime
from xml.etree import ElementTree

from flask import Flask, Response, abort, jsonify, render_template, request, url_for

from samstag.collection import runner as scraper
from samstag.collection.registry import SOURCES
from samstag.config import config
from samstag.domain import agenda
from samstag.storage import sqlite as db

from .demo import build_demo_events
from .http_delivery import prepare_events_response
from .public_api import API_VERSION, public_programme
from .social import event_social_metadata

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
)
logger = logging.getLogger(__name__)


DEMO_SOURCE = "seed"


def ensure_demo_events() -> None:
    """Keep the fictional demo programme dated from today.

    Demo events are only written when no collected event exists, and are
    rewritten once a day so the page never shows a stale, all-past demo.
    """
    if not config.DEMO_ENABLED or db.list_public_events():
        return
    today = agenda.today_local()
    written = db.oldest_update(DEMO_SOURCE)
    if written and agenda.today_local(datetime.fromtimestamp(written, agenda.TZ)) == today:
        return
    db.delete_source(DEMO_SOURCE)
    events = build_demo_events(today)
    db.bulk_upsert(events, source=DEMO_SOURCE)
    logger.info("Wrote %d demo events dated from %s", len(events), today)


def bootstrap_database() -> None:
    """Initialize schema and make sure there is something to show."""
    db.init_db()
    ensure_demo_events()


_refresh_lock = threading.Lock()


def _refresh_in_background() -> None:
    try:
        count = scraper.refresh_database()
        logger.info("Scraper refresh produced %d events", count)
    except Exception:
        logger.exception("Scraper refresh failed; falling back to existing data")
    finally:
        _refresh_lock.release()


def maybe_refresh_from_scraper() -> None:
    """Start a collection in the background when the last attempt is old.

    Visitors are served the data already stored; they never wait for the
    sources. Any attempt counts, so failing sources are retried at most
    once per interval rather than on every page view.
    """
    if not config.COLLECTION_ON_VISIT:
        return
    age = time.time() - db.last_scrape_time()
    if age < config.SCRAPE_INTERVAL_SECONDS:
        return
    if not _refresh_lock.acquire(blocking=False):
        return  # a collection is already running in this process
    threading.Thread(target=_refresh_in_background, daemon=True).start()


def _check_auth(username: str, password: str) -> bool:
    expected_user = os.environ.get("BASIC_AUTH_USER", "")
    expected_pass = os.environ.get("BASIC_AUTH_PASS", "")
    return (
        secrets.compare_digest(username, expected_user)
        and secrets.compare_digest(password, expected_pass)
    )


def _auth_required_response() -> Response:
    return Response(
        "Authentification requise.\n", 401,
        {"WWW-Authenticate": 'Basic realm="Lausanne Samstag"'},
    )


def register_routes(app: Flask) -> None:
    """Attach public, diagnostic and guarded administration routes."""
    auth_enabled = bool(
        os.environ.get("BASIC_AUTH_USER") and os.environ.get("BASIC_AUTH_PASS")
    )
    manual_refresh_enabled = os.environ.get("MANUAL_REFRESH_ENABLED") == "1"
    manual_refresh_token = os.environ.get("SAMSTAG_REFRESH_TOKEN", "")

    @app.before_request
    def gate():
        if not auth_enabled:
            return None
        if request.path == "/api/health":
            return None
        creds = request.authorization
        if not creds or not _check_auth(creds.username or "", creds.password or ""):
            return _auth_required_response()
        return None

    @app.route("/")
    def index() -> str:
        return render_template(
            "index.html",
            page_title="samstag · Les sorties à Lausanne",
            page_description="Que faire à Lausanne aujourd’hui, demain ou ce week-end : concerts, soirées, scène, cinéma, expos.",
            canonical_url=url_for("index", _external=True),
            social_image="",
        )

    @app.route("/events/<event_id>")
    def event_page(event_id: str) -> str:
        ensure_demo_events()
        events = db.list_public_events()
        if config.DEMO_ENABLED and not events:
            events = [e for e in db.list_all_events() if e["source"] == DEMO_SOURCE]
        event = next((event for event in events if event.get("id") == event_id), None)
        if event is None:
            abort(404)
        metadata = event_social_metadata(event)
        return render_template(
            "index.html",
            page_title=metadata["title"],
            page_description=metadata["description"],
            canonical_url=url_for("event_page", event_id=event_id, _external=True),
            social_image=metadata["image"],
        )

    @app.route("/robots.txt")
    def robots_txt() -> Response:
        body = (
            "User-agent: *\n"
            "Allow: /\n"
            "Disallow: /api/\n"
            f"Sitemap: {url_for('sitemap_xml', _external=True)}\n"
        )
        return Response(body, content_type="text/plain; charset=utf-8")

    @app.route("/sitemap.xml")
    def sitemap_xml() -> Response:
        namespace = "http://www.sitemaps.org/schemas/sitemap/0.9"
        root = ElementTree.Element("urlset", xmlns=namespace)
        locations = [url_for("index", _external=True)]
        event_ids = sorted({event["id"] for event in db.list_public_events()})
        locations.extend(
            url_for("event_page", event_id=event_id, _external=True)
            for event_id in event_ids
        )
        for location in locations:
            node = ElementTree.SubElement(root, "url")
            ElementTree.SubElement(node, "loc").text = location
        document = ElementTree.tostring(root, encoding="utf-8", xml_declaration=True)
        return Response(document, content_type="application/xml; charset=utf-8")

    @app.route("/api/events")
    def api_events():
        maybe_refresh_from_scraper()
        ensure_demo_events()
        search = request.args.get("search", "").strip()

        # Collected events win; demo events only show when nothing was collected.
        events = db.list_public_events()
        demo = config.DEMO_ENABLED and not events
        if demo:
            events = [e for e in db.list_all_events() if e["source"] == DEMO_SOURCE]
        if search:
            events = [e for e in events if agenda.matches(e, search)]

        programme = (agenda.build_programme(events, agenda.today_local()) if demo
                     else agenda.build_night_programme(events))
        programme = public_programme(programme)
        last = db.last_scrape_time(successful_only=True)
        response = jsonify({
            **programme,
            "api_version": API_VERSION,
            "search": search,
            "total": len(programme["events"]),
            "demo": demo,
            "rubrics": list(agenda.RUBRIC_ORDER),
            "small_price_chf": agenda.SMALL_PRICE_CHF,
            "last_update": datetime.fromtimestamp(last, agenda.TZ).isoformat() if last else None,
            "source_count": len(config.SCRAPE_SOURCES),
        })
        return prepare_events_response(response, request)

    @app.route("/api/categories")
    def api_categories():
        counts = Counter(e["category"] for e in db.list_public_events())
        return jsonify({
            "categories": [{"name": name, "count": count} for name, count in counts.items()],
            "all": list(config.CATEGORIES),
        })

    @app.post("/api/refresh")
    def api_refresh():
        # The scheduled worker is the normal collection path. Manual refresh is
        # disabled by default and requires a separate secret when explicitly
        # enabled, so bypassing the reverse proxy cannot start a collection.
        if not manual_refresh_enabled or len(manual_refresh_token) < 32:
            return jsonify({"error": "Route indisponible."}), 404
        supplied = request.headers.get("X-Samstag-Refresh-Token", "")
        if not supplied or not secrets.compare_digest(
            supplied.encode("utf-8"), manual_refresh_token.encode("utf-8")
        ):
            return jsonify({"error": "Accès refusé."}), 403
        try:
            count = scraper.refresh_database()
            return jsonify({
                "ok": True,
                "scraped": count,
                "total": len(db.list_public_events()),
                "pending": sum(i["status"] in {"candidate", "review"} for i in db.collection_items()),
            })
        except Exception as exc:
            logger.exception("Manual refresh failed")
            return jsonify({"ok": False, "error": str(exc)}), 500

    @app.route("/api/sources")
    def api_sources():
        """Which sources answer and how many events each one gives."""
        latest = {row["url"]: row for row in db.source_status()}
        diagnostics = {row["source_url"]: row for row in db.source_run_diagnostics()}
        items = db.collection_items()
        public_events = db.list_public_events()
        sources = []
        for source in SOURCES:
            url = source["canal"]
            row = latest.get(url)
            diagnostic = diagnostics.get(url)
            stages = [i for i in items if i["event"].get("source_url") == url]
            sources.append({
                "url": url,
                "enabled": source["enabled"],
                "venue_id": source["venue_id"] if source else None,
                "venue": source["nom"] if source else None,
                "publication": "automatique après contrôles" if source and source["auto_publish"] else "validation requise",
                "candidates": sum(i["status"] == "candidate" for i in stages),
                "to_review": sum(i["status"] == "review" for i in stages),
                "excluded": sum(i["status"] == "excluded" for i in stages),
                "public_events": sum(e.get("source_url") == url for e in public_events),
                "research_note": source["notes"] if source else "",
                "status": row["status"] if row else "jamais collectée",
                "events": row["count"] if row else 0,
                "detail": row["message"] if row else "",
                "checked_at": (
                    datetime.fromtimestamp(row["timestamp"], agenda.TZ).isoformat(timespec="minutes")
                    if row else None
                ),
                "last_success_at": (
                    datetime.fromtimestamp(row["last_success"], agenda.TZ).isoformat(timespec="minutes")
                    if row and row.get("last_success") else None
                ),
                "dimensions": ({key: diagnostic[key] for key in (
                    "access_status", "parse_status", "completeness_status", "editorial_status"
                )} if diagnostic else None),
                "counts": ({key: diagnostic[key] for key in (
                    "pages_expected", "pages_read", "observations", "candidates",
                    "rejected", "published", "withdrawn"
                )} if diagnostic else None),
            })
        working = sum(1 for s in sources if s["enabled"] and s["status"] == "ok")
        return jsonify({
            "summary": f"{working} source(s) actives sur {len(sources)} canaux configurés livrent des entrées ; {len(public_events)} sortie(s) validée(s) affichable(s)",
            "sources": sorted(sources, key=lambda s: (s["status"] != "ok", -s["events"], s["url"])),
        })

    @app.route("/api/health")
    def api_health():
        from samstag.collection.health import health
        collection = health()
        return jsonify({
            "status": collection["status"],
            "events_in_db": len(db.collection_items()),
            "legacy_events": db.count_events(),
            "public_events": len(db.list_public_events()),
            "collection_items": len(db.collection_items()),
            "last_scrape": db.last_scrape_time(),
            "collection": collection,
        })

    @app.errorhandler(404)
    def not_found(_err):
        return jsonify({"error": "not found"}), 404

    @app.errorhandler(500)
    def server_error(_err):
        return jsonify({"error": "internal server error"}), 500


"""Versioned projection of internal programme data to the public API."""
from __future__ import annotations

from datetime import date, datetime
from typing import Any, Mapping

from samstag.domain.agenda import TZ


API_VERSION = 1

# Facts used by the public interface. Collection provenance, quality controls,
# evidence and freshness remain available internally, never in this projection.
PUBLIC_EVENT_FIELDS = frozenset({
    "id", "title", "date", "time", "end_date", "location", "address",
    "category", "subcategory", "description", "image", "url", "room",
    "time_role", "doors_time", "availability", "access_conditions", "rubric",
    "is_free", "price_min", "ongoing", "undated",
})

INTERNAL_EVENT_FIELDS = frozenset({
    "adapter", "address_proof", "artistic_time_confirmed", "checked_at",
    "detail_confirmed", "end_at", "end_unverified", "event_kind",
    "event_status", "evidence_url", "evidence_urls", "municipality",
    "municipality_proof", "schedule_conflict", "source_event_key", "source_url",
    "start_at", "start_evidence_url", "venue_basis", "venue_id",
})


class PublicApiError(ValueError):
    """Raised when internal data cannot form a coherent public payload."""


def _overnight(event: Mapping[str, Any]) -> bool:
    """Return a display fact without exposing internal type and end timestamp."""
    if event.get("event_kind") != "ClubNight":
        return False
    try:
        start_day = date.fromisoformat(event.get("date", ""))
        end_day = date.fromisoformat(event.get("end_date", ""))
        end = datetime.fromisoformat(event.get("end_at", ""))
    except (TypeError, ValueError):
        return False
    if end.tzinfo is None:
        return False
    return (end_day - start_day).days == 1 and end.astimezone(TZ).hour < 12


def public_event(event: Mapping[str, Any]) -> dict[str, Any]:
    """Allowlist display facts and derive the sole overnight presentation flag."""
    if not isinstance(event, Mapping):
        raise PublicApiError("Un événement public doit être un objet clé-valeur.")
    event_id = event.get("id")
    title = event.get("title")
    if not isinstance(event_id, str) or not event_id:
        raise PublicApiError("Un événement public doit avoir un identifiant.")
    if not isinstance(title, str) or not title:
        raise PublicApiError("Un événement public doit avoir un titre.")
    projected = {key: event[key] for key in event if key in PUBLIC_EVENT_FIELDS}
    projected["overnight"] = _overnight(event)
    return projected


def public_programme(programme: Mapping[str, Any]) -> dict[str, Any]:
    """Project an agenda programme and verify that every referenced event exists."""
    if not isinstance(programme, Mapping):
        raise PublicApiError("Le programme public doit être un objet clé-valeur.")
    try:
        events = [public_event(event) for event in programme["events"]]
        moments = programme["moments"]
        today = programme["today"]
        weekend = programme["weekend"]
    except (KeyError, TypeError) as exc:
        raise PublicApiError("Le programme public est incomplet.") from exc
    ids = {event["id"] for event in events}
    referenced = {
        event_id
        for moment in moments
        for day in moment.get("days", [])
        for event_id in day.get("ids", [])
    }
    if not referenced.issubset(ids):
        raise PublicApiError("Le programme public référence un événement absent.")
    return {
        "today": today,
        "weekend": weekend,
        "moments": moments,
        "events": events,
    }

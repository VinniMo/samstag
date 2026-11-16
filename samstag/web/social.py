"""Social metadata derived only from facts in the public event contract."""
from __future__ import annotations

from urllib.parse import urlparse

from .public_api import public_event


DEFAULT_DESCRIPTION = "Les sorties à Lausanne : concerts, soirées, scène, cinéma et expos."


def event_social_metadata(event: dict) -> dict[str, str]:
    public = public_event(event)
    description = (public.get("description") or "").strip()
    if not description:
        facts = [public.get("date"), public.get("time"), public.get("location")]
        description = " · ".join(value for value in facts if value) or DEFAULT_DESCRIPTION
    description = " ".join(description.split())
    if len(description) > 200:
        description = description[:197].rsplit(" ", 1)[0].rstrip(" ,;:") + "…"
    image = public.get("image") or ""
    if urlparse(image).scheme not in {"http", "https"}:
        image = ""
    return {"title": f"{public['title']} · Samstag", "description": description, "image": image}

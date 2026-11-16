"""Bounded HTTP delivery policy for the public events response."""
from __future__ import annotations

import gzip

from flask import Request, Response


EVENTS_CACHE_CONTROL = "public, max-age=60, stale-while-revalidate=300"
MIN_GZIP_BYTES = 1024


def prepare_events_response(response: Response, request: Request) -> Response:
    """Compress, tag and make the versioned events payload conditional.

    The one-minute freshness window is deliberately much shorter than the
    collection interval. A stale cache may serve for five minutes while a
    shared cache revalidates, but clients can always force revalidation.
    """
    response.headers["Cache-Control"] = EVENTS_CACHE_CONTROL
    response.vary.add("Accept-Encoding")

    body = response.get_data()
    accepts_gzip = request.accept_encodings["gzip"] > 0
    if accepts_gzip and len(body) >= MIN_GZIP_BYTES:
        response.set_data(gzip.compress(body, compresslevel=6, mtime=0))
        response.headers["Content-Encoding"] = "gzip"

    # The tag belongs to the selected representation, compressed or identity.
    response.add_etag(overwrite=True)
    response.make_conditional(request)
    return response

"""Compatibility entry point for the packaged Samstag web application."""
import sys

from samstag.web import routes as legacy_app
from samstag.web.app import create_app


legacy_app.create_app = create_app
legacy_app.app = create_app()

if __name__ == "__main__":
    legacy_app.app.run(
        host=legacy_app.config.HOST,
        port=legacy_app.config.PORT,
        debug=legacy_app.config.DEBUG,
    )
else:
    # Keep old patch targets (app.config, app.db, app.scraper) on live objects.
    sys.modules[__name__] = legacy_app

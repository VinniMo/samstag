"""Side-effect-free Flask application factory."""
from __future__ import annotations

import os
import secrets
from pathlib import Path

from flask import Flask
from flask_cors import CORS

from samstag.config import config

from .feedback import feedback, init_feedback
from .routes import bootstrap_database, register_routes


PACKAGE_ROOT = Path(__file__).resolve().parents[1]


def create_app() -> Flask:
    """Build and initialize one Flask application instance."""
    app = Flask(
        __name__,
        template_folder=str(PACKAGE_ROOT / "templates"),
        static_folder=str(PACKAGE_ROOT / "static"),
        static_url_path="/static",
    )
    app.secret_key = os.environ.get("SAMSTAG_SESSION_SECRET") or secrets.token_hex(32)
    app.config.update(
        MAX_CONTENT_LENGTH=16_384,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE") == "1",
    )
    CORS(
        app,
        resources={
            r"/api/(events|categories|health|sources)$": {
                "origins": "*",
                "methods": ["GET"],
            }
        },
    )

    bootstrap_database()
    init_feedback()
    app.register_blueprint(feedback)
    register_routes(app)
    return app


def main() -> None:
    """Run the local development server."""
    create_app().run(host=config.HOST, port=config.PORT, debug=config.DEBUG)


if __name__ == "__main__":
    main()

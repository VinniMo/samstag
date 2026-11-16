"""Gunicorn WSGI entry point; application initialization is explicit here."""

from .app import create_app


app = create_app()

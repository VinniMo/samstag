"""Compatibility entry point for :mod:`samstag.storage.sqlite`."""
import sys

from samstag.storage import sqlite as storage_db


# Keep legacy imports and DB_PATH patches on the same module state.
sys.modules[__name__] = storage_db

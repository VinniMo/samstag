"""Versioned, transactional SQLite schema migrations for Samstag."""
from __future__ import annotations

import argparse
import json
import sqlite3
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Migration:
    version: int
    name: str
    statements: tuple[str, ...]


MIGRATIONS = (
    Migration(1, "events_and_scrape_log", (
        """CREATE TABLE IF NOT EXISTS events (
            id TEXT PRIMARY KEY, title TEXT NOT NULL, date TEXT, time TEXT, end_date TEXT,
            location TEXT, address TEXT, category TEXT, subcategory TEXT, description TEXT,
            image TEXT, price TEXT, url TEXT, tags TEXT, featured INTEGER DEFAULT 0,
            source TEXT DEFAULT 'fallback', scraped_at REAL, updated_at REAL
        )""",
        "CREATE INDEX IF NOT EXISTS idx_events_category ON events(category)",
        "CREATE INDEX IF NOT EXISTS idx_events_date ON events(date)",
        "CREATE INDEX IF NOT EXISTS idx_events_featured ON events(featured)",
        """CREATE TABLE IF NOT EXISTS scrape_log (
            id INTEGER PRIMARY KEY AUTOINCREMENT, source TEXT, url TEXT, status TEXT,
            count INTEGER, message TEXT, timestamp REAL
        )""",
    )),
    Migration(2, "collection_evidence", (
        """CREATE TABLE IF NOT EXISTS collection_items (
            id TEXT PRIMARY KEY, payload TEXT NOT NULL, status TEXT NOT NULL,
            reason TEXT NOT NULL, evidence_urls TEXT NOT NULL, reviewed_at REAL
        )""",
        """CREATE TABLE IF NOT EXISTS collection_observations (
            source_url TEXT NOT NULL, event_id TEXT NOT NULL, payload TEXT NOT NULL,
            status TEXT NOT NULL, reason TEXT NOT NULL, checked_at REAL NOT NULL,
            PRIMARY KEY(source_url,event_id)
        )""",
        """CREATE TABLE IF NOT EXISTS collection_locks (
            name TEXT PRIMARY KEY, owner TEXT NOT NULL, expires_at REAL NOT NULL
        )""",
        """CREATE TABLE IF NOT EXISTS collection_presence (
            source_url TEXT NOT NULL, event_id TEXT NOT NULL,
            missing_runs INTEGER NOT NULL DEFAULT 0, PRIMARY KEY(source_url,event_id)
        )""",
    )),
    Migration(3, "duplicate_matches", (
        """CREATE TABLE IF NOT EXISTS collection_matches (
            member_id TEXT PRIMARY KEY, canonical_id TEXT NOT NULL, decision TEXT NOT NULL,
            reason TEXT NOT NULL, evidence_urls TEXT NOT NULL,
            active INTEGER NOT NULL DEFAULT 1, created_at REAL NOT NULL
        )""",
        """CREATE INDEX IF NOT EXISTS idx_collection_matches_canonical
            ON collection_matches(canonical_id,active)""",
    )),
    Migration(4, "collection_diagnostics", (
        """CREATE TABLE IF NOT EXISTS collection_runs (
            run_id TEXT PRIMARY KEY, started_at REAL NOT NULL, finished_at REAL,
            status TEXT NOT NULL, sources_expected INTEGER NOT NULL,
            sources_checked INTEGER NOT NULL DEFAULT 0, message TEXT NOT NULL DEFAULT ''
        )""",
        """CREATE TABLE IF NOT EXISTS collection_source_runs (
            run_id TEXT NOT NULL, source_url TEXT NOT NULL, source_id TEXT,
            access_status TEXT NOT NULL, parse_status TEXT NOT NULL,
            completeness_status TEXT NOT NULL, editorial_status TEXT NOT NULL,
            pages_expected INTEGER, pages_read INTEGER,
            observations INTEGER NOT NULL DEFAULT 0, candidates INTEGER NOT NULL DEFAULT 0,
            rejected INTEGER NOT NULL DEFAULT 0, published INTEGER NOT NULL DEFAULT 0,
            withdrawn INTEGER NOT NULL DEFAULT 0, message TEXT NOT NULL DEFAULT '',
            checked_at REAL NOT NULL, PRIMARY KEY(run_id,source_url),
            FOREIGN KEY(run_id) REFERENCES collection_runs(run_id) ON DELETE CASCADE
        )""",
        """CREATE INDEX IF NOT EXISTS idx_collection_source_runs_url
            ON collection_source_runs(source_url,checked_at)""",
    )),
    Migration(5, "feedback_inbox", (
        """CREATE TABLE IF NOT EXISTS feedback (
            id INTEGER PRIMARY KEY AUTOINCREMENT, created_at REAL NOT NULL,
            kind TEXT NOT NULL, message TEXT NOT NULL, event_id TEXT NOT NULL DEFAULT '',
            client_key TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'new'
        )""",
        "CREATE INDEX IF NOT EXISTS feedback_created ON feedback(created_at)",
    )),
)

LATEST_SCHEMA_VERSION = MIGRATIONS[-1].version
SCHEMA = "\n".join(
    statement.rstrip() + ";"
    for migration in MIGRATIONS
    for statement in migration.statements
)


class MigrationError(RuntimeError):
    pass


def schema_version(connection: sqlite3.Connection) -> int:
    return int(connection.execute("PRAGMA user_version").fetchone()[0])


def latest_schema_version() -> int:
    return MIGRATIONS[-1].version


def pending_migrations(connection: sqlite3.Connection) -> list[Migration]:
    current = schema_version(connection)
    latest = latest_schema_version()
    if current > latest:
        raise MigrationError(
            f"Schéma SQLite version {current}, plus récent que la version prise en charge {latest}."
        )
    return [migration for migration in MIGRATIONS if migration.version > current]


def migrate_connection(connection: sqlite3.Connection) -> list[int]:
    """Apply every pending migration atomically and return applied versions."""
    connection.execute("BEGIN IMMEDIATE")
    applied: list[int] = []
    try:
        for migration in pending_migrations(connection):
            for statement in migration.statements:
                connection.execute(statement)
            connection.execute(f"PRAGMA user_version = {migration.version}")
            applied.append(migration.version)
        connection.commit()
    except Exception:
        connection.rollback()
        raise
    return applied


def database_status(path: Path, *, apply: bool = False) -> dict:
    path = Path(path).expanduser().resolve()
    if not apply and not path.is_file():
        raise FileNotFoundError(f"Base introuvable : {path}")
    with sqlite3.connect(path) as connection:
        before = schema_version(connection)
        applied = migrate_connection(connection) if apply else []
        pending = [migration.version for migration in pending_migrations(connection)]
        return {
            "database": str(path),
            "before": before,
            "current": schema_version(connection),
            "latest": latest_schema_version(),
            "pending": pending,
            "applied": applied,
        }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--database", type=Path, required=True)
    parser.add_argument("--apply", action="store_true", help="Appliquer les migrations en attente")
    args = parser.parse_args()
    print(json.dumps(database_status(args.database, apply=args.apply), ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()

import sqlite3
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from deploy.infomaniak.backup import create_backup
from deploy.infomaniak.restore_check import restore_backup
from samstag.storage import migrations
from samstag.storage import sqlite as db


class MigrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        self.database = self.root / "samstag.sqlite3"

    def tearDown(self):
        self.tmp.cleanup()

    def version(self, path=None):
        with sqlite3.connect(path or self.database) as connection:
            return migrations.schema_version(connection)

    def test_new_database_reaches_latest_version_with_feedback_schema(self):
        with patch.object(db, "DB_PATH", str(self.database)):
            db.init_db()
        self.assertEqual(self.version(), migrations.LATEST_SCHEMA_VERSION)
        with sqlite3.connect(self.database) as connection:
            objects = {
                row[0] for row in connection.execute(
                    "SELECT name FROM sqlite_master WHERE name NOT LIKE 'sqlite_%'"
                )
            }
        self.assertIn("feedback", objects)
        self.assertIn("feedback_created", objects)
        self.assertIn("collection_source_runs", objects)

    def test_legacy_baseline_is_migrated_without_losing_data_and_can_be_restored(self):
        baseline = migrations.MIGRATIONS[0]
        with sqlite3.connect(self.database) as connection:
            for statement in baseline.statements:
                connection.execute(statement)
            connection.execute("PRAGMA user_version = 1")
            connection.execute(
                "INSERT INTO events(id,title,date,time) VALUES(?,?,?,?)",
                ("legacy-event", "Événement conservé", "2099-01-01", "14:00"),
            )
        backup = Path(create_backup(self.database, self.root / "backups")["backup"])
        with patch.object(db, "DB_PATH", str(self.database)):
            db.init_db()
            self.assertEqual(db.list_all_events()[0]["id"], "legacy-event")
        self.assertEqual(self.version(), migrations.LATEST_SCHEMA_VERSION)

        restored = self.root / "restored-before-migration.sqlite3"
        restore_backup(backup, restored)
        self.assertEqual(self.version(restored), 1)
        with sqlite3.connect(restored) as connection:
            self.assertEqual(connection.execute("SELECT title FROM events").fetchone()[0], "Événement conservé")

    def test_unversioned_current_schema_is_adopted_idempotently(self):
        with sqlite3.connect(self.database) as connection:
            for migration in migrations.MIGRATIONS:
                for statement in migration.statements:
                    connection.execute(statement)
            connection.execute(
                "INSERT INTO feedback(created_at,kind,message,event_id,client_key) VALUES(1,'idea','Message préexistant','','key')"
            )
        self.assertEqual(self.version(), 0)
        with patch.object(db, "DB_PATH", str(self.database)):
            db.init_db()
        self.assertEqual(self.version(), migrations.LATEST_SCHEMA_VERSION)
        with sqlite3.connect(self.database) as connection:
            self.assertEqual(connection.execute("SELECT COUNT(*) FROM feedback").fetchone()[0], 1)

    def test_future_schema_is_refused_without_downgrade(self):
        future = migrations.LATEST_SCHEMA_VERSION + 1
        with sqlite3.connect(self.database) as connection:
            connection.execute(f"PRAGMA user_version = {future}")
        with patch.object(db, "DB_PATH", str(self.database)):
            with self.assertRaises(migrations.MigrationError):
                db.init_db()
        self.assertEqual(self.version(), future)

    def test_failed_migration_rolls_back_schema_and_version(self):
        with sqlite3.connect(self.database) as connection:
            migrations.migrate_connection(connection)
            failing = migrations.Migration(
                migrations.LATEST_SCHEMA_VERSION + 1,
                "synthetic_failure",
                ("CREATE TABLE migration_probe(id INTEGER)", "INVALID SQL"),
            )
            with patch.object(migrations, "MIGRATIONS", migrations.MIGRATIONS + (failing,)):
                with self.assertRaises(sqlite3.OperationalError):
                    migrations.migrate_connection(connection)
            self.assertEqual(migrations.schema_version(connection), migrations.LATEST_SCHEMA_VERSION)
            table = connection.execute(
                "SELECT name FROM sqlite_master WHERE name='migration_probe'"
            ).fetchone()
            self.assertIsNone(table)


if __name__ == "__main__":
    unittest.main()

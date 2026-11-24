#!/usr/bin/env python3
"""Collecte de réception isolée avec conservation des réponses ; usage local uniquement."""
import argparse
import sys
import hashlib
import json
import logging
import os
from datetime import datetime, timedelta
from pathlib import Path
from threading import Lock

root = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(root))
parser = argparse.ArgumentParser(description='Passe isolée des 15 sources de réception V1, sans modification de production. Ne calcule pas une couverture officielle.')
parser.add_argument('--dry-run', action='store_true', help='Vérifier le périmètre sans réseau ni base')
args = parser.parse_args()
out = root / '.artifacts' / ('reception-v1-' + datetime.now().strftime('%Y%m%dT%H%M%S%f'))
dbpath = out / 'collection.sqlite3'
os.environ.update(SAMSTAG_DB=str(dbpath), COLLECTION_ON_VISIT='0', DEMO_ENABLED='0', COLLECTION_HORIZON_DAYS='90')
from samstag.collection import runner
from samstag.collection.registry import SOURCES
from samstag.storage import sqlite as db
from samstag.domain.agenda import TZ

ids = ['SRC_L001','SRC_L002','SRC_L003','SRC_L005','SRC_L006','SRC_B001','SRC_B007','SRC_N001','SRC_L028','SRC_L018','SRC_L019','SRC_L029','SRC_E005','SRC_E006','SRC_E007']
selected = [s for s in SOURCES if s['id'] in ids]
assert len(selected) == 15 and all(s['enabled'] for s in selected)
if args.dry_run:
    print(json.dumps({'sources': ids, 'source_count': len(selected), 'output': str(out), 'horizon_days':90}, indent=2))
    raise SystemExit(0)
out.mkdir(parents=True, exist_ok=False)
logging.basicConfig(level=logging.INFO)
original = runner._fetch
lock = Lock()
fetches = []

def capture(url, *args, **kwargs):
    started = datetime.now(TZ).isoformat()
    record = {'url':url, 'started_at':started}
    try:
        body = original(url, *args, **kwargs)
        digest = hashlib.sha256(body.encode('utf-8')).hexdigest()
        (out / (digest + '.html')).write_text(body)
        record.update(ok=True, sha256=digest, file=digest+'.html')
        return body
    except Exception as exc:
        record.update(ok=False, error=str(exc))
        raise
    finally:
        with lock:
            fetches.append(record)
            (out / 'fetches.json').write_text(json.dumps(fetches, ensure_ascii=False, indent=2))

runner._fetch = capture
now = datetime.now(TZ)
(out / 'scope.json').write_text(json.dumps({'started_at':now.isoformat(), 'window_start':now.date().isoformat(), 'window_end_exclusive':(now.date()+timedelta(days=28)).isoformat(), 'horizon_days':90, 'sources':selected}, ensure_ascii=False, indent=2))
db.init_db()
with db.collection_lease() as acquired:
    assert acquired
    rows = runner.scrape_sources([s['canal'] for s in selected])
report = {'finished_at':datetime.now(TZ).isoformat(), 'latest_run':db.latest_collection_run(), 'source_diagnostics':db.source_run_diagnostics(), 'observations':len(rows), 'public':len(db.list_public_events())}
(out / 'report.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
(out / 'items.json').write_text(json.dumps(db.collection_items(),ensure_ascii=False,indent=2))
(out / 'public.json').write_text(json.dumps(db.list_public_events(),ensure_ascii=False,indent=2))
failed = [d['source_id'] for d in report['source_diagnostics'] if d['access_status'] != 'ok']
print(json.dumps({'output':str(out), 'observations':report['observations'], 'public':report['public'], 'sources_in_access_error':failed, 'coverage':'not_measured'}, ensure_ascii=False, indent=2))
raise SystemExit(2 if failed or report['latest_run']['status'] != 'ok' else 0)

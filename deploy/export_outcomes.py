#!/usr/bin/env python3
"""Print recent draft decisions as JSON, for the writer box to read before a run.

    ./venv/bin/python deploy/export_outcomes.py                    # last 30 days
    ./venv/bin/python deploy/export_outcomes.py --since 2026-09-01

Read-only. staged_content is left out on purpose: the writer needs what happened
and why, not a second copy of every article body on every run.
"""
import argparse
import json
import os
import sqlite3
import sys
from datetime import datetime, timedelta, timezone

DB_PATH = os.getenv('DATABASE_PATH', os.path.expanduser('~/lawminded-data/lawminded.db'))
FIELDS = ('slug', 'staged_title', 'staged_at', 'decided_at', 'decision', 'via',
          'reason', 'reason_note', 'edited_before_publish', 'edit_summary')


def export(conn, since):
    """Every outcome staged or decided on or after `since` (YYYY-MM-DD)."""
    try:
        rows = conn.execute(
            f'SELECT {", ".join(FIELDS)} FROM draft_outcomes '
            'WHERE staged_at >= ? OR decided_at >= ? ORDER BY staged_at',
            (since, since)).fetchall()
    except sqlite3.OperationalError:
        # The table is created on the first staging after this shipped.
        return []
    return [dict(zip(FIELDS, tuple(r))) for r in rows]


def main(argv=None):
    default_since = (datetime.now(timezone.utc) - timedelta(days=30)).strftime('%Y-%m-%d')
    ap = argparse.ArgumentParser()
    ap.add_argument('--since', default=default_since, help='YYYY-MM-DD')
    args = ap.parse_args(argv)
    conn = sqlite3.connect(os.getenv('DATABASE_PATH', DB_PATH))
    try:
        rows = export(conn, args.since)
    finally:
        conn.close()
    json.dump(rows, sys.stdout, indent=1, ensure_ascii=False)
    print()


if __name__ == '__main__':
    main()

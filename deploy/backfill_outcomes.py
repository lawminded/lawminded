#!/usr/bin/env python3
"""Give a draft that was staged before this feature existed its pending row.

    ./venv/bin/python deploy/backfill_outcomes.py what-is-sebi-plain-english-guide

Without it, deciding such a draft records nothing — and a rejection deletes the
article, so the reason is gone for good. Run once at deploy time, before the
owner touches a draft link.

Slugs are named explicitly on purpose. Not every unpublished article is a draft
awaiting a decision: retired duplicates sit at published=0 too, and giving those
a pending row would put a decision in the data that the owner never made.

staged_at becomes today rather than the real staging date. Re-running is safe:
a pending row is replaced, a decided one is left alone.
"""
import os
import sqlite3
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import outcomes  # noqa: E402

DB_PATH = os.getenv('DATABASE_PATH', os.path.expanduser('~/lawminded-data/lawminded.db'))


def backfill(conn, slugs):
    """Returns what it did, per slug, for the operator to read."""
    done = []
    for slug in slugs:
        row = conn.execute(
            'SELECT title, content, summary, published FROM articles WHERE slug=?',
            (slug,)).fetchone()
        if not row:
            done.append((slug, 'no such article'))
        elif row[3]:
            done.append((slug, 'already published — nothing to decide'))
        elif outcomes._pending(conn, slug):
            done.append((slug, 'already has a pending row'))
        else:
            outcomes.record_staged(conn, slug, row[0], row[1], row[2] or '')
            done.append((slug, 'pending row created'))
    return done


def main(argv=None):
    slugs = list(argv if argv is not None else sys.argv[1:])
    if not slugs:
        print(__doc__.strip().splitlines()[0])
        print('Usage: backfill_outcomes.py <slug> [slug ...]')
        return 1
    conn = sqlite3.connect(os.getenv('DATABASE_PATH', DB_PATH))
    try:
        for slug, what in backfill(conn, slugs):
            print(f'{slug}: {what}')
    finally:
        conn.close()
    return 0


if __name__ == '__main__':
    sys.exit(main())

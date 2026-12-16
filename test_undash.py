"""No em dashes in published articles, on a fresh database or an upgraded one."""
import os
import re
import sqlite3
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault('SECRET_KEY', 'test-key-not-a-real-one')
os.environ['DATABASE_PATH'] = str(Path(tempfile.mkdtemp()) / 'undash-test.db')
sys.path.insert(0, str(Path(__file__).resolve().parent))

import database  # noqa: E402
import undash  # noqa: E402


def _dashed(path):
    """Published rows with an em dash anywhere, or a spaced hyphen used as one
    in a title or summary (ranges like "30 - 60 days" are fine)."""
    db = sqlite3.connect(path)
    rows = db.execute("SELECT title, summary, content FROM articles WHERE published = 1").fetchall()
    db.close()
    hyphen = re.compile(r'\s[-–]\s(?=[A-Za-z])')
    # Quoted statute text (act-quote blocks) keeps its dashes on purpose.
    return sum(1 for t, s, c in rows
               if '—' in (t or '') + (s or '') + undash.ACT_QUOTE.sub('', c or '')
               or hyphen.search(t or '') or hyphen.search(s or ''))


class UndashTest(unittest.TestCase):
    def test_each_example_reads_as_intended(self):
        for src, want in undash.EXAMPLES.items():
            self.assertEqual(undash.undash(src), want)

    def test_fresh_database_has_no_em_dashes(self):
        database.init_db()
        database.seed_articles()
        database.apply_content_migrations()
        self.assertEqual(_dashed(database.DB_PATH), 0)

    def test_upgrade_from_version_8_cleans_existing_rows(self):
        database.init_db()
        database.seed_articles()
        database.apply_content_migrations()
        db = sqlite3.connect(database.DB_PATH)
        db.execute("UPDATE articles SET content = 'Before — after.' "
                   "WHERE slug = 'fpo-further-public-offer-explained'")
        db.execute("PRAGMA user_version = 8")
        db.commit()
        db.close()
        database.apply_content_migrations()
        self.assertEqual(_dashed(database.DB_PATH), 0)


if __name__ == '__main__':
    unittest.main()

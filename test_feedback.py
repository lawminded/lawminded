"""The star-rating endpoint: real ratings are kept, junk is not."""
import os
import sys
import tempfile
import unittest
from pathlib import Path

os.environ.setdefault('SECRET_KEY', 'test-key-not-a-real-one')
os.environ['DATABASE_PATH'] = str(Path(tempfile.mkdtemp()) / 'feedback-test.db')
sys.path.insert(0, str(Path(__file__).resolve().parent))

import database  # noqa: E402
import app as A  # noqa: E402


class FeedbackTest(unittest.TestCase):
    def setUp(self):
        database.init_db()
        A.app.config['WTF_CSRF_ENABLED'] = False
        A.limiter.enabled = False
        self._min = A.MIN_FORM_SECONDS
        A.MIN_FORM_SECONDS = 0          # the dwell check is the contact form's; tested there
        with A.app.app_context():
            db = A.get_db()
            db.execute('DELETE FROM feedback')
            db.commit()
            db.close()
        self.c = A.app.test_client()

    def tearDown(self):
        A.MIN_FORM_SECONDS = self._min

    def post(self, **extra):
        data = {'rating': '4', 'comment': '', 'source': 'download', 'page': 'Board resolution',
                'website': '', 'ft': A.form_token()}
        data.update(extra)
        return self.c.post('/feedback', data=data)

    def rows(self):
        with A.app.app_context():
            db = A.get_db()
            r = db.execute('SELECT rating, comment, source, page FROM feedback').fetchall()
            db.close()
        return [tuple(x) for x in r]

    def test_a_rating_is_kept(self):
        self.assertEqual(self.post(comment='Clear and quick').status_code, 200)
        self.assertEqual(self.rows(), [(4, 'Clear and quick', 'download', 'Board resolution')])

    def test_a_rating_outside_one_to_five_is_refused(self):
        for bad in ('0', '6', 'five', ''):
            self.assertEqual(self.post(rating=bad).status_code, 400, bad)
        self.assertEqual(self.rows(), [])

    def test_bots_are_dropped_quietly(self):
        self.post(website='http://spam.example')        # honeypot filled
        self.post(ft='')                                # no dwell token
        self.post(comment='great prices at https://t.me/x')
        self.assertEqual(self.rows(), [])

    def test_an_unknown_source_is_not_stored_as_given(self):
        self.post(source='<script>')
        self.assertEqual(self.rows()[0][2], 'other')


if __name__ == '__main__':
    unittest.main()

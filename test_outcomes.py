"""Guards stage 1 of the self-learning loop: every draft decision is recorded.
Run with `python3 test_outcomes.py` — no pytest, same as test_draft.py.

The rule that matters most: recording a decision must never stop the decision.
If the outcomes table is broken, Publish still publishes and Reject still rejects.
"""
import os
import sys
import tempfile

# --- imports ---
# Point at a throwaway DB before importing anything that reads DATABASE_PATH at
# import time, and set a signing key before stage_draft or app look for one.
_tmp = tempfile.mkdtemp()
os.environ['DATABASE_PATH'] = os.path.join(_tmp, 'test.db')
os.environ['SECRET_KEY'] = 'test-secret-key'

import outcomes  # noqa: E402
from database import get_db, init_db  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deploy'))
import stage_draft  # noqa: E402

init_db()
# --- end imports ---

BODY = ('<h2>What it is</h2>'
        '<p>PAS-4 is the offer letter. PAS-3 is the return of allotment.</p>')


def test_reasons_outside_the_list_become_other():
    assert outcomes.normalize_reason('weak_headline') == 'weak_headline'
    assert outcomes.normalize_reason(' WEAK_HEADLINE ') == 'weak_headline'
    for junk in ('', None, 'delete everything', 'weak headline'):
        assert outcomes.normalize_reason(junk) == 'other', repr(junk)


def test_markup_changes_alone_are_not_an_edit():
    reflowed = BODY.replace('<p>', '<p class="lead">\n    ')
    assert outcomes.summarize_edit('T', BODY, 'T', reflowed) == (False, '')


def test_an_edit_says_what_changed():
    edited = (BODY.replace('What it is', 'The short answer')
                  .replace('return of allotment.', 'return filed after allotment.'))
    changed, summary = outcomes.summarize_edit('Old headline', BODY, 'New headline', edited)
    assert changed, 'a real edit was not detected'
    assert 'title: "Old headline" -> "New headline"' in summary, summary
    assert 'headings removed: What it is' in summary, summary
    assert 'headings added: The short answer' in summary, summary
    assert 'first text change:' in summary, summary


def _stage(slug, title='Staged Title', content=None):
    stage_draft.stage({'title': title, 'slug': slug, 'category': 'corp',
                       'act': 'Companies Act 2013', 'read_time': '2 min',
                       'summary': 'Summary.', 'content': content or BODY})


def _outcome(slug):
    """(latest row as a dict or None, number of rows for the slug)."""
    db = get_db()
    row = db.execute(
        'SELECT decision, via, reason, reason_note, edited_before_publish, edit_summary '
        'FROM draft_outcomes WHERE slug=? ORDER BY id DESC LIMIT 1', (slug,)).fetchone()
    count = db.execute('SELECT COUNT(*) FROM draft_outcomes WHERE slug=?',
                       (slug,)).fetchone()[0]
    db.close()
    keys = ('decision', 'via', 'reason', 'reason_note', 'edited_before_publish', 'edit_summary')
    return (dict(zip(keys, tuple(row))) if row else None), count


def test_staging_records_a_pending_row():
    _stage('zz-staged')
    row, count = _outcome('zz-staged')
    assert count == 1, f'{count} rows after one staging'
    assert row['decision'] is None, f'a staged draft should be pending: {row}'


def test_restaging_keeps_one_pending_row():
    _stage('zz-restage')
    _stage('zz-restage', title='Second attempt')
    row, count = _outcome('zz-restage')
    assert count == 1, f'{count} pending rows for one draft'
    assert row['decision'] is None


def test_a_decided_row_is_never_overwritten():
    _stage('zz-decided')
    db = get_db()
    assert outcomes.record_published(db, 'zz-decided', 'draft_page', 'Staged Title', BODY)
    assert not outcomes.record_published(db, 'zz-decided', 'admin', 'Other', BODY), \
        'a second publish decided a row that was already decided'
    assert not outcomes.record_rejected(db, 'zz-decided', 'weak_headline'), \
        'a reject overwrote a published outcome'
    db.close()
    row, _ = _outcome('zz-decided')
    assert row['decision'] == 'published' and row['via'] == 'draft_page', row


def test_no_pending_row_means_nothing_is_recorded():
    db = get_db()
    assert not outcomes.record_published(db, 'zz-never-staged', 'admin', 'T', BODY)
    assert not outcomes.record_rejected(db, 'zz-never-staged', 'other', 'note')
    db.close()
    assert _outcome('zz-never-staged') == (None, 0)


def test_recording_helpers_never_raise():
    import sqlite3
    broken = sqlite3.connect(':memory:')        # no draft_outcomes table at all
    assert outcomes.record_published(broken, 'x', 'admin', 'T', BODY) is False
    assert outcomes.record_rejected(broken, 'x', 'other') is False
    broken.close()                               # a closed connection raises on any use
    outcomes.record_staged(broken, 'x', 'T', BODY)


if __name__ == '__main__':
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f'  ok  {name}')
    print('\nDraft outcomes: all checks passed.')

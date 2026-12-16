"""Guards stage 1 of the self-learning loop: every draft decision is recorded.
Run with `python3 test_outcomes.py` — no pytest, same as test_draft.py.

The rule that matters most: recording a decision must never stop the decision.
If the outcomes table is broken, Publish still publishes and Reject still rejects.
"""
import os
import sys
import tempfile
from datetime import datetime, timedelta, timezone

# --- imports ---
# Point at a throwaway DB before importing anything that reads DATABASE_PATH at
# import time, and set a signing key before stage_draft or app look for one.
_tmp = tempfile.mkdtemp()
os.environ['DATABASE_PATH'] = os.path.join(_tmp, 'test.db')
os.environ['SECRET_KEY'] = 'test-secret-key'

import outcomes  # noqa: E402
from database import get_db, init_db  # noqa: E402
from app import app, _draft_serializer  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'deploy'))
import stage_draft  # noqa: E402
import publish_due  # noqa: E402
import export_outcomes  # noqa: E402
import backfill_outcomes  # noqa: E402

init_db()
app.config['WTF_CSRF_ENABLED'] = False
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


def _token(slug):
    return _draft_serializer.dumps(slug)


def test_the_draft_page_offers_every_reject_reason():
    _stage('zz-buttons')
    html_out = app.test_client().get(f'/draft/zz-buttons?t={_token("zz-buttons")}').get_data(as_text=True)
    for value in outcomes.REASONS:
        assert f'value="{value}"' in html_out, f'reason button {value} missing'
    for label in ('Wrong topic', 'Not accurate', 'Too legal / hard to read',
                  'Weak headline', 'Already covered', 'Other'):
        assert label in html_out, f'label "{label}" missing'
    assert 'name="reason_note"' in html_out, 'no field for a reason in the owner\'s words'
    # The note and the reasons share one form, so the note survives any tap. The
    # Enter key fires the first submit button in that form, and it must be Other
    # rather than whichever reason happens to be listed first.
    assert html_out.index('value="other"') < html_out.index('value="wrong_topic"'), \
        'Enter in the note would submit a named reason'


def test_publishing_from_the_draft_page_is_recorded():
    _stage('zz-publish')
    r = app.test_client().post('/draft/zz-publish/publish', data={'t': _token('zz-publish')})
    assert r.status_code == 302, f'publish -> {r.status_code}'
    row, _ = _outcome('zz-publish')
    assert row['decision'] == 'published' and row['via'] == 'draft_page', row
    assert row['edited_before_publish'] == 0, 'publishing untouched counted as an edit'


def test_an_edit_before_publishing_is_captured():
    _stage('zz-edited')
    db = get_db()
    db.execute("UPDATE articles SET title='Owner headline', content=? WHERE slug='zz-edited'",
               (BODY.replace('What it is', 'The short answer'),))
    db.commit()
    db.close()
    app.test_client().post('/draft/zz-edited/publish', data={'t': _token('zz-edited')})
    row, _ = _outcome('zz-edited')
    assert row['edited_before_publish'] == 1, row
    assert 'headings added: The short answer' in row['edit_summary'], row['edit_summary']


def test_each_reject_reason_is_recorded():
    c = app.test_client()
    for reason in outcomes.REASONS:
        slug = f'zz-reject-{reason.replace("_", "-")}'
        _stage(slug)
        r = c.post(f'/draft/{slug}/reject',
                   data={'t': _token(slug), 'reason': reason, 'reason_note': 'Too dry'})
        assert r.status_code == 302, f'reject -> {r.status_code}'
        row, _ = _outcome(slug)
        assert row['decision'] == 'rejected' and row['reason'] == reason, row
        # The owner's own words are kept alongside whichever reason was tapped.
        assert row['reason_note'] == 'Too dry', row


def test_an_unknown_reason_is_stored_as_other():
    _stage('zz-tampered')
    app.test_client().post('/draft/zz-tampered/reject',
                           data={'t': _token('zz-tampered'), 'reason': 'drop table'})
    row, _ = _outcome('zz-tampered')
    assert row['reason'] == 'other', row


def test_a_broken_outcomes_table_never_stops_publish_or_reject():
    c = app.test_client()
    _stage('zz-fragile-pub')
    _stage('zz-fragile-rej')
    db = get_db()
    db.execute('DROP TABLE draft_outcomes')
    db.commit()
    db.close()
    try:
        assert c.post('/draft/zz-fragile-pub/publish',
                      data={'t': _token('zz-fragile-pub')}).status_code == 302
        assert c.get('/article/zz-fragile-pub').status_code == 200, 'publish did not happen'
        assert c.post('/draft/zz-fragile-rej/reject',
                      data={'t': _token('zz-fragile-rej'), 'reason': 'other'}).status_code == 302
        db = get_db()
        gone = db.execute("SELECT 1 FROM articles WHERE slug='zz-fragile-rej'").fetchone()
        db.close()
        assert gone is None, 'reject did not happen'
    finally:
        db = get_db()
        outcomes.ensure_table(db)
        db.close()


def _admin_client():
    c = app.test_client()
    with c.session_transaction() as s:
        s['admin_logged_in'] = True
    return c


def _admin_form(title, content, published):
    form = {'title': title, 'category': 'corp', 'act': 'Companies Act 2013',
            'read_time': '2 min', 'summary': 'Summary.', 'seo_title': '',
            'content': content}
    if published:
        form['published'] = '1'
    return form


def _article_id(slug):
    db = get_db()
    row = db.execute('SELECT id FROM articles WHERE slug=?', (slug,)).fetchone()
    db.close()
    return row[0]


def test_publishing_with_the_admin_checkbox_is_recorded():
    _stage('zz-admin')
    r = _admin_client().post(f'/admin/articles/{_article_id("zz-admin")}/edit',
                             data=_admin_form('Staged Title', BODY, published=True))
    assert r.status_code == 302, f'admin save -> {r.status_code}'
    row, _ = _outcome('zz-admin')
    assert row['decision'] == 'published' and row['via'] == 'admin', row


def test_saving_an_unpublished_draft_in_admin_decides_nothing():
    _stage('zz-admin-save')
    _admin_client().post(f'/admin/articles/{_article_id("zz-admin-save")}/edit',
                         data=_admin_form('Tweaked', BODY, published=False))
    row, _ = _outcome('zz-admin-save')
    assert row['decision'] is None, f'saving without publishing decided the draft: {row}'


def test_an_article_made_directly_in_admin_records_nothing():
    db = get_db()
    db.execute("DELETE FROM articles WHERE slug='zz-handmade'")
    db.execute('INSERT INTO articles (title, slug, category, act, read_time, summary, '
               "content, published) VALUES ('Handmade','zz-handmade','corp','Act','2 min',"
               "'Summary.',?,0)", (BODY,))
    db.commit()
    db.close()
    _admin_client().post(f'/admin/articles/{_article_id("zz-handmade")}/edit',
                         data=_admin_form('Handmade', BODY, published=True))
    assert _outcome('zz-handmade') == (None, 0)


def test_scheduled_publishing_is_recorded():
    _stage('zz-scheduled')
    db = get_db()
    db.execute("UPDATE articles SET publish_on='2000-01-01' WHERE slug='zz-scheduled'")
    db.commit()
    db.close()
    conn = publish_due._conn()
    published = publish_due.publish_due(conn, '2026-09-11')
    conn.close()
    assert 'zz-scheduled' in [r['slug'] for r in published], 'scheduler skipped the due draft'
    row, _ = _outcome('zz-scheduled')
    assert row['decision'] == 'published' and row['via'] == 'scheduled', row


def test_export_lists_decisions_without_article_bodies():
    _stage('zz-export')
    app.test_client().post('/draft/zz-export/reject',
                           data={'t': _token('zz-export'), 'reason': 'weak_headline'})
    db = get_db()
    rows = export_outcomes.export(db, '2000-01-01')
    db.close()
    mine = [r for r in rows if r['slug'] == 'zz-export']
    assert mine and mine[0]['decision'] == 'rejected', mine
    assert mine[0]['reason'] == 'weak_headline', mine
    assert all('staged_content' not in r for r in rows), 'export leaked article bodies'


def test_export_leaves_out_anything_older_than_since():
    # Without this, a backwards comparison would quietly export the lot.
    _stage('zz-cutoff')
    db = get_db()
    # staged_at is IST wall-clock (outcomes.IST); a UTC 'tomorrow' is still today
    # in IST between midnight and 05:30, and the test failed every night then.
    tomorrow = (datetime.now(outcomes.IST) + timedelta(days=1)).strftime('%Y-%m-%d')
    after = export_outcomes.export(db, tomorrow)
    before = export_outcomes.export(db, '2000-01-01')
    db.close()
    assert not [r for r in after if r['slug'] == 'zz-cutoff'], after
    assert [r for r in before if r['slug'] == 'zz-cutoff'], before


def test_export_before_anything_was_staged_is_empty():
    import sqlite3
    empty = sqlite3.connect(':memory:')
    assert export_outcomes.export(empty, '2000-01-01') == []
    empty.close()


def test_export_command_prints_json():
    import io
    import json
    from contextlib import redirect_stdout
    buf = io.StringIO()
    with redirect_stdout(buf):
        export_outcomes.main(['--since', '2000-01-01'])
    parsed = json.loads(buf.getvalue())
    assert isinstance(parsed, list), f'not a JSON list: {buf.getvalue()[:80]}'


def test_rewriting_only_the_blurb_still_counts_as_an_edit():
    """The summary is the line readers see on the card, and the owner does
    rewrite it. Recording that as 'accepted untouched' would teach the writer
    the opposite of what happened."""
    _stage('zz-blurb')
    form = _admin_form('Staged Title', BODY, published=True)
    form['summary'] = 'A completely different blurb for the card.'
    _admin_client().post(f'/admin/articles/{_article_id("zz-blurb")}/edit',
                         data=form, follow_redirects=True)
    row, _ = _outcome('zz-blurb')
    assert row['edited_before_publish'] == 1, dict(row)
    assert 'blurb' in row['edit_summary'], row['edit_summary']


def test_times_are_ist_like_every_other_date_here():
    """UTC here would put a decision 5.5 hours before the article it decided."""
    _stage('zz-clock')
    app.test_client().post('/draft/zz-clock/publish', data={'t': _token('zz-clock')})
    db = get_db()
    staged, decided = db.execute(
        'SELECT staged_at, decided_at FROM draft_outcomes WHERE slug=?',
        ('zz-clock',)).fetchone()
    db.close()
    now_ist = datetime.now(timezone(timedelta(hours=5, minutes=30)))
    for stamp in (staged, decided):
        apart = abs((datetime.strptime(stamp, '%Y-%m-%d %H:%M:%S')
                     - now_ist.replace(tzinfo=None)).total_seconds())
        assert apart < 120, f'{stamp} is not IST now ({apart:.0f}s adrift)'


def test_deleting_a_draft_in_admin_closes_its_row():
    """Otherwise the row waits forever, and an article that later reuses the
    slug inherits it — recorded as an edit of a body it never had."""
    _stage('zz-deleted')
    _admin_client().post(f'/admin/articles/{_article_id("zz-deleted")}/delete',
                         follow_redirects=True)
    row, count = _outcome('zz-deleted')
    assert row['decision'] == 'rejected' and row['via'] == 'admin', dict(row)
    assert row['reason_note'] == 'deleted from admin', dict(row)
    _stage('zz-deleted')
    assert count == 1 and _outcome('zz-deleted')[1] == 2, 'the closed row was reused'


def test_backfill_gives_an_older_draft_a_row_to_decide():
    """The drafts staged before this existed have no pending row, so rejecting
    one would delete the article and record nothing."""
    _stage('zz-old')
    db = get_db()
    db.execute('DELETE FROM draft_outcomes WHERE slug=?', ('zz-old',))   # as if pre-feature
    db.commit()
    assert backfill_outcomes.backfill(db, ['zz-old'])[0][1] == 'pending row created'
    assert backfill_outcomes.backfill(db, ['zz-old'])[0][1] == 'already has a pending row'
    assert 'no such article' in backfill_outcomes.backfill(db, ['zz-nothing'])[0][1]
    db.close()
    app.test_client().post('/draft/zz-old/reject',
                           data={'t': _token('zz-old'), 'reason': 'not_accurate'})
    row, _ = _outcome('zz-old')
    assert row['decision'] == 'rejected' and row['reason'] == 'not_accurate', dict(row)


if __name__ == '__main__':
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f'  ok  {name}')
    print('\nDraft outcomes: all checks passed.')

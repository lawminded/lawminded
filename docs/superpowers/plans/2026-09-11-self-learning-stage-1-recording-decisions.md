# Self-Learning Stage 1 — Recording Decisions Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Record every draft decision — published or rejected, the reject reason, how it was published, and what the owner edited first — so later stages have evidence to learn from.

**Architecture:** One dependency-free module, `outcomes.py`, owns the `draft_outcomes` table and every read and write to it. The staging script creates a pending row; the three publish paths (draft page, admin checkbox, scheduled publisher) and the reject route each call one helper after their own commit, inside a try that can never stop the decision. A read-only export script hands recent decisions to the writer box.

**Tech Stack:** Python 3 standard library, SQLite, Flask/Jinja (existing app), plain-script tests.

**Spec:** `docs/superpowers/specs/2026-09-11-self-learning-automation-design.md`, section 1. Stages 2–4 get their own plans.

## Global Constraints

- Standard library only. No new dependencies — the web server has about 1 GB of RAM.
- Tests are plain scripts run as `/usr/bin/python3 test_outcomes.py` from the repo root. No pytest, no fixtures — the same style as `test_draft.py`. On the Mac use `/usr/bin/python3`, which has Flask installed.
- Recording a decision must never stop the decision. Every writer in `outcomes.py` catches its own exceptions and returns; callers call it **after** their own commit.
- `outcomes.py` must not import Flask, `app` or `database`.
- Reject reason values, exactly: `wrong_topic`, `not_accurate`, `too_legal`, `weak_headline`, `already_covered`, `other`. Anything else is stored as `other`.
- Reject button labels, exactly: "Wrong topic", "Not accurate", "Too legal / hard to read", "Weak headline", "Already covered", "Other".
- `reason_note` is kept only when the reason is `other`, trimmed, at most 200 characters.
- An edit is judged on visible text, never raw HTML — the admin form runs content through `sanitize_html`, which changes markup without the owner touching a word.
- Only a pending row (`decision IS NULL`) is ever decided. A decided row is never overwritten.
- State-changing routes stay POST-only and keep the existing CSRF token and signed `t` field.
- `deploy/export_outcomes.py` never outputs `staged_content`.
- Nothing is deployed to the live site without the owner's go-ahead (working agreement).

## File Structure

| File | Responsibility |
|---|---|
| Create `outcomes.py` | Table schema, reason normalisation, edit summary, record staged/published/rejected |
| Create `test_outcomes.py` | Every test for this stage |
| Create `deploy/export_outcomes.py` | Read-only JSON export of recent decisions |
| Modify `deploy/stage_draft.py` | Record a pending row when a draft is staged |
| Modify `app.py` | Draft publish, draft reject, admin checkbox publish call the helpers |
| Modify `deploy/publish_due.py` | Scheduled publish calls the helper |
| Modify `templates/article.html` | Reject button becomes the six reason buttons |
| Modify `static/css/style.css` | Styles for the reason panel |

---

### Task 1: Reason normalisation and edit summary

**Files:**
- Create: `outcomes.py`
- Create: `test_outcomes.py`

**Interfaces:**
- Consumes: nothing.
- Produces:
  - `outcomes.REASONS: tuple[str, ...]`
  - `outcomes.normalize_reason(value: str | None) -> str`
  - `outcomes.summarize_edit(staged_title: str, staged_content: str, final_title: str, final_content: str) -> tuple[bool, str]`

- [ ] **Step 1: Write the failing tests**

Create `test_outcomes.py`:

```python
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


if __name__ == '__main__':
    for name, fn in sorted(globals().items()):
        if name.startswith('test_'):
            fn()
            print(f'  ok  {name}')
    print('\nDraft outcomes: all checks passed.')
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: FAIL with `ModuleNotFoundError: No module named 'outcomes'`

- [ ] **Step 3: Write the implementation**

Create `outcomes.py`:

```python
"""Draft decisions: what was published, what was rejected and why, and what the
owner changed before publishing. Stage 1 of the self-learning design in
docs/superpowers/specs/2026-09-11-self-learning-automation-design.md.

No Flask import. deploy/stage_draft.py and deploy/publish_due.py use this on a
1 GB server without loading the whole app.
"""
import difflib
import html
import re

REASONS = ('wrong_topic', 'not_accurate', 'too_legal',
           'weak_headline', 'already_covered', 'other')


def normalize_reason(value):
    """A reason from the fixed list, or 'other'. A tampered or stale form value
    is still a rejection worth recording, never an error."""
    value = (value or '').strip().lower()
    return value if value in REASONS else 'other'


def _text(content):
    no_tags = re.sub(r'<[^>]+>', ' ', content or '')
    return re.sub(r'\s+', ' ', html.unescape(no_tags)).strip()


def _headings(content):
    return [_text(h) for h in re.findall(r'<h2[^>]*>(.*?)</h2>', content or '', re.S)]


def _sentences(text):
    return [s for s in re.split(r'(?<=[.!?])\s+', text) if s]


def summarize_edit(staged_title, staged_content, final_title, final_content):
    """(edited, summary) comparing what the writer staged with what went live.

    Judged on visible text, not raw HTML: the admin form runs content through
    sanitize_html, which can change markup without the owner changing a word,
    and that must not be recorded as an edit.
    """
    parts = []
    if (staged_title or '').strip() != (final_title or '').strip():
        parts.append(f'title: "{staged_title}" -> "{final_title}"')

    before, after = _headings(staged_content), _headings(final_content)
    removed = [h for h in before if h not in after]
    added = [h for h in after if h not in before]
    if removed:
        parts.append('headings removed: ' + '; '.join(removed))
    if added:
        parts.append('headings added: ' + '; '.join(added))

    old_s = _sentences(_text(staged_content))
    new_s = _sentences(_text(final_content))
    if old_s != new_s:
        matcher = difflib.SequenceMatcher(a=old_s, b=new_s, autojunk=False)
        for tag, i1, i2, j1, j2 in matcher.get_opcodes():
            if tag != 'equal':
                was = ' '.join(old_s[i1:i2])[:140]
                now = ' '.join(new_s[j1:j2])[:140]
                parts.append(f'first text change: "{was}" -> "{now}"')
                break
        delta = len(_text(final_content).split()) - len(_text(staged_content).split())
        parts.append(f'words {delta:+d}')

    return (bool(parts), ' | '.join(parts))
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: three `ok` lines, then `Draft outcomes: all checks passed.`

- [ ] **Step 5: Commit**

```bash
git add outcomes.py test_outcomes.py
git commit -m "Summarise what the owner changed in a draft before publishing"
```

---

### Task 2: The table, recording helpers, and staging

**Files:**
- Modify: `outcomes.py`
- Modify: `deploy/stage_draft.py` (imports after `from itsdangerous import URLSafeSerializer`; `stage()`)
- Modify: `test_outcomes.py`

**Interfaces:**
- Consumes: `normalize_reason`, `summarize_edit` from Task 1.
- Produces:
  - `outcomes.ensure_table(conn) -> None`
  - `outcomes.record_staged(conn, slug: str, title: str, content: str) -> None`
  - `outcomes.record_published(conn, slug: str, via: str, final_title: str, final_content: str) -> bool` — `via` is `'draft_page'`, `'admin'` or `'scheduled'`; returns `True` only when a pending row was decided
  - `outcomes.record_rejected(conn, slug: str, reason: str | None, note: str | None = '') -> bool`
  - `stage_draft.stage(article: dict) -> str` now also records a pending row

- [ ] **Step 1: Write the failing tests**

In `test_outcomes.py`, replace everything between `# --- imports ---` and `# --- end imports ---` with:

```python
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
```

Then add these functions above `if __name__ == '__main__':`:

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: FAIL with `AttributeError: module 'outcomes' has no attribute 'record_published'` in `test_a_decided_row_is_never_overwritten`, the first new test alphabetically — the recording helpers do not exist yet.

- [ ] **Step 3: Add the table and recording helpers to `outcomes.py`**

Add `import sys` to the imports at the top of `outcomes.py`, so they read:

```python
import difflib
import html
import re
import sys
```

Then append to the end of `outcomes.py`:

```python
SCHEMA = '''
CREATE TABLE IF NOT EXISTS draft_outcomes (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    slug TEXT NOT NULL,
    staged_title TEXT NOT NULL,
    staged_content TEXT NOT NULL,
    staged_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    decided_at TIMESTAMP,
    decision TEXT,
    via TEXT,
    reason TEXT,
    reason_note TEXT,
    edited_before_publish INTEGER DEFAULT 0,
    edit_summary TEXT DEFAULT ''
);
'''


def ensure_table(conn):
    conn.executescript(SCHEMA)


def _warn(what, slug, error):
    print(f'outcomes.{what}({slug}) failed: {error!r}', file=sys.stderr)


def _pending(conn, slug):
    return conn.execute(
        'SELECT id, staged_title, staged_content FROM draft_outcomes '
        'WHERE slug=? AND decision IS NULL ORDER BY id DESC LIMIT 1', (slug,)).fetchone()


def record_staged(conn, slug, title, content):
    """One pending row per slug. Re-staging replaces it, mirroring the
    delete-then-insert stage_draft.py already does for the article itself."""
    try:
        ensure_table(conn)
        conn.execute('DELETE FROM draft_outcomes WHERE slug=? AND decision IS NULL', (slug,))
        conn.execute('INSERT INTO draft_outcomes (slug, staged_title, staged_content) '
                     'VALUES (?,?,?)', (slug, title, content))
        conn.commit()
    except Exception as e:                           # noqa: BLE001
        _warn('record_staged', slug, e)


def record_published(conn, slug, via, final_title, final_content):
    """Decide the pending row for a draft that just went live. Returns False, and
    records nothing, when there is no pending row: an article created straight in
    admin never had one, and a decided row is never overwritten."""
    try:
        row = _pending(conn, slug)
        if not row:
            return False
        edited, summary = summarize_edit(row[1], row[2], final_title, final_content)
        conn.execute(
            "UPDATE draft_outcomes SET decision='published', via=?, "
            'decided_at=CURRENT_TIMESTAMP, edited_before_publish=?, edit_summary=? '
            'WHERE id=?', (via, int(edited), summary, row[0]))
        conn.commit()
        return True
    except Exception as e:                           # noqa: BLE001
        _warn('record_published', slug, e)
        return False


def record_rejected(conn, slug, reason, note=''):
    """Decide the pending row for a rejected draft. The note is kept only for
    'other', where it is the whole reason."""
    try:
        row = _pending(conn, slug)
        if not row:
            return False
        reason = normalize_reason(reason)
        note = (note or '').strip()[:200] if reason == 'other' else ''
        conn.execute(
            "UPDATE draft_outcomes SET decision='rejected', via='draft_page', "
            'decided_at=CURRENT_TIMESTAMP, reason=?, reason_note=? WHERE id=?',
            (reason, note, row[0]))
        conn.commit()
        return True
    except Exception as e:                           # noqa: BLE001
        _warn('record_rejected', slug, e)
        return False
```

- [ ] **Step 4: Record staging in `deploy/stage_draft.py`**

Directly after the line `from itsdangerous import URLSafeSerializer`, add:

```python
# outcomes.py lives at the repo root. It has no Flask dependency, so importing
# it here keeps this script as light as it has always been.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import outcomes  # noqa: E402
```

In `stage()`, replace:

```python
    conn.commit()
    conn.close()
    return f'{SITE_URL}/draft/{article["slug"]}?t={sign(article["slug"])}'
```

with:

```python
    conn.commit()
    # After the article's own commit: recording can never stop a draft being staged.
    outcomes.record_staged(conn, article['slug'], article['title'], article['content'])
    conn.close()
    return f'{SITE_URL}/draft/{article["slug"]}?t={sign(article["slug"])}'
```

- [ ] **Step 5: Run the tests to verify they pass**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: eight `ok` lines, then `Draft outcomes: all checks passed.` Warning lines from `test_recording_helpers_never_raise` on stderr are expected.

Run: `/usr/bin/python3 test_draft.py`
Expected: `Draft approval flow: all checks passed.`

- [ ] **Step 6: Commit**

```bash
git add outcomes.py deploy/stage_draft.py test_outcomes.py
git commit -m "Keep a pending record of every staged draft"
```

---

### Task 3: Draft page publish and reject, with reason buttons

**Files:**
- Modify: `app.py` (`import act` line near the top; `draft_publish`; `draft_reject`)
- Modify: `templates/article.html` (the Reject form inside `{% if draft_token %}`)
- Modify: `static/css/style.css` (after the `.draft-bar__actions form{margin:0;}` rule)
- Modify: `test_outcomes.py`

**Interfaces:**
- Consumes: `outcomes.record_published`, `outcomes.record_rejected`, `outcomes.REASONS`, test helpers `_stage` and `_outcome` from Task 2.
- Produces: `POST /draft/<slug>/reject` accepts form fields `reason` and `reason_note`; `app.outcomes` is importable for Task 4.

Design note: the spec says "Other" reveals a one-line field. Here the field sits beside the Other button inside the opened Reject panel, with no JavaScript. It is a separate form, so pressing Enter in the field submits Other and not the first reason button.

- [ ] **Step 1: Write the failing tests**

In `test_outcomes.py`, replace everything between `# --- imports ---` and `# --- end imports ---` with:

```python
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

init_db()
app.config['WTF_CSRF_ENABLED'] = False
# --- end imports ---
```

Then add these functions above `if __name__ == '__main__':`:

```python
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
    assert 'name="reason_note"' in html_out, 'no field for an "other" reason'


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
        expected_note = 'Too dry' if reason == 'other' else ''
        assert row['reason_note'] == expected_note, row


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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: FAIL with an `AssertionError` in `test_an_edit_before_publishing_is_captured` — the draft route does not record anything yet, so the row is still pending with `edited_before_publish` at 0. (`test_a_broken_outcomes_table_never_stops_publish_or_reject` already passes at this point: publishing and rejecting work before any wiring, which is exactly what it guards.)

- [ ] **Step 3: Wire the draft routes in `app.py`**

Replace the line `import act` with:

```python
import act
import outcomes
```

In `draft_publish`, replace:

```python
    db.execute('UPDATE articles SET published=1, publish_on=NULL, created_at=?, '
               'updated_at=? WHERE id=?', (now, now, row['id']))
    db.commit()
    db.close()
```

with:

```python
    db.execute('UPDATE articles SET published=1, publish_on=NULL, created_at=?, '
               'updated_at=? WHERE id=?', (now, now, row['id']))
    db.commit()
    # After the commit, so recording the decision can never undo the decision.
    outcomes.record_published(db, slug, 'draft_page', row['title'], row['content'])
    db.close()
```

In `draft_reject`, replace:

```python
    db.execute('DELETE FROM articles WHERE id=?', (row['id'],))
    db.commit()
    db.close()
```

with:

```python
    db.execute('DELETE FROM articles WHERE id=?', (row['id'],))
    db.commit()
    # The article row is gone, but the outcome row keeps what was staged and why
    # it was turned down, so a later lesson has something to point at.
    outcomes.record_rejected(db, slug, request.form.get('reason'),
                             request.form.get('reason_note'))
    db.close()
```

- [ ] **Step 4: Replace the Reject form in `templates/article.html`**

Replace:

```html
    <form method="POST" action="{{ url_for('draft_reject', slug=article['slug']) }}"
          onsubmit="return confirm('Delete this draft?');">
      <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
      <input type="hidden" name="t" value="{{ draft_token }}">
      <button type="submit" class="btn-secondary">Reject</button>
    </form>
```

with:

```html
    <details class="draft-reject">
      <summary class="btn-secondary">Reject</summary>
      <div class="draft-reject__panel">
        <p class="draft-reject__label">Why? One tap — it teaches the writer.</p>
        <form method="POST" action="{{ url_for('draft_reject', slug=article['slug']) }}"
              class="draft-reject__reasons" onsubmit="return confirm('Delete this draft?');">
          <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
          <input type="hidden" name="t" value="{{ draft_token }}">
          <button type="submit" name="reason" value="wrong_topic">Wrong topic</button>
          <button type="submit" name="reason" value="not_accurate">Not accurate</button>
          <button type="submit" name="reason" value="too_legal">Too legal / hard to read</button>
          <button type="submit" name="reason" value="weak_headline">Weak headline</button>
          <button type="submit" name="reason" value="already_covered">Already covered</button>
        </form>
        <form method="POST" action="{{ url_for('draft_reject', slug=article['slug']) }}"
              class="draft-reject__note" onsubmit="return confirm('Delete this draft?');">
          <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
          <input type="hidden" name="t" value="{{ draft_token }}">
          <input type="text" name="reason_note" maxlength="200"
                 placeholder="Something else? Say it in one line" aria-label="Other reason">
          <button type="submit" name="reason" value="other">Other</button>
        </form>
      </div>
    </details>
```

- [ ] **Step 5: Style the reason panel in `static/css/style.css`**

Directly after the line `.draft-bar__actions form{margin:0;}`, add:

```css
.draft-reject{position:relative;}
.draft-reject>summary{list-style:none;cursor:pointer;}
.draft-reject>summary::-webkit-details-marker{display:none;}
.draft-reject__panel{display:flex;flex-direction:column;gap:.6rem;margin-top:.7rem;max-width:34rem;}
.draft-reject__label{margin:0;font-family:var(--uf);font-size:.85rem;color:var(--muted);}
.draft-reject__reasons{display:flex;flex-wrap:wrap;gap:.5rem;margin:0;}
.draft-reject__panel button{font:inherit;font-size:.85rem;padding:.45rem .8rem;cursor:pointer;
  border:1px solid var(--border);border-radius:var(--r-sm);background:var(--card-bg);color:var(--dark);}
.draft-reject__panel button:hover{border-color:var(--gold);}
.draft-reject__note{display:flex;gap:.5rem;margin:0;}
.draft-reject__note input{flex:1;font:inherit;font-size:.85rem;padding:.45rem .6rem;
  border:1px solid var(--border);border-radius:var(--r-sm);background:var(--card-bg);color:var(--dark);}
```

- [ ] **Step 6: Run the tests to verify they pass**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: fourteen `ok` lines, then `Draft outcomes: all checks passed.`

Run: `/usr/bin/python3 test_draft.py`
Expected: `Draft approval flow: all checks passed.` — `test_reject_removes_the_draft` posts no `reason`, which must still reject.

- [ ] **Step 7: Commit**

```bash
git add app.py templates/article.html static/css/style.css test_outcomes.py
git commit -m "Ask why a draft was rejected, with one tap"
```

---

### Task 4: Admin checkbox and scheduled publishing

**Files:**
- Modify: `app.py` (`admin_article_edit`)
- Modify: `deploy/publish_due.py` (imports; `publish_due()`)
- Modify: `test_outcomes.py`

**Interfaces:**
- Consumes: `outcomes.record_published`; helpers `_stage`, `_outcome` from Task 2.
- Produces: all three publish paths record through `outcomes.record_published`.

- [ ] **Step 1: Write the failing tests**

In `test_outcomes.py`, add this line inside the imports block, directly after `import stage_draft  # noqa: E402`:

```python
import publish_due  # noqa: E402
```

Then add these functions above `if __name__ == '__main__':`:

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: FAIL in `test_publishing_with_the_admin_checkbox_is_recorded` — `row['decision']` is still `None`.

- [ ] **Step 3: Record the admin checkbox path in `app.py`**

In `admin_article_edit`, replace:

```python
        db.commit()
        db.close()
        flash('Article updated successfully.', 'success')
```

with:

```python
        db.commit()
        # Only the moment an unpublished draft goes live counts as a decision.
        # Re-saving a live article, or saving a draft without publishing it,
        # records nothing.
        if art['published'] == 0 and published == 1:
            outcomes.record_published(db, art['slug'], 'admin', title, content_html)
        db.close()
        flash('Article updated successfully.', 'success')
```

- [ ] **Step 4: Record the scheduled path in `deploy/publish_due.py`**

Replace:

```python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_draft  # noqa: E402  (reuses its .env loading, signing and notify)
```

with:

```python
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import stage_draft  # noqa: E402  (reuses its .env loading, signing and notify)

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import outcomes  # noqa: E402
```

In `publish_due()`, replace:

```python
    due = conn.execute(
        'SELECT id, slug, title FROM articles '
        'WHERE published=0 AND publish_on IS NOT NULL AND publish_on <= ?',
        (today,)).fetchall()
```

with:

```python
    due = conn.execute(
        'SELECT id, slug, title, content FROM articles '
        'WHERE published=0 AND publish_on IS NOT NULL AND publish_on <= ?',
        (today,)).fetchall()
```

and replace:

```python
    if out:
        conn.commit()
    return out
```

with:

```python
    if out:
        conn.commit()
        # After the commit: a recording failure must not unpublish anything.
        for row in out:
            outcomes.record_published(conn, row['slug'], 'scheduled',
                                      row['title'], row['content'])
    return out
```

- [ ] **Step 5: Run the tests to verify they pass**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: eighteen `ok` lines, then `Draft outcomes: all checks passed.`

- [ ] **Step 6: Commit**

```bash
git add app.py deploy/publish_due.py test_outcomes.py
git commit -m "Record drafts published from admin or on their scheduled date"
```

---

### Task 5: Export for the writer box

**Files:**
- Create: `deploy/export_outcomes.py`
- Modify: `test_outcomes.py`

**Interfaces:**
- Consumes: the `draft_outcomes` table from Task 2.
- Produces:
  - `export_outcomes.FIELDS: tuple[str, ...]`
  - `export_outcomes.export(conn, since: str) -> list[dict]`
  - CLI: `./venv/bin/python deploy/export_outcomes.py [--since YYYY-MM-DD]` prints a JSON array; default `--since` is 30 days ago (UTC date)

- [ ] **Step 1: Write the failing tests**

In `test_outcomes.py`, add this line inside the imports block, directly after `import publish_due  # noqa: E402`:

```python
import export_outcomes  # noqa: E402
```

Then add these functions above `if __name__ == '__main__':`:

```python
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
```

- [ ] **Step 2: Run the tests to verify they fail**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: FAIL with `ModuleNotFoundError: No module named 'export_outcomes'`

- [ ] **Step 3: Write `deploy/export_outcomes.py`**

```python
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
```

- [ ] **Step 4: Run the tests to verify they pass**

Run: `/usr/bin/python3 test_outcomes.py`
Expected: twenty-one `ok` lines, then `Draft outcomes: all checks passed.`

- [ ] **Step 5: Commit**

```bash
git add deploy/export_outcomes.py test_outcomes.py
git commit -m "Export recent draft decisions for the writer box"
```

---

### Task 6: Full suite, deploy, and live check

**Files:** none changed; this task ships and verifies.

**Interfaces:**
- Consumes: everything above.
- Produces: stage 1 live on lawminded.in.

- [ ] **Step 1: Run every suite**

```bash
for t in test_outcomes.py test_draft.py test_seo.py test_security.py test_poll.py test_resend.py test_indexnow.py; do printf "%-20s " "$t"; /usr/bin/python3 "$t" >/tmp/lm-test.txt 2>&1 && tail -1 /tmp/lm-test.txt || { echo FAILED; tail -5 /tmp/lm-test.txt; }; done
```

Expected: every line ends in its suite's passing message, none says `FAILED`. If `test_seo.py` fails naming a pending draft, delete `instance/lawminded.db` and rerun — a known local-only artefact.

- [ ] **Step 2: Get the owner's go-ahead to deploy**

Per the working agreement, ask before anything reaches the live site. Stop here until the owner says yes.

- [ ] **Step 3: Merge to main and deploy**

```bash
git fetch origin && git rebase origin/main && git push origin HEAD:main
```

```bash
ssh -i ~/Downloads/ssh-key-2026-06-27.key ubuntu@161.118.176.94 'cd ~/lawminded && ./deploy/update.sh'
```

Expected: `✅ Deployed.`

- [ ] **Step 4: Verify live without touching a real draft**

```bash
ssh -i ~/Downloads/ssh-key-2026-06-27.key ubuntu@161.118.176.94 'cd ~/lawminded && ./venv/bin/python deploy/export_outcomes.py'
```

Expected: `[]` — no draft has been staged since the deploy, so the table does not exist yet, and the export must say so quietly rather than crash.

```bash
ssh -i ~/Downloads/ssh-key-2026-06-27.key ubuntu@161.118.176.94 'cd ~/lawminded && ./venv/bin/python -c "
import sys; sys.path.insert(0, \"deploy\")
import stage_draft
print(stage_draft.SITE_URL + \"/draft/pas-3-vs-pas-4?t=\" + stage_draft.sign(\"pas-3-vs-pas-4\"))
"'
```

Open the printed link, which is the pending PAS-3 vs PAS-4 draft. Expected: a Reject control that opens to the five reason buttons, a one-line field and an Other button. **Do not press any of them** — that draft is real and awaiting the owner.

- [ ] **Step 5: Confirm the first real decision is captured**

After the owner next publishes or rejects any draft:

```bash
ssh -i ~/Downloads/ssh-key-2026-06-27.key ubuntu@161.118.176.94 'cd ~/lawminded && ./venv/bin/python deploy/export_outcomes.py --since 2026-09-11'
```

Expected: one object per draft decided since deployment, with `decision`, `via`, and `reason` filled in. Drafts staged **before** the deploy — the SEBI guide and PAS-3 vs PAS-4 — have no pending row and correctly record nothing.

"""Draft decisions: what was published, what was rejected and why, and what the
owner changed before publishing. Stage 1 of the self-learning design in
docs/superpowers/specs/2026-09-11-self-learning-automation-design.md.

No Flask import. deploy/stage_draft.py and deploy/publish_due.py use this on a
1 GB server without loading the whole app.
"""
import difflib
import html
import re
import sys
from datetime import datetime, timedelta, timezone

REASONS = ('wrong_topic', 'not_accurate', 'too_legal',
           'weak_headline', 'already_covered', 'other')

# Every other date in this database is IST wall-clock. SQLite's CURRENT_TIMESTAMP
# is UTC, and mixing the two here would put a decision 5.5 hours before the
# article it decided — database.py carries a comment about the same trap.
IST = timezone(timedelta(hours=5, minutes=30))


def _now():
    return datetime.now(IST).strftime('%Y-%m-%d %H:%M:%S')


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

    # Capped: a draft whose every heading was rewritten produces a long string,
    # and this ships to the writer box on every run for thirty days.
    return (bool(parts), ' | '.join(parts)[:500])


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
    # Every decision goes through here, so this is the one place that can
    # guarantee the table exists on a database where nothing was ever staged —
    # an older draft, or the first cron run after this went out. Without it the
    # deciders warn to stderr, and cron mails stderr.
    # ensure_table uses executescript, which commits whatever the connection has
    # open. Safe here because callers commit their own work before recording.
    ensure_table(conn)
    return conn.execute(
        'SELECT id, staged_title, staged_content FROM draft_outcomes '
        'WHERE slug=? AND decision IS NULL ORDER BY id DESC LIMIT 1', (slug,)).fetchone()


def _body(summary, content):
    """What gets compared. The blurb on the blog card is the line most readers
    see, and the owner does edit it, so a rewrite of it has to count as an edit.
    Joined rather than stored apart: one string, one comparison, no way for the
    two sides to drift."""
    return ((summary or '').strip() + '\n' + (content or '')).strip()


def record_staged(conn, slug, title, content, summary=''):
    """One pending row per slug. Re-staging replaces it, mirroring the
    delete-then-insert stage_draft.py already does for the article itself."""
    try:
        ensure_table(conn)
        conn.execute('DELETE FROM draft_outcomes WHERE slug=? AND decision IS NULL', (slug,))
        conn.execute('INSERT INTO draft_outcomes (slug, staged_title, staged_content, staged_at) '
                     'VALUES (?,?,?,?)', (slug, title, _body(summary, content), _now()))
        conn.commit()
    except Exception as e:                           # noqa: BLE001
        _warn('record_staged', slug, e)


def record_published(conn, slug, via, final_title, final_content, final_summary=''):
    """Decide the pending row for a draft that just went live. Returns False, and
    records nothing, when there is no pending row: an article created straight in
    admin never had one, and a decided row is never overwritten."""
    try:
        row = _pending(conn, slug)
        if not row:
            return False
        edited, summary = summarize_edit(row[1], row[2], final_title,
                                         _body(final_summary, final_content))
        conn.execute(
            "UPDATE draft_outcomes SET decision='published', via=?, "
            'decided_at=?, edited_before_publish=?, edit_summary=? '
            'WHERE id=?', (via, _now(), int(edited), summary, row[0]))
        conn.commit()
        return True
    except Exception as e:                           # noqa: BLE001
        _warn('record_published', slug, e)
        return False


def record_rejected(conn, slug, reason, note='', via='draft_page'):
    """Decide the pending row for a rejected draft. The note is kept whatever the
    reason: the owner asked for it, and 'weak headline — it buries the deadline'
    teaches more than either half alone."""
    try:
        row = _pending(conn, slug)
        if not row:
            return False
        reason = normalize_reason(reason)
        note = (note or '').strip()[:200]
        conn.execute(
            'UPDATE draft_outcomes SET decision=?, via=?, '
            'decided_at=?, reason=?, reason_note=? WHERE id=?',
            ('rejected', via, _now(), reason, note, row[0]))
        conn.commit()
        return True
    except Exception as e:                           # noqa: BLE001
        _warn('record_rejected', slug, e)
        return False

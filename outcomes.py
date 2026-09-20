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

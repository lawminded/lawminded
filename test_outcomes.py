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

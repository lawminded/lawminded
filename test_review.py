"""Guards the review link: a draft shared with outside reviewers (Dec 2026, the
CA Foundation notes). Run with `python3 test_review.py`.

What must hold: the draft stays invisible without the signed link; the link
lets people read and comment but never publish; and a bot cannot fill the page
with comments.
"""
import os
import tempfile
import time

_tmp = tempfile.mkdtemp()
os.environ['DATABASE_PATH'] = os.path.join(_tmp, 'test.db')

import app as app_module  # noqa: E402
from app import app, _draft_serializer, _review_serializer, form_token  # noqa: E402
from database import get_db  # noqa: E402

SLUG = 'zzz-review-test'
app.config['WTF_CSRF_ENABLED'] = False
app.config['RATELIMIT_ENABLED'] = False
app_module.MIN_FORM_SECONDS = 0          # the dwell check is tested by its own form tests


def _insert(published=0):
    db = get_db()
    db.execute('DELETE FROM review_comments WHERE slug=?', (SLUG,))
    db.execute('INSERT OR REPLACE INTO articles (title, slug, category, act, read_time, '
               'summary, content, published) VALUES (?,?,?,?,?,?,?,?)',
               ('Review Test', SLUG, 'ca-foundation', 'Indian Contract Act, 1872', '2 min',
                'Summary.', '<p>Body of the draft.</p>', published))
    db.commit()
    db.close()


def _comments():
    db = get_db()
    rows = db.execute('SELECT name, comment FROM review_comments WHERE slug=?', (SLUG,)).fetchall()
    db.close()
    return [tuple(r) for r in rows]


def _published():
    db = get_db()
    p = db.execute('SELECT published FROM articles WHERE slug=?', (SLUG,)).fetchone()[0]
    db.close()
    return p


def test_review_link_shows_the_draft_with_its_banner_and_no_publish_button():
    _insert()
    c = app.test_client()
    r = c.get(f'/review/{SLUG}?t={_review_serializer.dumps(SLUG)}')
    assert r.status_code == 200, r.status_code
    html = r.get_data(as_text=True)
    assert 'Body of the draft.' in html
    assert 'Draft for review, not final' in html, 'review banner missing'
    assert 'noindex' in html, 'review page must not be indexed'
    assert '>Publish<' not in html and '/publish' not in html, 'publish control on a review page'
    assert 'id="review-comments"' in html, 'comment box missing'


def test_draft_stays_hidden_without_the_right_link():
    _insert()
    c = app.test_client()
    assert c.get(f'/article/{SLUG}').status_code == 404
    assert c.get(f'/review/{SLUG}').status_code == 404
    assert c.get(f'/review/{SLUG}?t=nonsense').status_code == 404
    other = _review_serializer.dumps('some-other-slug')
    assert c.get(f'/review/{SLUG}?t={other}').status_code == 404, 'token reused across slugs'
    # A publish link's token is not a review token, and the reverse.
    assert c.get(f'/review/{SLUG}?t={_draft_serializer.dumps(SLUG)}').status_code == 404


def test_review_link_cannot_publish():
    _insert()
    c = app.test_client()
    r = c.post(f'/draft/{SLUG}/publish', data={'t': _review_serializer.dumps(SLUG)})
    assert r.status_code == 404, r.status_code
    assert _published() == 0, 'a review token published the draft'


def test_a_comment_is_saved_and_shown():
    _insert()
    c = app.test_client()
    t = _review_serializer.dumps(SLUG)
    r = c.post(f'/review/{SLUG}/comment', data={'t': t, 'ft': form_token(), 'name': 'Asha',
                                                 'comment': 'Section 6 needs an example.'})
    assert r.status_code == 302 and 'sent=1' in r.headers['Location'], r.headers.get('Location')
    assert _comments() == [('Asha', 'Section 6 needs an example.')], _comments()
    html = c.get(f'/review/{SLUG}?t={t}&sent=1').get_data(as_text=True)
    assert 'Section 6 needs an example.' in html and 'Your comment has been saved' in html


def test_bots_and_bad_links_leave_no_comment():
    _insert()
    c = app.test_client()
    t = _review_serializer.dumps(SLUG)
    c.post(f'/review/{SLUG}/comment', data={'t': t, 'ft': form_token(), 'website': 'x',
                                            'comment': 'honeypot filled'})
    c.post(f'/review/{SLUG}/comment', data={'t': t, 'ft': 'forged', 'comment': 'no form token'})
    assert c.post(f'/review/{SLUG}/comment', data={'t': 'nonsense', 'ft': form_token(),
                                                   'comment': 'bad link'}).status_code == 404
    assert _comments() == [], _comments()


def test_a_published_article_has_no_review_page():
    _insert(published=1)
    c = app.test_client()
    assert c.get(f'/review/{SLUG}?t={_review_serializer.dumps(SLUG)}').status_code == 404


def test_comment_markup_is_escaped():
    _insert()
    c = app.test_client()
    t = _review_serializer.dumps(SLUG)
    c.post(f'/review/{SLUG}/comment', data={'t': t, 'ft': form_token(),
                                            'comment': '<script>alert(1)</script>'})
    html = c.get(f'/review/{SLUG}?t={t}').get_data(as_text=True)
    assert '<script>alert(1)</script>' not in html and '&lt;script&gt;' in html


def test_stage_script_signs_review_links_like_the_app():
    import importlib.util
    spec = importlib.util.spec_from_file_location('stage_draft', os.path.join(
        os.path.dirname(os.path.abspath(__file__)), 'deploy', 'stage_draft.py'))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    os.environ['SECRET_KEY'] = app.secret_key if isinstance(app.secret_key, str) else app.secret_key.decode()
    assert mod.sign(SLUG, 'lm-review') == _review_serializer.dumps(SLUG)


if __name__ == '__main__':
    tests = [v for k, v in sorted(globals().items()) if k.startswith('test_')]
    for fn in tests:
        fn()
        print('  ok ', fn.__name__)
    print('\nReview link: all checks passed.')

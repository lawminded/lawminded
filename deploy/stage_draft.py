#!/usr/bin/env python3
"""Stage a weekly draft on the live server and send it to Telegram for approval.

Runs ON the server, not on the Mac, for one reason: the preview link is signed
with SECRET_KEY, which lives only in the server's .env. Reads one article as
JSON on stdin, inserts it as published=0 (already invisible to /article), and
messages a signed link. Nothing is public until someone taps Publish.

    ssh ubuntu@server 'cd ~/lawminded && ./venv/bin/python deploy/stage_draft.py' < article.json

The JSON needs: title, slug, category, act, read_time, summary, content.
Optional: sources — a list of URLs, shown in the message but not stored.

With --review it prints a review link instead (/review/<slug>: read and comment,
no publish button) and sends nothing to Telegram. Used for drafts shared with
outside reviewers, such as the CA Foundation notes.
"""
import json
import os
import sqlite3
import sys
import urllib.parse
import urllib.request

from dotenv import load_dotenv
from itsdangerous import URLSafeSerializer

# outcomes.py lives at the repo root. It has no Flask dependency, so importing
# it here keeps this script as light as it has always been.
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import outcomes  # noqa: E402
from undash import undash  # noqa: E402

load_dotenv(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '.env'))

DB_PATH = os.getenv('DATABASE_PATH', os.path.expanduser('~/lawminded-data/lawminded.db'))
SITE_URL = os.getenv('SITE_URL', 'https://lawminded.in')

REQUIRED = ('title', 'slug', 'category', 'act', 'read_time', 'summary', 'content')


def sign(slug, salt='lm-draft'):
    """The signed preview token. Must stay identical to _draft_serializer (or,
    with salt='lm-review', _review_serializer) in app.py: same key, same salt.
    test_draft.py and test_review.py assert they agree."""
    secret = os.getenv('SECRET_KEY')
    if not secret:
        sys.exit('SECRET_KEY is not set — cannot sign a preview link.')
    return URLSafeSerializer(secret, salt=salt).dumps(slug)


def stage(article):
    missing = [k for k in REQUIRED if not article.get(k)]
    if missing:
        sys.exit(f'Article is missing required fields: {", ".join(missing)}')

    # The owner wants no em dashes on the site; the writer still produces some.
    article = {**article, **{k: undash(article.get(k)) for k in ('title', 'summary', 'content')}}

    conn = sqlite3.connect(DB_PATH)
    live = conn.execute('SELECT published FROM articles WHERE slug=?',
                        (article['slug'],)).fetchone()
    if live and live[0] == 1:
        conn.close()
        sys.exit(f'{article["slug"]} is already published — refusing to overwrite it.')

    # Re-staging the same slug replaces the pending draft rather than erroring,
    # so a re-run after a failed send is safe.
    conn.execute('DELETE FROM articles WHERE slug=? AND published=0', (article['slug'],))
    conn.execute(
        'INSERT INTO articles (title, slug, category, act, read_time, summary, '
        'content, published) VALUES (?,?,?,?,?,?,?,0)',
        tuple(article[k] for k in REQUIRED))
    conn.commit()
    # After the article's own commit: recording can never stop a draft being staged.
    outcomes.record_staged(conn, article['slug'], article['title'],
                           article['content'], article.get('summary', ''))
    conn.close()
    return f'{SITE_URL}/draft/{article["slug"]}?t={sign(article["slug"])}'


def notify_text(text, html=False):
    """Send a plain message to the owner. Absence of credentials is not fatal —
    whatever called this has already done its real work, and the text is on
    stdout regardless."""
    token = os.getenv('TELEGRAM_BOT_TOKEN')
    chat_id = os.getenv('TELEGRAM_CHAT_ID')
    if not (token and chat_id):
        print('TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set — skipping the message.',
              file=sys.stderr)
        return False

    params = {'chat_id': chat_id, 'text': text, 'disable_web_page_preview': 'true'}
    if html:
        params['parse_mode'] = 'HTML'
    req = urllib.request.Request(
        f'https://api.telegram.org/bot{token}/sendMessage',
        data=urllib.parse.urlencode(params).encode())
    with urllib.request.urlopen(req, timeout=20) as r:
        if not json.load(r).get('ok'):
            sys.exit('Telegram rejected the message.')
    return True


def notify(article, url):
    """Send the draft to Telegram."""
    if not (os.getenv('TELEGRAM_BOT_TOKEN') and os.getenv('TELEGRAM_CHAT_ID')):
        print('TELEGRAM_BOT_TOKEN / TELEGRAM_CHAT_ID not set — skipping the message.',
              file=sys.stderr)
        return False

    def esc(s):
        return str(s).replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;')

    lines = [f'<b>{esc(article["title"])}</b>',
             '',
             esc(article['summary']),
             '',
             f'{esc(article["category"])} · {esc(article["act"])} · {esc(article["read_time"])}']
    sources = article.get('sources') or []
    if sources:
        lines += ['', '<b>Sources</b>'] + [esc(s) for s in sources]
    lines += ['', f'<a href="{esc(url)}">Read the draft and publish</a>']

    return notify_text('\n'.join(lines), html=True)


if __name__ == '__main__':
    art = json.load(sys.stdin)
    link = stage(art)
    if '--review' in sys.argv[1:]:
        print(f'{SITE_URL}/review/{art["slug"]}?t={sign(art["slug"], "lm-review")}')
        print('Staged as a draft for review. Nothing sent.')
    else:
        sent = notify(art, link)
        print(link)
        print('Staged as a draft.' + (' Sent to Telegram.' if sent else ''))

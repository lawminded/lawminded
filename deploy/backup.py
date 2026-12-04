#!/usr/bin/env python3
"""Nightly backup of everything on the web server that git does not hold.

    ./venv/bin/python deploy/backup.py            # make a bundle, print what is in it
    ./venv/bin/python deploy/backup.py --verify   # also restore the newest into a temp dir

Why it exists: on 4 Dec 2026 the writer box turned out to have been deleted, taking
everything that lived only on it. This server was in the same position — the
subscriber list, the email log, every publish/reject decision, the .env with the
site's secret key, and the hero images of two pending drafts existed nowhere else.

A bundle holds:
  lawminded.db   a consistent copy, taken with SQLite's online backup API so it is
                 safe while gunicorn is writing — copying the file directly can
                 catch a half-written page and produce a corrupt backup
  files/...      every file in the app directory that git does not track,
                 including the ignored .env

Bundles go to ~/lawminded-backups/ (mode 700), newest linked as latest.tar.gz, and
the last 14 are kept. The Mac pulls latest.tar.gz each day, which is what makes it
an off-site copy rather than a second copy on the same disk.
"""
import datetime
import os
import pathlib
import sqlite3
import subprocess
import sys
import tarfile
import tempfile

HOME = pathlib.Path.home()
APP = HOME / 'lawminded'
DB = pathlib.Path(os.getenv('DATABASE_PATH', HOME / 'lawminded-data' / 'lawminded.db'))
OUT = HOME / 'lawminded-backups'
KEEP = 14

# Counted on every run, so a bundle that is valid SQLite but missing its data
# (say, a backup taken from the wrong file) is visible in the output.
TABLES = ('articles', 'subscribers', 'email_log', 'draft_outcomes', 'formats')

SKIP_PREFIXES = ('venv/', 'automation/logs/', 'instance/')


def files_outside_git():
    """Everything git would not restore: untracked files, plus .env, which is
    ignored and so missing from --others --exclude-standard."""
    r = subprocess.run(['git', '-C', str(APP), 'ls-files', '--others', '--exclude-standard'],
                       capture_output=True, text=True, check=True)
    names = r.stdout.split('\n') + ['.env']
    return sorted(n for n in set(names)
                  if n and not n.startswith(SKIP_PREFIXES)
                  and '__pycache__' not in n and (APP / n).is_file())


def snapshot(dest):
    src = sqlite3.connect(f'file:{DB}?mode=ro', uri=True)
    dst = sqlite3.connect(dest)
    try:
        src.backup(dst)
        verdict = dst.execute('PRAGMA integrity_check').fetchone()[0]
        counts = {}
        for t in TABLES:
            try:
                counts[t] = dst.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]
            except sqlite3.OperationalError:
                counts[t] = None
    finally:
        dst.close()
        src.close()
    if verdict != 'ok':
        sys.exit(f'backup refused: integrity check on the snapshot said {verdict!r}')
    return counts


def make_bundle():
    OUT.mkdir(mode=0o700, exist_ok=True)
    stamp = datetime.datetime.now(datetime.timezone.utc).strftime('%Y%m%d-%H%MZ')
    bundle = OUT / f'lawminded-{stamp}.tar.gz'
    extras = files_outside_git()

    with tempfile.TemporaryDirectory() as tmp:
        snap = pathlib.Path(tmp) / 'lawminded.db'
        counts = snapshot(snap)
        with tarfile.open(bundle, 'w:gz') as tar:
            tar.add(snap, arcname='lawminded.db')
            for name in extras:
                tar.add(APP / name, arcname=f'files/{name}')
    os.chmod(bundle, 0o600)

    latest = OUT / 'latest.tar.gz'
    if latest.is_symlink() or latest.exists():
        latest.unlink()
    latest.symlink_to(bundle.name)

    for old in sorted(OUT.glob('lawminded-*.tar.gz'))[:-KEEP]:
        old.unlink()
    return bundle, counts, extras


def verify(bundle):
    """A backup nobody has restored is a hope, not a backup. Unpack the bundle
    somewhere disposable and prove the database opens and holds data."""
    with tempfile.TemporaryDirectory() as tmp:
        with tarfile.open(bundle) as tar:
            tar.extractall(tmp, filter='data')
        c = sqlite3.connect(pathlib.Path(tmp) / 'lawminded.db')
        n = c.execute('SELECT COUNT(*) FROM articles WHERE published=1').fetchone()[0]
        c.close()
        env = pathlib.Path(tmp) / 'files' / '.env'
        if not n:
            sys.exit('verify failed: restored database has no published articles')
        if not env.is_file() or 'SECRET_KEY=' not in env.read_text():
            sys.exit('verify failed: restored bundle is missing the .env')
        return n


if __name__ == '__main__':
    bundle, counts, extras = make_bundle()
    size = bundle.stat().st_size // 1024
    print(f'{bundle.name}  {size} KB  {counts}')
    print(f'  {len(extras)} files outside git: {", ".join(extras)}')
    if '--verify' in sys.argv:
        print(f'  restore check: ok — {verify(bundle)} published articles readable')

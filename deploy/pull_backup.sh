#!/usr/bin/env bash
# ============================================================================
# Copy the web server's newest backup bundle to this Mac.
#
#     ./deploy/pull_backup.sh
#
# The server makes a bundle every night (deploy/backup.py). On its own that is a
# second copy on the same machine — useless if the machine goes, which is exactly
# what happened to the writer box. This pull is what makes it off-site.
#
# Runs daily from launchd (deploy/in.lawminded.backup-pull.plist). launchd catches
# up a missed run when the Mac next wakes, so a closed laptop delays a copy rather
# than skipping it. Keeps the newest 30 bundles in ~/LawMinded-backups.
# ============================================================================
set -euo pipefail

SERVER=ubuntu@161.118.176.94
# ~/.ssh, not ~/Downloads: macOS privacy protection blocks launchd jobs from
# reading Downloads, so a key left there works from a terminal and fails every
# scheduled night with "Load key: Operation not permitted".
KEY="$HOME/.ssh/lawminded-web.key"
DEST="$HOME/LawMinded-backups"
KEEP=30

mkdir -p "$DEST"
chmod 700 "$DEST"

name=$(ssh -i "$KEY" -o BatchMode=yes -o ConnectTimeout=20 "$SERVER" \
         'readlink ~/lawminded-backups/latest.tar.gz')
if [ -z "$name" ]; then
  echo "server has no latest.tar.gz — has deploy/backup.py run?" >&2
  exit 1
fi

if [ ! -f "$DEST/$name" ]; then
  scp -q -i "$KEY" -o BatchMode=yes "$SERVER:~/lawminded-backups/$name" "$DEST/$name.part"
  # Prove the copy is a readable archive before it replaces anything.
  tar -tzf "$DEST/$name.part" lawminded.db >/dev/null
  mv "$DEST/$name.part" "$DEST/$name"
  chmod 600 "$DEST/$name"
  echo "$(date '+%F %T') pulled $name"
else
  echo "$(date '+%F %T') already have $name"
fi

# Oldest first; delete beyond KEEP. A while loop rather than xargs -r, which the
# BSD xargs on macOS does not support.
ls -1t "$DEST"/lawminded-*.tar.gz 2>/dev/null | tail -n +$((KEEP + 1)) | while read -r old; do
  rm -f -- "$old"
done

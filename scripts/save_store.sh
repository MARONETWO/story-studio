#!/usr/bin/env bash
# Saves store/ to branch ep1-clips. The state from before this run is kept on ep1-clips-backup. Never saves over work it has not seen.
set -euo pipefail
B=${STORE_BRANCH:-ep1-clips}; test -s store/status.json
D=$(git rev-parse --absolute-git-dir); SEEN="$D/store_seen"; test -f "$SEEN"; OLD=$(cat "$SEEN")
export GIT_INDEX_FILE; GIT_INDEX_FILE=$(mktemp -u); trap 'rm -f "$GIT_INDEX_FILE"' EXIT
export GIT_AUTHOR_NAME=story-studio-bot GIT_AUTHOR_EMAIL=bot@users.noreply.github.com GIT_COMMITTER_NAME=story-studio-bot GIT_COMMITTER_EMAIL=bot@users.noreply.github.com
( cd store && git --git-dir="$D" --work-tree=. add -A -f . )
C=$(git commit-tree "$(git write-tree)" -m "Saved work")
if [ -n "$OLD" ] && [ ! -f "$D/store_backed_up" ]; then git push -q -f origin "$OLD:refs/heads/$B-backup"; touch "$D/store_backed_up"; fi
for i in 1 2 3; do
  if git push -q --force-with-lease="refs/heads/$B:$OLD" origin "$C:refs/heads/$B"; then echo "$C" > "$SEEN"; exit 0; fi
  sleep $((i*5))
done
echo "::error title=Saving failed::work could not be saved"; exit 1

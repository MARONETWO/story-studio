#!/usr/bin/env bash
# Brings saved work into store/. If the saved work exists but cannot be read, the run stops (never start empty and overwrite good work).
set -euo pipefail
B=${STORE_BRANCH:-ep1-clips}; D=$(git rev-parse --absolute-git-dir); rm -rf store "$D/store_backed_up"; mkdir -p store
R=$(git ls-remote origin "refs/heads/$B" | cut -f1); 
if [ -n "$R" ]; then git fetch -q --depth 1 origin "$R"; git archive "$R" | tar -x -C store; rm -rf store/store store/scripts; fi
echo "$R" > "$D/store_seen"; echo "saved files: $(ls store | wc -l)"

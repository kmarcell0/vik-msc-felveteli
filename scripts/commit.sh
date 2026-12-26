#!/usr/bin/env bash
# usage: scripts/commit.sh "message" path...   Commits only the given paths and pushes. Safe to run in parallel.
# The server exports GIT_AUTHOR_*/GIT_COMMITTER_*, which would override the git config, so set them here.
set -euo pipefail
cd "$(dirname "$0")/.."
[ "${LOCKED:-}" = git ] || LOCKED=git exec python3 scripts/lock.py git bash scripts/commit.sh "$@"
msg=$1; shift; [ $# -gt 0 ] || { echo "give the paths to commit"; exit 1; }
for p in "$@"; do case "$p" in sources*|./sources*) echo "never commit sources/"; exit 1;; esac; done
export GIT_AUTHOR_NAME="$(git config --local user.name)" GIT_AUTHOR_EMAIL="$(git config --local user.email)"
export GIT_COMMITTER_NAME="$GIT_AUTHOR_NAME" GIT_COMMITTER_EMAIL="$GIT_AUTHOR_EMAIL"
git add -- "$@"
git diff --cached --quiet -- "$@" && { echo "nothing to commit"; exit 0; }
git commit -q -m "$msg

Co-Authored-By: Claude Code <noreply@anthropic.com>" -- "$@"
git push -q origin main || echo "WARNING: push failed, commit is local"
git log --oneline -1

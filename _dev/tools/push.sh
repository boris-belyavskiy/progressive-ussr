#!/bin/bash
# Send the code history to GitHub: the main branch and the version tags (v*), nothing else.
#
#   bash _dev/tools/push.sh
#
# The repository belongs to the GitHub account named in ACCOUNT. Several accounts may be signed in to the
# GitHub CLI on this machine and another one may be the active one, so the access of ACCOUNT is asked from
# the CLI for this one command only: the active account is not switched, nothing is stored or printed.
ACCOUNT="boris-belyavskiy"
HERE="$(cd "$(dirname "$0")" && pwd)"
MOD="$(cd "$HERE/../.." && pwd)"

BRANCH="$(git -C "$MOD" rev-parse --abbrev-ref HEAD 2>/dev/null)"
if [ "$BRANCH" != "main" ]; then
  echo "ERROR: the current branch is '$BRANCH' - only main is published."; exit 1
fi
if [ -n "$(git -C "$MOD" status --porcelain)" ]; then
  echo "ERROR: there are changes without a commit - commit them first (git status)."; exit 1
fi
# the repository is public: local paths, test logs and vanilla copies must never be tracked
BAD="$(git -C "$MOD" ls-files | grep -E '(^|/)local\.json$|^_dev/tests/logs/|^_dev/vanilla/|\.hoi4$')"
if [ -n "$BAD" ]; then
  echo "ERROR: files that must stay local are tracked:"; echo "$BAD"; exit 1
fi
GH_TOKEN="$(gh auth token --user "$ACCOUNT" 2>/dev/null)"
if [ -z "$GH_TOKEN" ]; then
  echo "ERROR: the GitHub CLI is not signed in as $ACCOUNT. The owner signs in himself: gh auth login"; exit 1
fi
export GH_TOKEN
git -C "$MOD" -c credential.helper= \
  -c credential.helper='!f() { echo username=x-access-token; echo "password=$GH_TOKEN"; }; f' \
  push origin main 'refs/tags/v*:refs/tags/v*'

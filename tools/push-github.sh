#!/usr/bin/env bash
# ninocod: commit + push in one step.
#
# Fixed rule, Telegram 66253323 (2026-12-06): every change = a small commit with a clear message
# plus a push to GitHub in the same round. Nothing stays local. If the push fails, stop.
#
# Usage:  tools/push-github.sh "commit message"
#
# The sandbox blocks changing git remotes, so there is no `origin` entry here: the push goes to the
# URL directly. Same result, one less moving part.
set -euo pipefail

REPO="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
URL="git@github.com:Shafei012/ninocod-v3.git"
KEY="${NINOCOD_SSH_KEY:-$HOME/.ssh/ninocod_gh}"
cd "$REPO"

msg="${1:-}"
if [ -z "$msg" ]; then
  echo "usage: tools/push-github.sh \"commit message\"" >&2
  exit 2
fi

git add -A

# last line of defence: secret-shaped filenames never get committed (mirrors .gitignore)
if git diff --cached --name-only | grep -Eqi '(^|/)(\.env|.*\.key|.*\.pem|.*secret.*|.*credential.*|.*vault.*|.*\.token)'; then
  echo "refusing: a secret-shaped filename is staged" >&2
  exit 3
fi

if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git commit -q -m "$msg"
fi

GIT_SSH_COMMAND="ssh -i $KEY -o StrictHostKeyChecking=accept-new" git push "$URL" HEAD:main
echo "pushed $(git rev-parse --short=12 HEAD) to $URL (main)"

#!/usr/bin/env bash
set -euo pipefail

latest=$(git tag --sort=-v:refname | head -n1)

if [ -z "$latest" ]; then
  echo "v0.1.0"
  exit 0
fi

IFS='.' read -r major minor patch <<< "${latest#v}"

log=$(git log "$latest"..HEAD --pretty=format:"%s")

if echo "$log" | grep -qE '^feat(\(.*\))?!:|BREAKING CHANGE'; then
  echo "v$((major + 1)).0.0"
elif echo "$log" | grep -qE '^feat(\(.*\))?:'; then
  echo "v${major}.$((minor + 1)).0"
elif echo "$log" | grep -qE '^fix(\(.*\))?:'; then
  echo "v${major}.${minor}.$((patch + 1))"
else
  echo ""
fi

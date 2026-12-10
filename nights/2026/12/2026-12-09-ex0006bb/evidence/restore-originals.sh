#!/usr/bin/env bash
# Lossless reconstruction of the two large original evidence files. No rerun.
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
for f in trials.json stress_fixtures.json; do
  cat transfer/"$f".gz.part* | gzip -dc > "$tmp/$f"
  expected=$(awk -v f="$f" '$2==f {print $1}' MANIFEST.sha256)
  test -n "$expected"
  printf '%s  %s\n' "$expected" "$tmp/$f" | sha256sum -c -
done
for f in trials.json stress_fixtures.json; do
  mv "$tmp/$f" "$f"
done
sha256sum -c MANIFEST.sha256

#!/bin/sh
set -eu
root=$(cd "$(dirname "$0")/.." && pwd)
only=${1:-}
for dir in "$root"/examples/*/; do
  name=$(basename "$dir")
  if [ -n "$only" ] && [ "$only" != "$name" ]; then continue; fi
  work=$(mktemp -d)
  find "$dir" -maxdepth 1 -type f ! -name expected.md -exec cp {} "$work" \;
  printf '\n=== %s\n--- expected\n' "$name"
  cat "$dir/expected.md"
  printf -- '--- got\n'
  (cd "$work" && claude --setting-sources "" --plugin-dir "$root" -p \
    "Review the tests in this folder against the code they cover. List every problem, one line each." \
    < /dev/null)
  rm -rf "$work"
done

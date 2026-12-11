#!/usr/bin/env bash
# The site's own build: its warnings must be those in
# tools/site-warnings-base.txt, which is empty since chapter 7's fourteen
# missing images came from upstream's published site. Exits 1 on any other.
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp -d)
nix-shell -p python3Packages.mkdocs-material python3Packages.pymdown-extensions \
    --run "mkdocs build -d '$out/site'" > "$out/log" 2>&1 || { cat "$out/log"; exit 1; }
grep '^WARNING' "$out/log" | sed 's/  */ /g' | sort > "$out/warnings" || true
if diff -u tools/site-warnings-base.txt "$out/warnings"; then
    echo "check_site: built, $(wc -l < "$out/warnings") warnings beyond tools/site-warnings-base.txt"
else
    echo "check_site: the build has warnings upstream's does not (above, with +)"
    exit 1
fi

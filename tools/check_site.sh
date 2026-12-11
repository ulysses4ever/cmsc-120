#!/usr/bin/env bash
# The site's own build. Upstream's has 14 warnings in strict mode, images its
# pages link and the repository lacks, so strict cannot pass; instead the
# build's warnings must be the same as tools/site-warnings-base.txt, upstream's
# own, so the conversion adds none. Exits 1 on any new one.
set -euo pipefail
cd "$(dirname "$0")/.."
out=$(mktemp -d)
nix-shell -p python3Packages.mkdocs-material python3Packages.pymdown-extensions \
    --run "mkdocs build -d '$out/site'" > "$out/log" 2>&1 || { cat "$out/log"; exit 1; }
grep '^WARNING' "$out/log" | sed 's/  */ /g' | sort > "$out/warnings" || true
if diff -u tools/site-warnings-base.txt "$out/warnings"; then
    echo "check_site: built, $(wc -l < "$out/warnings") warnings, all upstream's"
else
    echo "check_site: the build has warnings upstream's does not (above, with +)"
    exit 1
fi

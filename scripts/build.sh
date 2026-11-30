#!/usr/bin/env bash
# Assemble the manuscript in book.txt order into build/book.md and build/book.docx.
# Usage: scripts/build.sh [docx|md|pdf]...   (default: md docx)
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p build
files=$(grep -v '^\s*#' book.txt | grep -v '^\s*$')
for f in $files; do [ -f "$f" ] || { echo "missing: $f (listed in book.txt)" >&2; exit 1; }; done
for f in $files; do cat "$f"; echo; done > build/book.md
formats=${*:-md docx}
for fmt in $formats; do
  case $fmt in
    md) ;;
    docx) pandoc build/book.md -f gfm -o build/book.docx ;;
    pdf) pandoc build/book.md -f gfm -o build/book.pdf ;;
    *) echo "unknown format $fmt" >&2; exit 1 ;;
  esac
  echo "built build/book.$fmt"
done

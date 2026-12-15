#!/usr/bin/env bash
# Compile the manuscript (in book.txt order) into Lulu-ready A5 print PDFs.
# Output goes to build/ (gitignored).
set -euo pipefail
cd "$(dirname "$0")/.."
python3 scripts/lulu_a5.py "$@"

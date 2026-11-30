#!/usr/bin/env bash
# House-style checks. Exits non-zero if any fail.
cd "$(dirname "$0")/.."
export LC_ALL=C.UTF-8
fail=0
if LC_ALL=C.UTF-8 grep -rnP '\x{2014}|\x{2013}' manuscript; then echo "^ em or en dashes found. Use commas or full stops." >&2; fail=1; fi
if grep -rniE '\b(organiz|recogniz|realiz|summariz|prioritiz|behavior|color\b|center\b|program\b)' manuscript --exclude=references.md | grep -v 'Center for Creative Leadership'; then echo "^ US spelling found. The book uses British spelling." >&2; fail=1; fi
for f in $(grep -v '^\s*#' book.txt | grep -v '^\s*$'); do [ -f "$f" ] || { echo "missing from disk: $f" >&2; fail=1; }; done
for f in $(find manuscript -name '*.md' | sort); do grep -qx "$f" book.txt || { echo "not in book.txt: $f" >&2; fail=1; }; done
[ $fail = 0 ] && echo "all checks passed"
exit $fail

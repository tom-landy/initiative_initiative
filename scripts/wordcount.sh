#!/usr/bin/env bash
# Word count per file in reading order, plus total.
cd "$(dirname "$0")/.."
grep -v '^\s*#' book.txt | grep -v '^\s*$' | xargs wc -w

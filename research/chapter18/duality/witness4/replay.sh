#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
sed -n '/^-- BEGIN INPUTS$/,/^-- END INPUTS$/p' Witness.lean |
  sed '1d;$d' | diff -u - <(python3 -B inputs.py)
report=$(lean +v4.30.0 Witness.lean)
printf '%s\n' "$report"
test "$(grep -c 'does not depend on any axioms' <<< "$report")" -eq 6

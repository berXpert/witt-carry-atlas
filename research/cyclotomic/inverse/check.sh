#!/bin/sh
set -eu
gp=${1:-gp}
py=${FLINT_PYTHON:-python3}
c=research/cyclotomic
tmp=$(mktemp -d)
trap 'rm -f "$tmp"/norm[123].json "$tmp/lower" "$tmp/direct" "$tmp/inverse"; rmdir "$tmp"' EXIT
(
    FLINT_PYTHON="$py" sh "$c/hilbert/check.sh" "$gp" >"$tmp/direct"
) & h=$!
(
    python3 -B "$c/strictnorm/rational.py"
    for n in 1 2 3; do
        "$py" -B "$c/strictnorm/lower.py" "$gp" "$n"
    done
) >"$tmp/lower" & l=$!
(
    for n in 1 2 3; do
        "$py" -B "$c/inverse/inverse.py" "$gp" "$((n+1))" >"$tmp/norm$n.json"
        "$py" -B "$c/inverse/tower.py" "$gp" "$n" "$tmp"
    done
) >"$tmp/inverse" & i=$!
failed=0
for job in "$h" "$l" "$i"; do
    wait "$job" || failed=1
done
[ "$failed" = 0 ]
diff -u "$c/strictnorm/replay.txt" "$tmp/lower"
diff -u "$c/inverse/replay.txt" "$tmp/inverse"
cat "$tmp/inverse"
python3 -B "$c/inverse/compare.py" "$tmp"
(cd lean && lean -DwarningAsError=true ../research/cyclotomic/descent/Descent.lean)

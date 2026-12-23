#!/bin/sh
# Run from the repository root with the pinned Lean toolchain installed.
set -eu
c=research/cyclotomic
out=$(mktemp -d)
trap 'rm -f "$out/astra" "$out/vela" "$out/trits" "$out/replay" && rmdir "$out"' EXIT
python3 -B "$c/astra/check.py" > "$out/astra"
diff -u "$c/astra/checks.txt" "$out/astra"
python3 -B "$c/vela/symbols.py" > "$out/vela"
diff -u "$c/vela/results.txt" "$out/vela"
python3 -B "$c/verify.py" > "$out/trits"
diff -u "$c/trits.txt" "$out/trits"
cat "$out/trits"
(cd lean && lean --version && lean -DwarningAsError=true ../research/cyclotomic/lean/Carry.lean)
python3 -B "$c/fricke.py" --compare "$c/vela/theta.json" > "$out/replay"
diff -u "$c/replay.txt" "$out/replay"
cat "$out/replay"

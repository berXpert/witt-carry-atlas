#!/usr/bin/env bash
set -eu
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 check.py
python3 lean/bridge.py data lean/ProductMemory.lean
if [ "${1:-}" = quick ]; then exit 0; fi
build() {
  g++ -O3 -fopenmp "replay/$1.cpp" -lgmpxx -lgmp -o "$tmp/$1"
}
build census
"$tmp/census" 5 4 > "$tmp/d5"
python3 check.py --minimal --profiles "$tmp/d5"
python3 check_gold.py
python3 replay/verify.py
python3 replay/reach.py
(cd "$tmp" && python3 "$OLDPWD/replay/protect.py")
if [ "${1:-}" = full ]; then
  for name in square fast pad; do build "$name"; done
  "$tmp/census" 10 4 > "$tmp/d10"
  "$tmp/square" 12 4 > "$tmp/sq12"
  "$tmp/fast" 12 > "$tmp/r12"
  "$tmp/pad" 11 > "$tmp/p11"
  (cd "$tmp" && sha256sum -c "$OLDPWD/data/profiles.sha256")
  python3 check.py --profiles "$tmp/d10" --square "$tmp/sq12"
  python3 replay/paths.py "$tmp/r12"
  python3 replay/verifygold.py "$tmp/r12" "$tmp/p11"
fi

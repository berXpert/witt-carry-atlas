#!/bin/sh
set -eu
cd "$(dirname "$0")"
root=$(git rev-parse --show-toplevel)
tmp=$(mktemp -d)
trap 'rm -f "$tmp/result"; rmdir "$tmp"' EXIT
check() {
    expected=$1
    shift
    "$@" > "$tmp/result"
    cmp "$expected" "$tmp/result"
    echo "Matched $expected"
}
check curve/spectra.json node curve/frobenius-layers.mjs
check curve/minimum.txt python3 -IB curve/verify_minimum.py
check independent/factor-control.txt python3 -IB independent/factor_control.py
cmp geometry/ledger.txt "$root/research/chapter16/fifteen/ledger.txt"
cmp geometry/endpoints.txt "$root/research/chapter16/expanded29/endpoints.txt"
check geometry/expected.json python3 -IB geometry/replay.py
check lean/expected.txt python3 -IB lean/replay.py
python3 -IB geometry/verify_d13_certificate.py

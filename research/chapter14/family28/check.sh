#!/bin/sh
set -eu
d=research/chapter14/family28
gp=${1:-gp}
t=$(mktemp -d)
trap 'rm -f "$t/raw" "$t/out"; rmdir "$t"' EXIT
"$gp" -fq -s 512M "$d/panel.gp" > "$t/raw" 2>&1
cat research/signed/retention/replay.txt "$d/panel.txt" | diff -u - "$t/raw"
sed -e 's/hh==64000 \&\& n%36!=1/n%360!=1/' -e 's/panel23(4000); panel23(64000);/panel23(128000);/' "$d/panel.gp" |
    "$gp" -fq -s 512M > "$t/raw" 2>&1
cat research/signed/retention/replay.txt "$d/extra.txt" | diff -u - "$t/raw"
for mode in original extra; do
    set --
    prefix=''
    if [ "$mode" = extra ]; then
        set -- --extra
        prefix='extra-'
    fi
    python3 -B "$d/check.py" "$@" > "$t/out"
    diff -u "$d/${prefix}report.txt" "$t/out"
    python3 -B "$d/check.py" "$@" --detail > "$t/out"
    diff -u "$d/${prefix}detail.csv" "$t/out"
done
echo 'Verified archive, both frozen samples, quartet readings and tail ranks.'

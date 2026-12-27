#!/bin/sh
# Quick tests use a small Python ghost oracle. Full mode rebuilds all large tables.
set -eu
cd "$(dirname "$0")"
here=$PWD
temp=$(mktemp -d)
trap 'rm -rf "$temp"' EXIT
export PYTHONDONTWRITEBYTECODE=1
export LC_ALL=C
unset PYTHONOPTIMIZE
cp ./*.py ./*.cpp ./*.hpp ./*.sha256 ./*.md ./seeds.txt "$temp/"
cp -R ancestry "$temp/"
cd "$temp"
chmod +x short_ghost.py
for j in 8 9; do
  sed '1,2d;$d' "$here/../contact$((j+4))/expected.txt" > unsorted
  sort unsorted > "ancestry/census$j.txt"
done
awk '{print $1,$2,$3,$4,(3-$4*($2*(3-substr($1,1,1))%3)%3)%3}' \
  "$here/../contact14/expected.txt" > old10.txt
cp old10.txt ancestry/census10.txt
export PYTHONPATH="$temp"
python3 theorem.py > algebra.txt
diff -u "$here/algebra.txt" algebra.txt
(
  cd ancestry
  python3 frozen_predict.py ../short_ghost.py 10 > forecast-run
  diff -u predicted.txt forecast-run
  python3 audit.py ../short_ghost.py > run
  diff -u audit.txt run
)
echo 'Two-seed and ancestry checks passed'
case "${1:-quick}" in
  quick) exit 0 ;;
  full) ;;
  *) echo 'Use quick or full' >&2; exit 2 ;;
esac
c++ -O3 -std=c++17 "$here/../../../exploration/fast_suffix.cpp" -lgmp -o ghost
export GHOST="$temp/ghost"
for bin in sparse aligned allcuts; do
  c++ -O3 -std=c++17 "$bin.cpp" -o "$bin"
done
for k in 1 2 3 4 5 6; do
  ./aligned "$k" < seeds.txt > "align$k"
  ./allcuts "$k" < seeds.txt > "cut$k"
done
awk '{print $4}' align[1-6] cut[1-6] > list
sort -u list > union
python3 resolve.py union 8
test ! -s union.left
python3 assemble.py union.txt
for j in 10 11 12 13 14; do
  ./sparse "$j" > "quiet$j"
  python3 resolve.py "quiet$j" 8
  test ! -s "quiet$j.left"
done
python3 audit.py > results.txt
diff -u "$here/results.txt" results.txt
python3 leaders.py "$GHOST"
(
  cd ancestry
  python3 repeat.py "$GHOST" > repeat-run
  diff -u repeats.txt repeat-run
)
if [ -n "${SAVE_ROWS:-}" ]; then
  mkdir -p "$SAVE_ROWS"
  cp quiet*.txt alignments.txt cuts.txt "$SAVE_ROWS/"
fi
echo 'Full replay passed'

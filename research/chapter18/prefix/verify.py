"""Match the projected records with short, directly measured representatives."""
from pathlib import Path
import sys
from ties import load, first, power

HERE = Path(__file__).resolve().parent
if not __debug__:
    raise RuntimeError("Enable assertions")
records = {}
for line in (HERE/"full.txt").read_text().splitlines():
    if line[0].isdigit():
        s, j, c, v = line.split()
        records[int(s), int(j), int(c)] = v
# From the incomplete scale-12 pilot, used only as positive examples.
records.update({(12,12,1):"1010122011", (12,12,-1):"1111002011",
                (12,16,-1):"1010211022"})
projected = {tuple(map(int, line.split())) for line in
             (HERE/"projected.txt").read_text().splitlines() if line[0].isdigit()}
assert set(records) == projected
jobs = {}
expected = {}
for (s, j, c), v in records.items():
    for suffix, sign in (("0011",-1), ("0022",1)):
        w = v+suffix
        jobs[w] = 72*s+j
        expected[w] = (63*s, 72*s, sign, j, sign*c)
for w, (a, b) in load(sys.argv[1], jobs):
    d, e, sign, j, c = expected[w]
    assert first(a)[0] == d and first(b) == (e, sign)
    u, v = power(a[d:d+j+1],8,3), power(b[e:],7,3)
    assert first([r-sign*q for r,q in zip(v,u)]) == (j,c)
    assert first([r+sign*q for r,q in zip(v,u)]) == (0,-sign)
print(len(records), "projected outcomes verified on", len(jobs), "words, both signs")

"""Restrict cover A at state 19 using ten-digit contact readings."""
from pref import *
from early import evaluate
from pathlib import Path
here=Path(__file__).resolve().parent
table=[list(map(int,l.split()[:5])) for l in (here.parent/'language/cover.dfa.txt').read_text().splitlines()[1:]]
for n in (13,17,19,21,23):
    selected=alerts(False,n)
    for v in roots(n):
        state=0
        for digit in v[3:]:state=table[state][int(digit)+2]
        assert state==19
        assert all(v+s in selected for s in ('11122','11222','12201','21102','22111','22211'))
        j,J=evaluate(v)[2],evaluate(neg(v))[2]
        if j is None or J is None:
            print(n,v,'abstain')
        else:
            gap=J-j
            print(n,v,'separate' if gap else 'reverse',gap,3*gap)

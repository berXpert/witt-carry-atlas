"""Count the length-16 tie classes using the transitions at levels 12 and 13."""
from collections import Counter
from pathlib import Path
import sys

sys.path[:0] = ['research/chapter16/census13', 'research/chapter16/converse29']
from check import load
from generate import classify


def count(atlas, n, equal):
    """Count s=z0b and s=zab. The loop covers v one place before z."""
    counts, audit = Counter(), Counter()
    for i, (x, h, p, q) in enumerate(atlas[n-3]):
        # z=v0 always allows both z0b. A z with e(v)=d(z) also allows zab.
        counts['Z0b'] += 2
        if i%3:
            if x > h:
                assert 3*x < 4*h
                counts['Zab'] += 4
                audit['descent'] += 1
            if x == h:
                audit['equal'] += 1
            if n == 16:
                kind, cap = classify(x,h,p,q)
                if kind == 'ordinary':
                    audit['ordinary'] += 1
                elif 2*h <= 3*x:
                    if x >= h:
                        assert i//3%3 and not i//9%3
                        audit['large at opening'] += 1
                    else:
                        assert x<h and 7*h!=9*x and 5*h!=6*x
                        audit['early'] += 1
            # z=vi, v in R. Compare e(z) with 2d(z), then with 4d(z)/3.
            for a, d in enumerate((p,q), 1):
                if 2*h <= 3*x:
                    assert d == h
                    tied = 2*h == 3*x
                    counts['Rab'] += 2 if tied else 4
                    counts['generated' if tied else 'R0b'] += 2
                    if not tied:
                        audit['both seven'] += 2
                else:
                    if 4*d < 9*x:
                        counts['R0b'] += 2
                    elif 4*d == 9*x:
                        assert h == 2*x
                        counts['boundary R'] += 1
                    if d == 3*x:
                        assert h == 2*x and not i//3%3 and i%3 == a and i//9%3
                        r, u, f, g = atlas[n-5][i//9]
                        assert x == 2*r and u >= 2*r
                        if u == 2*r:
                            assert a == (1 if f>g else 2)
                            audit['equal next companion'] += 1
                        else:
                            audit['equal next no rise'] += 1
        else:
            # v=w0. z=vi has depth 2x and second order at least min(4x,3e(w)).
            d, e = atlas[n-4][i//3][:2]
            if 3*e > 4*x:
                counts['generated'] += 4
            elif 3*e == 4*x:
                assert i//3%3 and d==x
                counts['generated'] += 2
                audit['both seven'] += 2
                counts['R0b'] += 2
            elif 9*e > 8*x:
                counts['R0b'] += 4
            elif 9*e == 8*x:
                assert i//3%3 and d==e
                counts['boundary Z'] += 2
    counts['Zab'] += 4*equal
    counts['short'] = sum(6 if 3*h == 4*x else 4
                          for x,h,_,_ in atlas[n-4] if 3*h >= 4*x)
    return counts, audit


def main():
    if not __debug__ or len(sys.argv)!=3:
        raise SystemExit('Use python3 -B count16.py ATLAS SCAN with assertions')
    atlas = load(Path(sys.argv[1]),13)
    ties = [sum(1 for i,(x,h,_,_) in enumerate(rows) if i%3 and h==2*x)
            for rows in atlas]
    for n in range(7,17):
        if n == 16:
            line = Path(sys.argv[2]).read_text().splitlines()[1].split()
            assert line[:2]==['equal','nonrising']
            equal = int(line[2])
        else:
            equal = sum(1 for i,(x,h,_,_) in enumerate(atlas[n-3])
                        if i%3 and x==h and atlas[n-2][3*i][0]==x)
        counts, audit = count(atlas,n,equal)
        if n>=14:
            ties.append(sum(counts.values()))
        assert sum(counts.values())==ties[n] and counts['generated']==2*ties[n-2]
        if n<=13:
            assert audit['both seven']==sum(2 for i,(d,e,_,_) in enumerate(atlas[n-2]) if i%3 and e>2*d)
        if n>=14:
            print('length',n,'ties',ties[n],'high per side',ties[n-2],'unequal flips',2*ties[n-4])
        if n==16:
            print('roots below seven',ties[n]-counts['generated']-audit['both seven'])
            print('source',*sorted(counts.items()))
            print('checks',*sorted(audit.items()))
    assert ties[14:16]==[1429838,4395450]
    print('through sixteen ties',sum(ties),'high',2*sum(ties[:15]))


if __name__=='__main__':
    main()

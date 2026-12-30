"""Check direct scanner outputs at short lengths and nine full-length triples."""
from pathlib import Path
import subprocess
import sys


def replay(exe, n, intervals):
    args=[str(exe),str(n),'3']+[str(x) for x in intervals]
    return subprocess.check_output(args).splitlines()


if __name__=='__main__':
    if not __debug__ or len(sys.argv)!=5:
        raise SystemExit('Enable assertions and specify FAST EXACT TABLES RECT.')
    fast, exact, tables, rect=[Path(x).resolve() for x in sys.argv[1:]]
    for n in (8,10):
        rows=replay(fast,n,[0,3**(n-1)])
        tab=(tables/f'table{n}').read_bytes().splitlines()
        assert len(tab)==3*len(rows)==3**(n-1)
        for i,r in enumerate(rows):
            assert r==tab[3*i][:-1]+bytes(t[-1] for t in tab[3*i:3*i+3])
        if n==8:
            assert rows==replay(exact,n,[0,3**(n-1)])
        print(n, 'triples', len(rows))

    # Decode exactly those triples from the rectangular certificate.
    jobs=[(0,0),(153,81),(180,141)]
    intervals=[729*x+3*y+offset for x,y in jobs for offset in (0,9)]
    rows=replay(exact,13,intervals)
    table=rect.read_text().splitlines()
    assert len(rows)==9 and len(table)==729
    for i,r in enumerate(rows):
        x,y=jobs[i//3]
        y+=i%3
        row=table[x]
        readings=row[1:7]
        base=7
        for probe in range(7,13):
            stride=3**(12-probe)
            value=int(row[base+y//stride])
            digit=y//(stride//3)%3 if probe<12 else 0
            readings+=str((value+(-1)**(14-probe)*digit)%3)
            base+=(162+stride-1)//stride
        assert base==250
        readings+=row[base+3*y:base+3*y+3]
        assert r.decode()==readings
    print(13,'GMP triples',len(rows))

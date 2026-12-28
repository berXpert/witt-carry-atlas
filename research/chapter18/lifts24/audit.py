"""Independent width-30 comparison using cycle 13 parent cylinders."""
from pathlib import Path
from runpy import run_path

old=run_path(str(Path(__file__).resolve().parents[1]/'fibers13/check.py'))


def compatible(a,b):
    n=min(len(a),len(b))
    assert n>=82
    return a[81]!=b[81] and a[82:n]==b[82:n]


def check():
    data=old['classify'](old['predict']())
    out=set()
    for (sig,e),parts in data.items():
        P=old['clean'](set().union(*(p for a,n,p in parts)))
        if len({z[81] for z in P})>1:
            out.add((sig,e,'V'))
            if any(compatible(x,y) for x in P for y in P):
                out.add((sig,e,'P'))
    actual=set()
    rows=Path(__file__).with_name('expected.txt').read_text().split('reduce_pair ')[1]
    for line in rows.splitlines()[82:]:
        tags,sig,w,measure=line.split()
        if int(w)<30:continue
        e=bytearray(162)
        if measure!='-':
            for term in measure.split(','):
                i,c=map(int,term.split('='))
                e[i-1134]=c
        for tag in set(tags)&set('VP'):
            actual.add((sig,bytes(e[:111]),tag))
    assert out==actual
    print('matched',len(data),'orbits',len(out),'flags')


if __name__=='__main__':
    check()

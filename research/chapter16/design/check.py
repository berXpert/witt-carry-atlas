"""Optimal shared-degree designs on first representatives over F3."""
from pathlib import Path
from runpy import run_path

R=run_path(str(Path(__file__).resolve().parents[1]/'readings'/'check.py'))
Span=R['Span']
order=R['order']

def experiment(n,cap):
    first={}
    for w,A,B,P,M in R['ties']['samples'](n,cap):
        edge=order(P),order(M)
        if edge[0]!=edge[1]:
            first.setdefault(edge,(P,M))
    base=Span()
    for j in range(2):
        for d in sorted({e[j] for e in first}):
            base.add(sum(1<<i for i,e in enumerate(first) if e[j]==d))
    delta=len(first)-len(base)

    blocks=[]
    for k in range(cap):
        block=[]
        for j in range(2):
            a,b=[sum(1<<i for i,y in enumerate(first.values()) if y[j][k]==c) for c in (1,2)]
            block.append((a,b))
        blocks.append(block)

    def full(ks,hot):
        basis=Span()
        basis.pivots=base.pivots.copy()
        for k in ks:
            for a,b in blocks[k]:
                if hot:
                    basis.add(a)
                    basis.add(b)
                else:
                    basis.add(a,b)
        return len(basis)==len(first)

    hs,extra=schedules[n]
    ks=hs+extra
    assert len(set(ks))==len(ks)==(delta+1)//2
    assert len(hs)==(delta+3)//4
    assert full(hs,True) and full(ks,False)
    print(n,len(first),delta,hs,extra,flush=True)

schedules = {
    5: ([21], []),
    6: ([120], [90]),
    7: ([46, 75, 131, 150, 194, 196], [45, 69, 181, 186, 190, 192]),
    8: ([116, 131, 139, 161, 236, 251, 360, 362, 377, 390], [56, 72, 89, 175, 196, 283, 328, 363, 380, 387]),
}

if __name__=='__main__':
    for n in range(5,9): experiment(n,200 if n<8 else 400)

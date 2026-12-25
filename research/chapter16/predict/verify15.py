"""Check all prospective rows with the full arithmetic sampler."""
from pathlib import Path
from subprocess import check_output
from candidates import neg
import sys
rows={}
for line in Path(__file__).with_name('length15.txt').read_text().splitlines():
    w,s,m,L=line.split()
    assert int(m)<int(L)
    rows[w]=(int(m),8748) if s=='1' else (8748,int(m))
direct={}
for line in check_output([sys.argv[1],'15','11664'],input='\n'.join(rows)+'\n',text=True).splitlines():
    w,d,e,p,q=line.split()
    assert (int(d),int(e))==(4374,8748)
    direct[w]=(int(p),int(q))
assert rows==direct and len(rows)==32
for w in sorted(rows):
    if w<neg(w) and direct[w]!=direct[neg(w)][::-1]:
        print(w,direct[w],neg(w),direct[neg(w)])

# Retrospectively check whether each path already failed earlier.
earlier=set()
for n in range(1,15):
    vs=sorted({w[:n] for w in rows})
    t={}
    for line in check_output([sys.argv[1],str(n),str(min(11664,16*3**((n+1)//2)))],
                             input='\n'.join(vs)+'\n',text=True).splitlines():
        w,d,e,p,q=line.split()
        t[w]=(int(p),int(q))
    assert sorted(t)==vs
    for w,(p,q) in t.items():
        P,Q=t[neg(w)]
        if w<neg(w) and (p!=q or P!=Q) and (p,q)!=(Q,P):earlier.add(w)
print("Earlier failures on sampled paths",sorted(earlier))

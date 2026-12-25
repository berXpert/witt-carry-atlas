"""Test first failures across the union of two fitted automata."""
from pathlib import Path
import sys,subprocess
from branches import neg
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'language'))
from cover import fit,first,language
F=first(language())
a,b=[fit(F,13,last)[1] for last in (False,True)]
words=a|b
assert all(len(w)==15 for w in words)
for w in sorted(words):print(w,int(w in a),int(w in b))
if len(sys.argv)>1:
    failures=set()
    for n in (14,15):
        vs={z[:n] for w in words for z in (w,neg(w))}
        t={}
        for l in subprocess.check_output([sys.argv[1],str(n),'15000'],input='\n'.join(sorted(vs))+'\n',text=True).splitlines():
            w,d,e,p,q=l.split()
            t[w]=(p,q)
        assert set(t)==vs
        for w,(p,q) in t.items():
            P,Q=t[neg(w)]
            if (p!=q or P!=Q) and (p,q)!=(Q,P):failures.add(w)
    hits={w for w in words if w in failures and w[:-1] not in failures and all(w[:j] not in F for j in range(1,14))}
    for group in [a,b,a&b,a-b,b-a,words]:
        print('tested',len(group),'confirmed',len(group&hits))
    print('confirmed',*sorted(hits))

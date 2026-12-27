"""Fresh integer ghosts for both endings of each spectrum row."""
from scan import HERE, first, power, run_path
import sys

load = run_path(str(HERE.parent / "prefix/ties.py"))["load"]
if not __debug__:
    raise RuntimeError("Enable assertions")
jobs = {}
for name,D in (("expected.txt",9),("large.txt",27)):
    for line in (HERE/name).read_text().splitlines():
        if not line[:1].isdigit():
            continue
        t,j,c,w = line.split()[-4:]
        # Try the shorter word independently. The DFS prefix is not required.
        v = (w.lstrip("0") if D==27 else w)+("0211022" if t=="1" else "0122011")
        for end,lam in (("0011",-1),("0022",1)):
            assert v+end not in jobs
            jobs[v+end] = D,int(j),int(c),lam
assert len(jobs) == 66
for w,(a,b) in load(sys.argv[1],{w:1296*D+j for w,(D,j,_,_) in jobs.items()}):
    D,j,c,lam = jobs[w]
    d,e = 1134*D,1296*D
    assert first(a)[0]==d and first(b)==(e,lam)
    x,y = power(a[d:d+j+1],8,3),power(b[e:],7,3)
    assert first([r-lam*s for r,s in zip(y,x)])==(j,lam*c),w
print("verified",len(jobs),"signed completions")

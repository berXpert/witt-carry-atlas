"""Independent RR25 audit by triangular compression and Newton interpolation."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from subprocess import check_output
import sys

if not __debug__ or len(sys.argv) not in (2,3):
    raise SystemExit("usage: python3 -B check.py ghost [output-directory]")

ROOT = Path(__file__).resolve().parents[2]
OFF = (-2187,-729,-243,-81,-27,*range(0,55,3))
POS = [(o,j) for o in (6561,10935) for j in OFF]
M = len(OFF)
FIRST = OFF.index(21)
LIMIT = 4


def raw(line):
    word,x,s,_,h,c = line.split()
    text = check_output([sys.argv[1]],input=f'{word} 10989 2\n',text=True)
    a,b = [list(map(int,z)) for z in text.split()]
    assert len(a)==len(b)==10990
    for z,o in [(a,6561),(b,10935)]:
        assert all(not t or i-o in OFF for i,t in enumerate(z[:o+55]))
    p = tuple(z[o+j] for z,o in [(a,6561),(b,10935)] for j in OFF)
    assert (p[0],p[M])==(int(x),int(s))
    return p,int(h),int(c)


@lru_cache(None)
def action(k,c):
    """Exact elementary map t -> t(1+c*t^k) in the absolute exponents."""
    out = []
    for i,(o,j) in enumerate(POS):
        b = 1
        for r in range(1,(54-j)//k+1):
            b = b*(o+j+1-r)//r
            a = b*pow(c,r,3)%3
            if a:
                out.append((i,POS.index((o,j+r*k)),a))
    return out


def move(p,k,c):
    q = bytearray(p)
    for i,j,a in action(k,c):
        q[j] = (q[j]+p[i]*a)%3
    return bytes(q)


def compress(p,m):
    # Set the V tail to zero, moving its values into U. This keeps sums.
    q = bytearray(p)
    for i in range(FIRST,m):
        q[i],q[m+i] = (p[i]+p[m+i])%3,0
    return bytes(q)


def tail_certificate():
    # On any continuation, each compressed grid state stays fixed.
    # Check this on the unit vectors of the free-tail directions as well.
    for k in range(6,18):
        pivot = M+5+1+k
        for c in (1,2):
            assert [(i,j,a) for i,j,a in action(k,c) if M<=j<=pivot] == [(M+6,pivot,c)]
            for i in range(FIRST,M):
                v = bytearray(2*M)
                v[i],v[M+i] = 2,1
                assert not any(compress(move(v,k,c),M))


def census():
    lines = [r for r in (ROOT/'rr5/ghost/rows.txt').read_text().splitlines()
             if int(r.split()[4])>=32805]
    assert len(lines)==56
    states = Counter()
    with ThreadPoolExecutor(6) as pool:
        for p,h,c in pool.map(raw,lines):
            for e in (1,2):
                q = bytes(t*pow(e,o+j,3)%3 for t,(o,j) in zip(p,POS))
                states[q+bytes([h-32805,c*pow(e,h,3)%3])] += 1
    for k in range(1,6):
        states = step(states,k)
    G,R = Counter(),Counter()
    for p,n in states.items():
        if p[-2]==3:
            assert p[M+6]
            G[compress(p,M)] += n
        else:
            R[p] += n
    assert sum(G.values())+sum(R.values())==112*3**5
    tail_certificate()
    for k in range(6,18):
        assert all(compress(move(p,k,c),M)==p for p in G for c in (1,2))
        R = step(R,k)
    return G,R


def step(states,k):
    out = states.copy()
    for c in (1,2):
        for p,n in states.items():
            out[move(p,k,c)] += n
    return out


def parent(p,m):
    return p[:m-1]+p[m:2*m-1]+p[-2:]


def compare_shape(q,children,m):
    # Compare measured residual lifts to the raw chart inside each fiber.
    x,s = q[0],q[m-1]
    h = q[-2]+32805
    v18 = q[m-1+OFF.index(18)]
    d = (q[m-1+OFF.index(27)]-s*x*q[OFF.index(27)])%3
    target = {(0,0)}
    if m==23:  # 51
        if h==32805 and x==s:
            target = {(3-x,x)}
        elif h in (32832,32856):
            target = {(0,z) for z in (3-s,s)
                      if (d,z) in ((0,3-s),(s,3-s),(s,s),(3-s,s))}
    elif m==24:  # 54
        if h==32814:
            target = {(-v18%3,t) for t in range(3)}
        elif h==32805 and x!=s:
            target = {((-v18-t)%3,t) for t in range(3)}
        elif h in (32832,32856) and d==q[m-1+OFF.index(51)]:
            target = {(t,s*x*t%3) for t in range(3)}
        else:
            target = {(u,v) for u in range(3) for v in range(3)}
    assert set(children)==target, (q, set(children), target)


def project(G,R,m,report):
    old = Counter()
    shapes = Counter()
    for p,n in G.items():
        q = parent(p,m)
        assert q not in old and not p[2*m-1]
        if report:
            target = (q[m-1+OFF.index(6)]-q[m-1+OFF.index(18)])%3 if m==24 else 0
            assert p[m-1]==target
        old[q] = n
        shapes[p[m-1]] += 3**(m-1-FIRST)
    if report:
        print('grid parent counts by appended sum',sorted(shapes.items()))
    groups = {}
    for p,n in R.items():
        q = parent(p,m)
        groups.setdefault(q,{})[p[m-1],p[2*m-1]] = n
    out,shapes = Counter(),Counter()
    for q,children in groups.items():
        if report:
            compare_shape(q,children,m)
        assert len(set(children.values()))==1
        n = sum(children.values())
        assert n%3==0
        out[q] = n//3
        branch = 'equal' if q[0]==q[m-1] else 'opposite'
        shapes[q[-2]+32805,branch,tuple(sorted(children))] += 1
    if report:
        for (h,branch,shape),n in sorted(shapes.items()):
            print('residual group',h,branch,shape,n)
    return old,out


def keys(n,budget):
    if n==0:
        yield b''
    else:
        for v in range(min(2,budget)+1):
            for a in keys(n-1,budget-v):
                yield bytes([v])+a


def newton(G,m):
    # Low parameters x,delta,V6,V9,V12,V15,V18. Each remaining V freely
    # parametrizes a pair U,V at fixed sum.
    L = {}
    for p in G:
        key = bytes([p[0]-1,(p[5]-p[m+7])%3-1])+p[m+7:m+FIRST]
        assert key not in L and max(key[:2])<=1
        L[key] = p[:-2]
    assert len(L)==4*3**5
    zero = bytes(7)
    base = L[zero]
    axes = [L[zero[:i]+bytes([1])+zero[i+1:]] for i in range(7)]
    for a,p in L.items():
        for j,v in enumerate(p):
            assert v==(base[j]+sum(t*(u[j]-base[j]) for t,u in zip(a,axes)))%3
    sample = []
    for a,p in L.items():
        if sum(a)>LIMIT:
            continue
        for tail in keys(m-FIRST,LIMIT-sum(a)):
            q = bytearray(p)
            for i,v in enumerate(tail,FIRST):
                q[i],q[m+i] = (p[i]-v)%3,v
            sample.append((sum(a+tail),a+tail,bytes(q)))
    sample.sort(reverse=True)
    return [p for _,_,p in sample],[sum(s<=d for s,_,_ in sample) for d in range(LIMIT+1)]


def evaluate(G,R,m):
    cut = 3*(m-6)
    copies = 3**(m-FIRST)
    hist = Counter(R.values())
    for n in G.values():
        hist[n] += copies
    trials = sum(n*k for k,n in hist.items())
    sites = sum(hist.values())
    assert trials==112*3**(m-7)
    assert len({p[:-2] for p in G})==len(G)
    assert len({p[:-2] for p in R})==len(R)
    assert {p[:-2] for p in G}.isdisjoint(compress(p,m)[:-2] for p in R)
    print('cut',cut)
    print('trials',trials,'sites',sites,'fiber loss',trials-sites)
    print('fiber size and frequency',sorted(hist.items()))
    print('joint conflicts 0')
    print('grid',copies*len(G),'residual',len(R))
    residual = sorted(p[:-2] for p in R)
    if len(sys.argv)==3:
        path = Path(sys.argv[2])/f'{cut}.txt'
        path.write_text(''.join(''.join(map(str,p))+'\n' for p in residual))
    sample,profile = newton(G,m)
    ranks = run_path(str(ROOT/'rr23/review/check.py'))['ranks']
    g,r,x = ranks(sample),ranks(residual),ranks(residual+sample)
    assert g==profile
    print('d H_G H_R H_X defect')
    for d,(i,j,k) in enumerate(zip(g,r,x)):
        assert max(i,j)<=k<=i+j
        print(d,i,j,k,i+j-k)


def main():
    G,R = census()
    for m in range(M,15,-1):
        if m>=22:
            evaluate(G,R,m)
        G,R = project(G,R,m,m>=22)
    baseline = {}
    for row in (ROOT/'rr8/image/rows.txt').read_text().splitlines():
        q,h,c,n = row.split()
        baseline[bytes(map(int,q))+bytes([int(h)-32805,int(c)])] = int(n)
    assert len(baseline)==26376==len(G)*3**(15-FIRST)+len(R)
    for p,n in baseline.items():
        if p[-2]==3:
            assert G[compress(p,15)]==n
        else:
            assert R[p]==n
    print('RR8 all labeled multiplicities matched')


if __name__=='__main__':
    main()

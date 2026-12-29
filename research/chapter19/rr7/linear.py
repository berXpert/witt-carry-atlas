"""Sign-free linear measurements of the observed head at the joint RR6 cut."""
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
from runpy import run_path

if not __debug__:
    raise RuntimeError("enable assertions")

rr6 = run_path(str(Path(__file__).resolve().parents[1]/'rr6/decoder/check.py'))
parent,jet,move = (rr6[k] for k in ('parent','jet','move'))


def adaptive(a,b):
    # RR6 offset order -2187, -729, -243, -81, -27, 0, 3, ..., 27.
    p = (a[4]+b[5])%3
    if p==0:
        if a[1]:
            return 32808,1
        if a[3]:
            return 32814,1
        return 32805,1
    s = (b[4]+a[5])%3
    if not s:
        return 32805,2
    d = (b[-1]-p*s*a[-1])%3
    return (32832,p*d%3) if d else (32856,-p*s%3)


def deep_head(row):
    x,s,u,v = row
    c = (x*v-s*u)%3
    return (32832,c) if c else (32856,-x*s%3)


def adaptive_lower(points):
    # Enumerate every possible first form, allowing any form on each branch.
    forms = list(product(range(3),repeat=4))
    def split(rows,form):
        groups = [[],[],[]]
        for row in rows:
            groups[sum(t*z for t,z in zip(row,form))%3].append(row)
        return groups

    def last(rows):
        return any(all(len(set(map(deep_head,g)))<=1 for g in split(rows,f))
                   for f in forms)

    assert not any(all(last(g) for g in split(points,f)) for f in forms)
    print('adaptive two-query trees excluded for all',len(forms),'first forms')


def fixed_lower(deep,odd,lines):
    # Check that no nonzero vector can be killed on the deep subspace.
    bad = {tuple((i-j)%3 for i,j in zip(p,q)) for p in deep for q in deep
           if deep_head(p)!=deep_head(q)}
    assert len(bad)==80
    print('deep conflicting differences',len(bad))
    for x,e in product((1,2),repeat=2):
        uv = odd[x,e]
        assert len(uv)==6 and len({(v-u)%3 for u,v in uv})==2
    for c,d in product(range(3),repeat=2):
        sites = {((x+c*e)%3,(x+d*e)%3) for x,e in odd}
        if any(i*j for i,j in sites):
            continue
        assert sites=={(1,0),(2,0),(0,1),(0,2)}
        print('possible odd shifts',c,d,'cover all four nonzero axis sites')
    assert lines=={32808:(1,2),32814:(0,1)}
    print('special directions',*(lines[h] for h in sorted(lines)))


def main():
    rows = [line for line in rr6['ROWS'].read_text().splitlines() if int(line.split()[4])>=32805]
    assert len(rows)==56
    deep,odd,lines = set(),{},{}
    with ThreadPoolExecutor(6) as pool:
        for w,x,s,h,l,A,B in pool.map(parent,rows):
            a,b = jet(A,6561),jet(B,10935)
            rr6['certify'](a,b,x,s,h,l)
            for par in product((1,2),range(3),range(3),range(3)):
                e = par[0]
                u,v = move(a,6561,par),move(b,10935,par)
                assert adaptive(u,v)==(h,l*pow(e,h,3)%3)
                if h>=32832 or (h==32805 and x==s):
                    assert u[:5]==(x,0,x,0,x) and v[:5]==(s,3-x,0,x,s)
                    assert not any(u[6:-1]+v[6:-1])
                    if h==32805:
                        assert (u[5],v[5])==(3-e,e)
                        odd.setdefault((x,e),set()).add((u[-1],v[-1]))
                    else:
                        assert u[5]==v[5]==0
                        row = x,s,u[-1],v[-1]
                        assert deep_head(row)==(h,l)
                        deep.add(row)
            if h in (32808,32814) and h not in lines and x==1:
                # The special lines of RR6 costs.py.
                for c in range(3):
                    par = (1,0,0,c) if h==32808 else (1,0,c,0)
                    u,v = move(a,6561,par),move(b,10935,par)
                    assert (u[:-1],v[:-1])==(a[:-1],b[:-1])
                    delta = (u[-1]-a[-1])%3,(v[-1]-b[-1])%3
                    if c==1:
                        lines[h]=delta
                    if c:
                        assert delta==tuple(c*t%3 for t in lines[h])
    assert len(deep)==36
    print('56 histories, 54 substitutions each, deep points',len(deep))
    adaptive_lower(deep)
    fixed_lower(deep,odd,lines)


if __name__=='__main__':
    main()

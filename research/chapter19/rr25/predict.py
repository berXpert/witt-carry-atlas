"""Compute RR25 from raw chart parameters, without a transformed census."""
from functools import lru_cache
from pathlib import Path
from runpy import run_path
from itertools import accumulate

if not __debug__:
    raise RuntimeError('enable assertions')

root = Path(__file__).resolve().parent
rr21 = run_path(str(root.parent/'rr21/predict.py'))
add,insert = rr21['add'],rr21['insert']


@lru_cache(None)
def prod(i,j):
    return rr21['prod'](i[:5],j[:5])+tuple(
        x+y-2 if x+y>2 else x+y for x,y in zip(i[5:],j[5:]))


def mul(p,q):
    out = {}
    for (r,i),x in p.items():
        for j,y in by_chart(q,r):
            k = r,prod(i,j)
            out[k] = (out.get(k,0)+x*y)%3
    return {k:v for k,v in out.items() if v}


def by_chart(q,r):
    return [(i,y) for (s,i),y in q.items() if s==r]


# Exponents x,y,v,u,boolean, then free trits at 36,45 and up to two at 54.
def data(cut):
    coords,forms,quad = rr21['data'](27)
    labels = [(0,-1),(1,-1),(1,1),(-1,1)]  # (D/s,V51/s)
    def lift(p):
        out = {}
        for (r,i),t in p.items():
            if r:
                out[r,i+(0,)*4] = t
            else:
                # Substitute v=D=label*s on the mixed zero chart.
                for j,(label,_) in enumerate(labels):
                    a,b,c,u,z = i
                    k = 4+j,(a,(b+c)%2,0,u,z,0,0,0,0)
                    out[k] = (out.get(k,0)+t*label**c)%3
        return {k:t for k,t in out.items() if t}
    def var(index,*charts):
        return {(r,tuple(int(i==index) for i in range(9))):1 for r in charts}
    cols = {name:lift(p) for name,p in coords.items()}
    eq = list(map(lift,forms))
    for j,index in [(36,5),(45,6)]:
        cols['a'+str(j)] = var(index,2)
        if j==45:
            shift = {k:t for k,t in add((1,cols['U27']),(-1,cols['V27'])).items() if k[0]==1}
            cols['a45'].update(shift)
        cols['b'+str(j)] = var(index,3)
        eq.append(cols['b'+str(j)])
    cols['a51'] = var(0,1)
    cols['b51'] = add(*[(v,var(1,4+j)) for j,(_,v) in enumerate(labels)])
    eq.append(cols['b51'])
    if cut==54:
        cols['a54'] = var(7,1,2,4,5,6,7)
        # On D=V51=s the second coordinate equals -(1+sx)a.
        t = var(7,6)
        cols['b54'] = add((1,var(8,1,3,4,5,7)),(-1,t),
                          (-1,mul(t,mul(var(0,6),var(1,6)))))
        eq.append(cols['b54'])
    return cols,eq,lift(quad)


def ranks(cut):
    cols,forms,quad = data(cut)
    C,K,linear = {},{},{}
    for col in cols.values():
        insert(linear,col)
    frontier = [[cols["Z"]],[]]
    candidates = 0
    for d in range(16):
        for i,space in enumerate((C,K)):
            if d==0:
                if space is C:
                    insert(C,cols['Z'])
                continue
            last = frontier[i]
            new = []
            for col in linear.values():
                for p in last:
                    candidates += 1
                    v = mul(p,col)
                    if insert(space,v):
                        new.append(v)
            if space is K:
                for v in forms if d==1 else [quad] if d==2 else []:
                    if insert(K,v):
                        new.append(v)
            frontier[i] = new
        yield len(C),len(C)-len(K)
        assert candidates<1000000
        if len(K)==(720 if cut==51 else 2520):
            assert len(C)==len(K)
            return
    raise AssertionError('no stabilization')


def main():
    prev = (root.parent/'rr24/forecast.txt').read_text().split('cut 45 trials')[1]
    rows = [list(map(int,row.split())) for row in prev.splitlines()[3:]]
    assert len(rows)==31
    prior = [p[4] for p in rows]
    for cut in (48,51,54):
        profile = [(p[2],p[4]) for p in rows] if cut==48 else list(ranks(cut))
        m = cut//3-1
        coeff = [1,2,1]
        for _ in range(m):
            padded = [0,0]+coeff+[0,0]
            coeff = [sum(padded[i:i+3]) for i in range(len(coeff)+2)]
        hist = [(4,sum(coeff)),(2*3**(m-4-(cut==54)),648*(3 if cut==54 else 1)),
                (2*3**(m-1-2*(cut==54)),24*(9 if cut==54 else 1))]
        if cut==48:
            hist.extend([(4*3**(m-1),24),(8*3**(m-1),12)])
        elif cut==51:
            hist.append((4*3**(m-1),48))
        else:
            hist.extend([(4*3**(m-3),324),(4*3**(m-2),36)])
        trials = 112*3**m
        sites = sum(n for k,n in hist)
        assert sum(k*n for k,n in hist)==trials
        print('cut',cut,'trials',trials,'sites',sites,'fiber loss',trials-sites)
        print('fiber size and frequency',hist)
        print('d grid residual joint defect correction')
        cost = []
        for d,g in enumerate(accumulate(coeff)):
            r,delta = profile[min(d,len(profile)-1)]
            cost.append(delta)
            print(d,g,r,g+r-delta,delta,sum(prior[max(d-2,0):d+1])-delta)
        assert g+r==sites and delta==0
        prior = cost


if __name__=='__main__':
    main()

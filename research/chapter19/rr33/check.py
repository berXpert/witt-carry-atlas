"""RR33: build fixed-coordinate action tables for every RR32 cokernel."""
from collections import Counter
from functools import lru_cache
from itertools import product
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B check.py directory-of-cuts')
cuts = Path(sys.argv[1])
root = Path(__file__).resolve().parents[1]
ops = run_path(str(root/'rr28/ops.py'))
load,chart,filtration,insert,pack,mul,plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))
zero = (0,0)


def reduce_row(B,row,stop=0):
    a,b = row
    while (a|b)>>stop:
        i = (a|b).bit_length()-1
        if i not in B:
            break
        c,d = B[i]
        if a>>i:
            c,d = d,c
        a,b = plus((a,b),(c,d))
    return a,b


def border(C,mask,cols,prev):
    # Low bits record coordinates in a greedily chosen basis of products.
    shift = 32
    B = {}
    for a,b in C.values():
        insert(B,((a&mask)<<shift,(b&mask)<<shift))
    selected,action,cache = [],[],{}
    for x in cols:
        for y in prev:
            z = mul(x,y)
            if z not in cache:
                r = (z[0]&mask)<<shift,(z[1]&mask)<<shift
                a,b = reduce_row(B,r,shift)
                if (a|b)>>shift:
                    e = 1<<len(selected)
                    assert len(selected)<shift
                    assert insert(B,(r[0],r[1]|e))
                    selected.append(z)
                    a,b = e,0
                cache[z] = (a,b)
            action.append(cache[z])
    return tuple(selected),tuple(action)

def tables(case):
    c = int(case[:2])
    m = 6+c//3
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if case=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = root/'rr29/review'/('shifted.txt' if case=='45' else 'common.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    pts = O+E+M
    bit = {p:1<<i for i,p in enumerate(pts)}
    cols = [((1<<len(pts))-1,0)]+[pack(v) for v in zip(*reversed(pts))]
    layers = [C for C,K in filtration(pts,9)]
    x,s,w,a = cols[1],cols[1+m],cols[6+m],cols[m][::-1]
    seen = set()

    @lru_cache(None)
    def step(d,mask,prev):
        return border(layers[d],mask,cols,prev)

    for sign in (1,2):
        H = [p for p in O if p[0]*p[m+5]%3==sign]
        other = sorted(set(O)-set(H))
        hmask = sum(bit[p] for p in H)
        D,B = plus(w,x[::-1] if sign==1 else x),plus(s,x)
        g = [mul(x,a),mul(x,mul(a,a))]
        if case=='45':
            g += [mul(a,D),mul(a,B),mul(mul(a,a),D),mul(mul(a,a),B)]
        for j,k,A in product(range(3),range(3 if c==45 else 1),range(3)):
            rows = [p for p in other if p[11]==j*p[0]%3 and (c==36 or p[17]==k*p[0]%3)]
            six = [p for p in rows if p[m-1]==A*p[0]%3]
            pairs = [(b,h) for b,h in product(range(3),repeat=2) if h!=A]
            for b,h in pairs if case=='45' else [('-', '-')]:
                pair = [p for p in rows if p[20]==h*p[0]%3 and p[14]==b*p[0]%3] if case=='45' else []
                for i,em in enumerate(small):
                    W = H+six+pair+em
                    mask = sum(bit[p] for p in W)
                    assert mask not in seen and bin(mask).count('1')==len(W)
                    seen.add(mask)
                    size = sum(not p[m-1] for p in W)
                    prev = tuple(g+([mul(a,D)] if case!='45' and A else []))
                    dims,actions = [len(prev)],[]
                    for d in range(2,8 if c==36 else 10):
                        # RR32 restriction to H is bijective on targets from d=4.
                        prev,action = step(d,mask if d<4 else hmask,prev)
                        actions.append(action)
                        dims.append(len(prev))
                    assert dims[-1]==0
                    yield (case,size,sign,j,k,A,b,h,i),(tuple(dims),tuple(actions))


@lru_cache(None)
def relations(n,h,previous,current):
    # Work in V tensor M_(d-1). Flatten variable first, then basis index.
    B = {}
    def apply(i,row):
        value = zero
        for q,bits in enumerate(row):
            while bits:
                j = bits.bit_length()-1
                v = current[i*h+j]
                value = plus(value,v[::-1] if q else v)
                bits ^= 1<<j
        return value

    if previous:
        k = len(previous)//n
        for i in range(n):
            for j in range(i):
                for l in range(k):
                    a,b = previous[i*k+l]
                    c,e = previous[j*k+l]
                    if a|b|c|e:
                        assert apply(i,(c,e))==apply(j,(a,b))
                        insert(B,((c<<(i*h))|(b<<(j*h)),(e<<(i*h))|(a<<(j*h))))
    pivots,chosen = [],[]
    for i,(a,b) in enumerate(current):
        if (a,b)==(1<<len(pivots),0):
            pivots.append(i)
            continue
        assert (a|b)>>len(pivots)==0
        r = (1<<i,0)
        for j,p in enumerate(pivots):
            if (a|b)>>j&1:
                r = plus(r,(0,1<<p) if a>>j&1 else (1<<p,0))
        if insert(B,r):
            chosen.append(r)
    assert len(B)+len(pivots)==n*h
    return pivots,chosen


def presentation(case,t):
    dims,actions = t
    offsets = [-2187,-729,-243,-81,-27,*range(0,int(case[:2])+1,3)]
    names = ['Z']+[f'{u}[{i}]' for u in 'UV' for i in offsets]
    words = ['e','f','g','h','i','j'][:dims[0]]
    previous = ()
    for d,current in enumerate(actions,2):
        h = len(words)
        def lift(k):
            return names[k//h]+'*'+words[k%h]
        pivots,chosen = relations(len(names),h,previous,current)
        assert len(pivots)==dims[d-1]
        for a,b in chosen:
            terms = []
            while a|b:
                k = (a|b).bit_length()-1
                terms.append(('+' if a>>k else '-')+lift(k))
                a,b = a&~(1<<k),b&~(1<<k)
            yield d,''.join(terms)
        words = [lift(p) for p in pivots]
        previous = current

def rank(t,terms):
    B = {}
    for j in range(6):
        v = zero
        for i in terms:
            p = t[1][0][6*abs(i)+j]
            v = plus(v,p if i>=0 else p[::-1])
        insert(B,v)
    return len(B)


# Linear forms found by searching short sums. Indices in the variable
# list above, negative indices mean subtraction.
tests = [
 [6,-36,-12,-15,-22],[-18],[-18,-12,-27,-15,42,0],[-18,-12,-39],
 [-33,-27,22],[39,-33,-22,0],[-27,-21,15,-22],[42,18,-6],
 [-15,-33,-6,18,21],[1,12,-39,-36,42],[0,-36,-42],[12,1,-27],
 [-6,-42,22,27,36],[6,-18,15],[-36,21],[-39,21,-15],[-22,-36,21,-1],
 [0,1],[18,22,6,21],[-22,0,-12],[27,12,36,22],[15,6],[6,22,15,18,33,-12]]


def run(case,catalog,out):
    ids,signatures,counts = {},set(),Counter()
    keys = {}
    for params,t in tables(case):
        size = params[1]
        if case=='45':
            _,_,sign,J,K,A,b,c,i = params
            key = (size,sign,J,K,i)+{64:(),66:(A,),70:(b,c)}[size]
            assert keys.setdefault(key,t)==t
        assert tuple(t[0][:-1])==dimensions[size]
        if t not in ids:
            number = len(ids)+1
            sig = ''.join(str(rank(t,test)) for test in tests) if case=='45' else str(size)
            assert sig not in signatures
            signatures.add(sig)
            if size in (64,66):
                # Apply x to vg in degree two, even when no new cubic is needed.
                vg = t[1][0][15*6+2]
                value = zero
                for q,bits in enumerate(vg):
                    for j in range(11):
                        if bits>>j&1:
                            v = t[1][1][11+j]
                            value = plus(value,v[::-1] if q else v)
                assert value==zero
            degrees = Counter()
            print(case,number,file=out)
            for d,relation in presentation(case,t):
                if d==3:
                    assert size==64 and relation=='+U[-2187]*U[27]*g'
                print(d,relation,file=out)
                degrees[d] += 1
            ids[t] = number,sig,tuple(sorted(degrees.items()))
        number,sig,profile = ids[t]
        counts[size,profile,number] += 1
        print(*params,number,sig,sep=',',file=catalog)
    if case=='45':
        assert len(keys)==len(ids)
    summary = Counter((size,p,freq) for (size,p,num),freq in counts.items())
    for (size,p,freq),classes in sorted(summary.items()):
        print(case,size,'relations',dict(p),'classes',classes,'each',freq)
    return sum(counts.values())


dimensions = {}
for line in (root/'rr32/expected.txt').read_text().splitlines():
    if line.startswith('sizes '):
        size = int(line.split()[1])
    if line.startswith('cokernel '):
        dimensions[size] = tuple(int(v) for v in line.split()[2:-2] if int(v))

with (cuts/'catalog.csv').open('w') as catalog,(cuts/'relations.txt').open('w') as out:
    print('case,size,sign,J,K,A,B,C,small,table,signature',file=catalog)
    assert [run(case,catalog,out) for case in ('36','45-control','45')]==[378,1134,972]

# Save a compact presentation per table, relative to the first in its case.
groups = {}
for line in (cuts/'relations.txt').read_text().splitlines():
    tag,value = line.split()
    if tag in ('36','45-control','45'):
        group = groups[tag,int(value)] = set()
    else:
        assert line not in group
        group.add(line)
with (cuts/'presentations.txt').open('w') as out:
    for (case,num),group in groups.items():
        base = groups[case,1] if num!=1 else set()
        print(case,num,file=out)
        for line in sorted(base-group):
            print('drop',line,file=out)
        for line in sorted(group-base):
            print('add',line,file=out)

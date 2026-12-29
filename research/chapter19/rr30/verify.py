"""RR30. Certify parent rings and minimal kernel generators on all RR29 slices."""
from collections import Counter
from contextlib import redirect_stdout
from functools import lru_cache
from io import StringIO
from pathlib import Path
from runpy import run_path
import sys

if not __debug__ or len(sys.argv)!=2:
    raise SystemExit('usage: python3 -B verify.py directory-of-cuts')
cuts = Path(sys.argv[1])
old = Path(__file__).resolve().parents[1]/'rr29'
log = StringIO()
with redirect_stdout(log):
    study = run_path(str(old/'classify.py'))
assert log.getvalue()==(old/'expected.txt').read_text()
ops = study['ops']
load,chart,filtration,insert,pack,mul,plus = (
    ops[k] for k in ('load','small_chart','filtration','insert','pack','multiply','plus'))


def restricted(B,mask):
    rows = {}
    for a,b in B.values():
        insert(rows,(a&mask,b&mask))
    return rows


def algebra(cut):
    R = load(cuts/f'{cut}.txt',132 if cut==33 else 276)
    index = {p:1<<i for i,p in enumerate(R)}
    table = list(filtration(R))
    assert len(table[-1][1])==len(R)
    letters = 'ZXYvu'+('w' if cut==42 else '')
    cols = {s:pack(p[i] for p in reversed(R)) for s,i in zip(letters[1:],(5,8,14,11,17))}
    cols['Z'] = (1<<len(R))-1,0
    cols['+'] = plus(cols['X'],cols['Y'][::-1])
    cols['-'] = plus(cols['X'],cols['Y'])

    def value(word):
        v = cols['Z']
        for s in word:
            v = mul(v,cols[s])
        return v

    # Verify the monomial presentation and all standard bases.
    relations = ['ZZ','XX','XY','YY','Xu','Yu','Xvv','vvv','uuu']
    if cut==42:
        relations += ['Xw','Yw','www']
    for word in relations:
        assert not insert(table[len(word)][1].copy(),value(word))
    normal = ['']
    for d,(C,K) in enumerate(table):
        if not d:
            continue
        normal = [w+s for w in normal for s in letters
                  if (not w or letters.index(w[-1])<=letters.index(s))
                  and all(any((w+s).count(t)<r.count(t) for t in set(r)) for r in relations)]
        B = K.copy()
        assert all(insert(B,value(w)) for w in normal)
        assert len(B)==len(C)
    assert not normal
    D = [len(C)-len(K) for C,K in table]
    O = sum(index[p] for p in R if chart(p)=='O')
    Q = [len(restricted(C,O))-len(restricted(K,O)) for C,K in table]
    assert [i-j for i,j in zip(D,Q)]==[0,2,4,3,1]+[0]*6
    print('parent',cut,'basis dimensions',*D)

    @lru_cache(None)
    def ideal(gens):
        prev = []
        dims,new = [],[]
        for d,(C,K) in enumerate(table[1:],1):
            B = K.copy()
            prev = [z for u in prev for s in letters if insert(B,z:=mul(u,cols[s]))]
            start = len(B)
            for word in gens:
                if len(word)==d:
                    assert insert(B,value(word)), (gens,word)
                    prev.append(value(word))
            dims.append(len(B)-len(K))
            new.append(len(B)-start)
        assert not any(dims[4:]) and sum(new)==len(gens)
        print(' ideal',','.join(gens) or 'zero','dimensions',*dims[:4],'new',*new[:4])
        return tuple(dims[:4])

    @lru_cache(None)
    def check(mask,gens):
        dims = ideal(gens)
        for d in range(1,5):
            C,K = table[d]
            B = restricted(K,mask)
            loss = D[d]-len(restricted(C,mask))+len(B)
            assert dims[d-1]==loss
            for word in gens:
                if len(word)==d:
                    a,b = value(word)
                    assert not insert(B.copy(),(a&mask,b&mask))
        # In higher degrees RR29 bounds the cost between equal Q and D.

    check(O,('X','Y'))
    return index,check


def generators(case,a,n,sign):
    line = '+' if sign==1 else '-'
    if case=='45':
        if a:
            return ('Y','Xv','XZ')
        return {70:('Xv',),66:('Xv','Yv'),64:(line,'Xv')}[n]
    if a:
        return ('X','Y')
    return {38:(),74:(),32:(line,),68:(line,)}[n]


def verify(case,index,check):
    c = int(case[:2])
    m = 6+c//3
    R = load(cuts/f'{c}.txt',276 if c==36 else 708)
    if case=='45-control':
        R = sorted(p[:20]+(0,)+p[21:-1]+(0,) if chart(p)=='E' else p for p in R)
    O,E,M = ([p for p in R if chart(p)==t] for t in 'OEM')
    file = old/'review'/('shifted.txt' if case=='45' else 'common.txt')
    small = [[(E+M)[int(i)] for i in line.split()] for line in file.read_text().splitlines()]
    counts = Counter()
    for sign in (1,2):
        H = [p for p in O if p[0]*p[m+5]%3==sign]
        P = [p for p in O if p not in H]
        for _,_,six,pair in study['layouts'](P,c,case=='45'):
            for em in small:
                W = H+six+pair+em
                for a in range(3):
                    S = {p[:m-1]+p[m:-1] for p in W if -p[m-1]%3==a}
                    gens = generators(case,a,len(S),sign)
                    check(sum(index[p] for p in S),gens)
                    counts[gens] += 1
    assert sum(counts.values())==3*{'36':378,'45-control':1134,'45':972}[case]
    print(case,'slice counts',sorted(counts.items()))


verify('36',*algebra(33))
parent = algebra(42)
verify('45-control',*parent)
verify('45',*parent)

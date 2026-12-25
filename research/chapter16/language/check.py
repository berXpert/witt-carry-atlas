"""Replay the four observed subtree maps and minimize the finite languages."""
from collections import defaultdict
from itertools import combinations, product
from pathlib import Path
import sys

SWAPS = [('12221','12222'), ('1221111','1221112'), ('122112221','122112222')]
ROOT = '12220220'
REST = '122112211'


def neg(w):
    return w.translate(str.maketrans('12','21'))


def first(words):
    return {w for w in words if not any(w[:k] in words for k in range(len(w)))}


def residuals(words):
    R=defaultdict(set)
    for w in words:
        for j in range(3,len(w)+1):
            R[w[:j]].add(w[j:])
    return {w:frozenset(s) for w,s in R.items()}


def minimize(words):
    # States are suffix sets relative to the fixed prefix 122.
    R=residuals(words)
    states=[R['122']]
    ids={states[0]:0}
    rows=[]
    for i,L in enumerate(states):
        children=[]
        for a in '012':
            H=frozenset(v[1:] for v in L if v.startswith(a))
            if H not in ids:
                ids[H]=len(states)
                states.append(H)
            children.append(ids[H])
        rows.append((i,int('' in L),*children))
    assert set(states)==set(R.values())|{frozenset()}
    # Enumerate every accepted path. Nonempty languages strictly shorten.
    def walk(q,w):
        if not states[q]:return
        if rows[q][1]:yield w
        for a,u in zip('012',rows[q][2:]):
            yield from walk(u,w+a)
    assert set(walk(0,'122'))==words
    return len(R)+1,rows


def split(words,h):
    old=residuals({w for w in words if len(w)<=h})
    new=residuals({w for w in words if len(w)==h+2})
    pairs=[(p,q) for p,q in combinations(sorted(old),2)
           if len(p)==len(q) and old[p]==old[q] and old[p]!={''}]
    return len(pairs),sum(new.get(p,set())!=new.get(q,set()) for p,q in pairs)


def classify(words):
    def partner(w):
        for a,b in SWAPS:
            if w.startswith(a):return b+w[len(a):]
            if w.startswith(b):return a+w[len(a):]
        if w.startswith(ROOT):return ROOT+neg(w[len(ROOT):])
        assert w.startswith(REST)
        return w
    for w in words:
        u=partner(w)
        assert u in words and partner(u)==w
        assert (u==w)==w.startswith(REST)
    return [sum(w.startswith(a) for w in words) for a,b in SWAPS]+[
            sum(w.startswith(ROOT) for w in words)//2,
            sum(w.startswith(REST) for w in words)]


def language():
    rows=[line.split() for line in (Path(__file__).resolve().parents[1]/
           'predict'/'results.txt').read_text().splitlines() if not line.startswith('summary')]
    words={r[0] for r in rows}
    F=first(words)
    assert len(words)==275 and len(F)==47
    assert F=={r[0] for r in rows if r[-2]=='1'}
    assert classify(words)==[103,21,4,3,13]
    assert classify(F)==[11,7,2,3,1]
    print('coverage',classify(words),classify(F))
    for h in (7,9,11,13):
        before={w for w in F if len(w)<=h}
        trie,dfa=minimize(before)
        t2,d2=minimize({w for w in words if len(w)<=h})
        print(h,len(before),trie,len(dfa),t2,len(d2),split(F,h) if h<13 else '-')
    table='state accept on0 on1 on2\n'+''.join(' '.join(map(str,row))+'\n' for row in dfa)
    if '--emit' in sys.argv:print(table,end='')
    else:assert Path(__file__).with_name('first.dfa.txt').read_text()==table
    return words


def full(folder,words):
    total=[0]*4
    observed=set()
    for n in range(1,14):
        R=[tuple(map(int,line.split())) for line in (folder/f'atlas{n}').open()]
        assert len(R)==3**n
        def side(w):
            return R[int(w,3)]+R[int(neg(w),3)]
        for i,(a,b) in enumerate(SWAPS+[(ROOT,ROOT)]):
            if n<len(a):continue
            for digits in product('012',repeat=n-len(a)):
                s=''.join(digits)
                u,v=side(a+s),side(b+(s if i<3 else neg(s)))
                if i==3:v=v[:2]+v[2:4][::-1]+v[4:6]+v[6:][::-1]
                assert u==v
                total[i]+=1
        if n>=3:
            for digits in product('012',repeat=n-3):
                w='122'+''.join(digits)
                x=side(w)
                if x[2]!=x[3] and x[2:4]!=x[6:8][::-1]:observed.add(w)
        if n==11:
            a,b=side('12211222111'),side('12221221111')
            assert a[:6]==b[:6] and (a[6],b[6])==(1221,1242)
    assert observed==words
    print('tested suffixes',total)


if __name__=='__main__':
    words=language()
    if len(sys.argv)>1 and sys.argv[1]!='--emit':full(Path(sys.argv[1]),words)

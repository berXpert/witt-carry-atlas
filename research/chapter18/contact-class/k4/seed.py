"""Measure further readings over the sparse future quotient."""
from future import slots,ratio,distinguish,machine,decode
from collections import defaultdict
from itertools import combinations,product
import sys
sys.path.insert(0,'../contact31')
from wide import data
from domain import degrees

labels = data()
starts = machine['start']
words = [format(i%32,'05b').translate(str.maketrans('01','12')) for i in range(64)]
R = [ratio(*slots(w),4) for w in words]


def fibers(keys):
    index = defaultdict(set)
    for k,q in zip(keys,starts):
        index[k].add(q)
    return len(index),max(map(len,index.values())),[sorted(v) for v in index.values() if len(v)>1]


def search(keys):
    bad = [(i,j) for i,j in combinations(range(64),2)
           if keys[i]==keys[j] and starts[i]!=starts[j]]
    print('fibers',fibers(keys),'constraints',len(bad))
    for k in range(1,len(degrees)+1):
        for cols in combinations(range(len(degrees)),k):
            for coeff in product((1,2),repeat=k-1):
                weights = list(zip(cols,(1,)+coeff))
                def read(i):
                    return sum(c*labels[i][j] for j,c in weights)%3
                if all(read(i)!=read(j) for i,j in bad):
                    print('reading',[(degrees[j],c) for j,c in weights])
                    return
    print('no linear trit')


if __name__=='__main__':
    for z in (False,True):
        search([(r,z and i>=32) for i,r in enumerate(R)])
    print('plus bit and slot one',fibers([(r,i>=32,slots(words[i])[0][1]) for i,r in enumerate(R)]))
    assert fibers([(tuple(a),tuple(b),i>=32) for i,w in enumerate(words)
                   for a,b in [slots(w)]])[1]==1
    for i,j in combinations(range(32),2):
        if R[i]==R[j] and starts[i]!=starts[j]:
            t,u,v = distinguish(starts[i],starts[j])
            assert u and v and min(u[0],v[0])>=0
            print(words[i],words[j],t,u,v)


def costs():
    for m in (1,2):
        keys = [ratio(*slots(w),m) for w in words]
        bad = [(i,j) for i,j in combinations(range(64),2)
               if keys[i]==keys[j] and starts[i]!=starts[j]]
        assert fibers(keys)[1]==3
        for b in (1,2,3,4):
            cols = [k for k,d in enumerate(degrees) if d%3**b]
            diffs = {tuple((labels[i][k]-labels[j][k])%3 for k in cols)
                     for i,j in bad}
            def ok(c):
                return all(sum(a*t for a,t in zip(c,row))%3 for row in diffs)
            answer = next((c for c in product(range(3),repeat=len(cols)) if ok(c)),None)
            assert bool(answer)==(m==2 and b==4)
            print('width',m,'Q',b,'one linear trit',answer)
        assert fibers([(r,a[1],a[5]) for r,a in zip(keys,labels)])[1]==1
    assert fibers([(r,a[5],a[8]) for r,a in zip(R,labels)])[1]==1
    assert fibers([(r,(a[3]+a[5])%3) for r,a in zip(R,labels)])[1]==1
    assert labels[12][:5]==labels[44][:5]
    assert fibers([(r,tuple(a[:5])) for r,a in zip(R,labels)])[1]>1


def certificate():
    table = {}
    for i,a in enumerate(labels):
        x,r = ratio(*slots(words[i]),2)
        key = (x,*r,(a[3]+a[5])%3)
        assert table.setdefault(key,starts[i])==starts[i]
    for k,v in sorted(table.items()):
        print('start',''.join(map(str,k)),v)
    suffix = '1112211221212111'
    for i in (3,12,44):
        word = '0'*(i//32)+words[i]+suffix
        print('triple',word,labels[i][3],labels[i][5],decode(word))
    assert len({decode('0'*(i//32)+words[i]+suffix) for i in (3,12,44)})==3


if __name__=='__main__':
    costs()
    certificate()

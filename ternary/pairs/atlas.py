import csv
from collections import defaultdict,deque,Counter
from math import gcd
from fractions import Fraction
def get(K):
    a=[tuple(map(int,s.split())) for s in open(f'pairs{K}.txt')]
    assert len(set(a))==len(a)
    w={0:''}
    todo=deque([0])
    P={};U={};Z={};scales=defaultdict(set)
    while todo:
        i=todo.popleft()
        d,e,*edges=a[i]
        P.setdefault((d,e),w[i])
        for b,t in enumerate(edges):
            v=w[i]+str(b)
            if t not in w:
                w[t]=v
                todo.append(t)
            (U if b else Z).setdefault(a[t][:2],v)
    assert len(a)==len(w)
    return a,P,U,Z,w
def compare(a,other,root,K):
    todo=[(0,root)];seen=set()
    while todo:
        x,y=todo.pop()
        if (x,y) in seen:continue
        seen.add((x,y))
        assert tuple(min(K+1,v)for v in a[x][:len(other[y])-3])==other[y][:-3]
        todo.extend(zip(a[x][-3:],other[y][-3:]))
    print('Matching states',len(seen))
def entry(d,e):
    if e<d:return 'drop'
    if d==e:return 'zero tie'
    if e<2*d:return 'change first'
    if e==2*d:return 'unit tie'
    return 'square first'
if __name__=='__main__':
    K=243
    a,P,U,Z,w=get(K)
    f=open('tail/proof/automaton.txt')
    root=int(next(f));compare(a,[tuple(map(int,l.split())) for l in f],root,243)
    compare(a,get(81)[0],0,81)
    valid={p:s for p,s in P.items() if max(p)<=K}
    scales=defaultdict(set)
    with open('attainable-pairs.csv','w',newline='') as f:
        out=csv.writer(f);out.writerow(['d','e','ratio','gcd','interior','interior length','unit ending possible','zero ending possible','comparison'])
        for (d,e),s in sorted(valid.items()):
            q=Fraction(e,d);scales[q].add(gcd(e,d))
            out.writerow([d,e,q,gcd(d,e),s,len(s),(d,e) in U,(d,e) in Z,entry(d,e)])
    print('states/pairs/exact/ratios/maxlen',len(a),len(P),len(valid),len(scales),max(map(len,valid.values())))
    print('distinct d and e',len(set(d for d,e in valid)),len(set(e for d,e in valid)))
    print('unit,zero,both',*[len(set(F)&set(valid))for F in (U,Z,U.keys()&Z.keys())])
    print('types',Counter(entry(*p)for p in valid))
    for d in (1,2,4,5,6,8,10,12,13,15,18,24,36,48):
        print(d,'unit',sorted(e for p,e in U if p==d and e<=K),'zero',sorted(e for p,e in Z if p==d and e<=K)[:12])
    for e in (3,9,27,81,243):print('e',e,[(d,s)for (d,h),s in valid.items() if h==e])
    for q in map(Fraction,['1','2','3/2','4/3','5/3','6/5','8/7','12/13','9/4']):print(q,sorted(scales[q]))
    for cond in (lambda d,e:d%2 and (2*e>=3*d or e%6),lambda d,e:2*e<3*d and e%6,lambda d,e:2*e<=4*d and e%2):
        print('exceptions unit',[(d,e,s)for (d,e),s in U.items()if max(d,e)<=K and cond(d,e)][:20])
    for i,(d,e,z,b,c) in enumerate(a):
        if a[b][0]!=a[c][0] or e==d:
            for j,(x,y,*t) in enumerate(a[:i]):
                if (x,y)==(d,e) and (a[t[0]][0]!=a[z][0] or a[t[1]][0]!=a[b][0]) and d<=15:
                    print('split',d,e,w[i],[a[k][0] for k in (z,b,c)],w[j],[a[k][0]for k in t]);break

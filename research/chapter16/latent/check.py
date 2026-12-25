"""One-step labels. Features involve prefix responses only."""
from pathlib import Path
from collections import defaultdict
import sys


def data(n, feature_dir, census):
    H={}
    for row in (feature_dir/f'p{n}').read_text().splitlines():
        i,d,a=row.split()
        H[int(i)]=(int(d),bytes(int(x) for x in a))
    assert len(H)==2*3**(n-3)
    def mirror(i):
        j=0
        for k in range(n):
            j+=(-i%3)*3**k
            i//=3
        return j
    # Only use the next census for labels.
    slab=3**(n-2)
    indices=set(range(17*slab,18*slab)) | set(range(22*slab,23*slab))
    with (census/f'atlas{n+1}').open() as f:
        G={i:tuple(map(int,line.split()[2:])) for i,line in enumerate(f) if i in indices}
    assert len(G)==2*slab
    for i in range(17*3**(n-3),18*3**(n-3)):
        j=mirror(i)
        d,a=H[i]
        D,u=H[j]
        y=any(G[i*3+z][0]!=G[i*3+z][1] and
              G[i*3+z]!=G[j*3+(-z)%3][::-1] for z in range(3))
        b=bytes(v*(1 if (D+h)%2 else -1)%3 for h,v in enumerate(u))
        yield (d,D),y,bytes((x-y)%3 for x,y in zip(a,b)),bytes(x+3*y for x,y in zip(a,b))


def search(R,t):
    negatives=defaultdict(list)
    for r in R:
        if not r[1]:negatives[r[0]].append(r[t])
    disjoint=set()
    for key,y,*_ in R:
        if y:disjoint.add(key)
    fp=sum(len(negatives[key]) for key in disjoint)
    masks=set()
    for r in R:
        if not r[1]: continue
        for s in negatives[r[0]]:
            mask=sum(1<<i for i,(a,b) in enumerate(zip(r[t],s)) if a!=b)
            assert mask
            masks.add(mask)
    K=max((m&-m).bit_length()-1 for m in masks)
    masks={m&((1<<(K+1))-1) for m in masks}
    # Every pair must be separated. Supersets impose no extra restriction.
    short=[]
    for m in sorted(masks,key=lambda m:(m.bit_count(),m)):
        if not any((m&v)==v for v in short):short.append(m)
    sep=[sum(1<<i for i,m in enumerate(short) if m>>k&1) for k in range(K+1)]
    def solve(s,d):
        if not s:return []
        if not d:return None
        m=short[(s&-s).bit_length()-1]
        while m:
            k=(m&-m).bit_length()-1
            m &= m-1
            if d==1 and s&~sep[k]: continue
            a=solve(s&~sep[k],d-1)
            if a is not None:return [k]+a
    for size in range(1,10):
        ks=solve((1<<len(short))-1,size)
        if ks:
            pos={(r[0],tuple(r[t][k] for k in ks)) for r in R if r[1]}
            assert not any((r[0],tuple(r[t][k] for k in ks)) in pos for r in R if not r[1])
            return fp,K,sorted(ks)
    raise AssertionError('increase search depth')


if __name__=='__main__':
    for n in (6,8,10,11):
        R=list(data(n,Path(sys.argv[1]),Path(sys.argv[2])))
        print(n,len(R),sum(r[1] for r in R),sum(r[1] and r[2][11]==0 for r in R),flush=True)
        if n==6:
            assert all(y==(key==(36,36) and delta[11]==2) for key,y,delta,_ in R)
        if n==11:
            a,b=[R[int(w,3)-17*3**8] for w in ("12221112010","12221112001")]
            assert a[1] and not b[1] and a[0]==b[0]==(282,290)
            assert a[3][:141]==b[3][:141] and a[3][141]!=b[3][141]
        for t in (3,2):
            print(t,search(R,t),flush=True)

"""Retrospective separation of first-failure ancestors in family 122."""
from pathlib import Path
from collections import Counter, defaultdict
import sys


def labels():
    first=defaultdict(set)
    prior=set()
    for line in (Path(__file__).resolve().parents[1]/'predict'/'results.txt').read_text().splitlines():
        w,*info=line.split()
        if w=='summary':
            continue
        assert w.startswith('122')
        assert (info[-2]=='1') == (not any(w[:i] in prior for i in range(1,len(w))))
        prior.add(w)
        if info[-2]=='1':
            first[len(w)].add(w)
    assert {k:len(v) for k,v in first.items()}=={7:2,9:5,11:12,13:28}
    return first


def features(n,folder):
    H={}
    with (folder/f'p{n}').open() as f:
        for line in f:
            i,d,a=line.split()
            H[int(i)]=(int(d),bytes(int(x) for x in a))
    assert len(H)==2*3**(n-3)
    for i in range(17*3**(n-3),18*3**(n-3)):
        u=i
        j=0
        for k in range(n):
            j+=(-u%3)*3**k
            u//=3
        d,a=H[i]
        D,b=H[j]
        yield i,(d,D),bytes(x+3*((y if (D+h)%2 else -y)%3)
                            for h,(x,y) in enumerate(zip(a,b)))


def certificate(R,pos):
    neg=defaultdict(set)
    dp=Counter()
    for i,d,x in R:
        if i not in pos:
            neg[d].add(x)
            dp[d]+=1
    fp=sum(dp[d] for d in {d for i,d,x in R if i in pos})
    required=set()
    for i,d,x in R:
        if i not in pos:continue
        for z in neg[d]:
            m=sum(1<<j for j,(a,b) in enumerate(zip(x,z)) if a!=b)
            if not m:return fp,None,None,None
            required.add(m)
    k=max(((m&-m).bit_length()-1 for m in required),default=-1)
    required={m&((1<<(k+1))-1) for m in required}
    short=[]
    for m in sorted(required,key=lambda m:(m.bit_count(),m)):
        if not any((m&v)==v for v in short):short.append(m)
    masks=[sum(1<<i for i,m in enumerate(short) if m>>j&1) for j in range(k+1)]
    def search(s,t):
        if not s:return []
        if not t:return None
        m=short[(s&-s).bit_length()-1]
        if t==1:
            while m and s:
                m &= short[(s&-s).bit_length()-1]
                s &= s-1
            return [(m&-m).bit_length()-1] if m else None
        while m:
            j=(m&-m).bit_length()-1
            m &= m-1
            tail=search(s&~masks[j],t-1)
            if tail is not None:return [j]+tail
    for size in range(12):
        ks=search((1<<len(short))-1,size)
        if ks is not None:
            ks.sort()
            key=lambda d,x:(d,tuple(x[j] for j in ks))
            groups=Counter(key(d,x) for i,d,x in R if i in pos)
            assert all(key(d,x) not in groups for i,d,x in R if i not in pos)
            return fp,k,ks,sum(z==1 for z in groups.values())
    raise AssertionError('increase cutoff')


if __name__=='__main__':
    first=labels()
    for n in range(4,13):
        R=list(features(n,Path(sys.argv[1])))
        for t,words in first.items():
            if t<=n: continue
            pos={int(w[:n],3) for w in words}
            fp,k,ks,s=certificate(R,pos)
            sig=lambda d,x:(d,tuple(x[j] for j in ks))
            counts=Counter(sig(d,x) for i,d,x in R)
            print(n,t,len(R),len(pos),fp,k,ks,s,sum(v==1 for v in counts.values()),flush=True)
            if t==13:
                Z={int(w[:n],3) for w in words if '0' in w}
                assert all(counts[sig(d,x)]==1 for i,d,x in R if i in Z)
            if t==11 and n>=5:
                target={int(w[:n],3) for w in first[13]}
                for name,fn in [('depth',lambda d,x:d), ('paired',sig)]:
                    keys={fn(d,x) for i,d,x in R if i in pos}
                    alerts={i for i,d,x in R if fn(d,x) in keys}
                    if name=='paired':assert alerts==pos
                    print('reuse',n,name,len(alerts&target),len(alerts-target),len(target-alerts))

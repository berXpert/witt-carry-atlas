"""Compare the first flag cutoff with the extrapolation 990 * 3^((n-12)/2)."""
from itertools import groupby
from collections import Counter

for n in range(6,15,2):
    z=3**((n-4)//2)
    data=[]
    for row in open('f'+str(n),'rb'):
        w,p,q,s=row.split()
        gap=abs(int(p)-int(q))
        assert gap in (0,2*z) and len(s)==20*z-1
        data.append((s,gap,w))
    assert len(data)==2**(n-2)
    data.sort()
    def first(a,b):
        delta=int.from_bytes(a,'big')^int.from_bytes(b,'big')
        assert delta
        return len(a)+1-(delta.bit_length()-1)//8
    cutoff=max(first(a,b) for (a,g,_),(b,h,_) in zip(data,data[1:]) if g!=h)
    print(n,len(data),'flag',cutoff,'gaps',dict(sorted(Counter(g for _,g,_ in data).items())))
    pairs=set()
    for b in range(4):
        key=lambda row:row[0][b:cutoff-1:4]
        for _,group in groupby(sorted(data,key=key),key):
            group=list(group)
            for a,g,u in group:
                if g:continue
                for c,h,v in group:
                    if not h:continue
                    diff=[]
                    for k,(x,y) in enumerate(zip(a,c),2):
                        if k>cutoff:break
                        if x!=y:diff.append(k)
                        if len(diff)>3:break
                    if len(diff)<=3:pairs.add((u,v,tuple(diff)))
    print('distances', [sum(len(t)==d for _,_,t in pairs) for d in (1,2,3)],
          'axes',sorted(Counter(t[0] for _,_,t in pairs if len(t)==1).items()),flush=True)
    if n==14:
        # Coefficients on five positions. One, two and three checks respectively.
        S=(2916,2970,2952,2961,2964)
        H=[[(1,1,0,0,0)],
           [(1,1,0,0,0),(1,2,0,1,1)],
           [(1,1,1,0,0),(1,2,2,1,1),(1,2,2,1,2)]]
        A={w:[s[j-2]-48 for j in S] for s,g,w in data}
        for r,rows in enumerate(H,1):
            def distance(u,v,t):
                diff=[x-y for x,y in zip(A[u],A[v])]
                return len(t)+sum(sum(x*y for x,y in zip(row,diff))%3!=0 for row in rows)
            assert min(distance(*pair) for pair in pairs)==r+1
            print('losses',r,'checks',len(rows))

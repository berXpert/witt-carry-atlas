from itertools import combinations
from collections import defaultdict,Counter
from rows import np, head


def filtration(e,h,m):
    a = head(e)
    key = [a,head(h)]
    if a:
        i,x = a
        while head(h):
            j,y = head(h)
            k = 10*m+j-i
            if j<i or k%3:
                break
            q = 1
            while k%(3*q)==0:
                q *= 3
            n = min(len(h),j+q)
            h = h[:n].copy()
            h[j:] = (h[j:]-x*y*e[i:i+n-j])%3
            key.append((k,n,head(h)))
    return tuple(key)


def groups(rows,m,sign):
    by = defaultdict(list)
    for w,(x,s,d,c,e,h) in rows.items():
        for v in (1,sign) if sign<0 else (1,):
            a,b = e.copy(),h.copy()
            a[1::2] = a[1::2]*v%3
            b[1::2] = b[1::2]*v%3
            key = filtration(a,b,m)
            by[x,s,key[:2]].append((w,v,d,c,key))
    for key,items in by.items():
        for (w,u,d,c,k),(z,v,f,g,l) in combinations(items,2):
            if u==1 and v==sign and (d,c)!=(f,g):
                yield w,z,d!=f,k,l


def load(path):
    with np.load(path) as f:
        return {w:(*map(int,p[:4]),*np.split(p[4:].astype(np.int32),2)) for w,p in f.items()}

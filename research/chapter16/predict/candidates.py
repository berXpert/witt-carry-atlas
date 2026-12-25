"""Prefix-only forecasts for two further ternary digits."""
from pathlib import Path
import sys,subprocess
from collections import Counter
from itertools import product
def neg(w):return w.translate(str.maketrans('12','21'))
def cut(j):
    return (9,21,27)[j%3]*9**(j//3)
def load(folder,n):
    prefix={}
    for i in range(1,n+1):
        with open(Path(folder)/('atlas'+str(i))) as f:
            for v,line in zip(product('012',repeat=i),f,strict=True):
                w=''.join(v)
                if i<=3 or w.startswith(('122','211')):
                    prefix[w]=tuple(map(int,line.split()))
    return prefix
def bound(t,w,j):
    terms=[cut(len(w)+j),3**(len(w)+j+1)]
    for i,b in enumerate(w):
        k=len(w)-i-1+j
        terms.append((cut(k) if b!='0' else 3**(k+1))*(t[w[:i]][0] if i else 1))
    return min(terms)
def predict(folder,n,exe):
    t=load(folder,n)
    jobs=[]
    for w,(d,e,p,m) in t.items():
        if len(w)!=n or e<2*d:continue
        L=min(8*d,bound(t,w,0)+3*d,bound(t,w,1))
        if L>6*d:jobs.append(f'{w} {d} {L}\n')
    j={}
    for line in subprocess.check_output([exe],input=''.join(jobs),text=True).splitlines():
        w,s,k,l=line.split()
        j[w]=tuple(map(int,(s,k,l)))
    alerts={}
    for w,(s,k,l) in j.items():
        if w.startswith('122') and neg(w) in j:
            r,h,u=j[neg(w)]
            if t[w[:-2]][0]!=t[neg(w[:-2])][0] or s!=3-r or (k!=h and min(k,h)<min(l,u)):
                alerts[w]='jet'
    return alerts,j,t
if __name__=='__main__':
    for n in range(5,int(sys.argv[3])+1):
        a,j,t=predict(sys.argv[1],n,sys.argv[2])
        print(n,len(j),len(a),sorted(a),flush=True)

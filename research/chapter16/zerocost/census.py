"""Binary labels encoded as basis vectors, with full ternary input unless specified."""
from array import array
from collections import Counter
from itertools import product
from math import prod,log2
from pathlib import Path
import sys


def rank(rows):
    basis={}
    for r in rows:
        h=dict.fromkeys(r,1)
        while h:
            i=min(h)
            c=h[i]
            if i not in basis:
                basis[i]={k:v*c%3 for k,v in h.items()}
                break
            for k,v in basis[i].items():
                x=(h.get(k,0)-c*v)%3
                if x:
                    h[k]=x
                else:
                    h.pop(k,None)
    return len(basis)


def cuts(yes,n,alphabet='012'):
    result=[]
    for j in range(1,n+1):
        rows={}
        for w in yes:
            rows.setdefault(w[:j],set()).add(w[j:])
        if len(rows)<len(alphabet)**j:
            rows[None]=set()
        result.append(rank({'!',*r} for r in rows.values()))
    return result


def show(n,tag,yes,alphabet='012'):
    r=cuts(yes,n,alphabet)
    print(n,tag,len(yes),*r,'|',f'{log2(prod(r)):.5f}',flush=True)
    return r


def census(folder):
    earlier=set()
    for n in range(1,14):
        with (folder/f'atlas{n}').open() as file:
            a=array('I',(int(x) for row in file for x in row.split()))
        assert len(a)==4*3**n
        failed=set()
        for i,letters in enumerate(product('012',repeat=n)):
            p,q=a[4*i+2:4*i+4]
            if p==q:continue
            w=''.join(letters)
            v=w.translate(str.maketrans('12','21'))
            j=int(v,3)
            x,y=a[4*j+2:4*j+4]
            if (p,q)!=(y,x):
                failed.update((w,v))
        if n==12:
            support={'1222'+u+'1120'+v+'0'+s for u,v,s in product('12','012','12')}
            assert failed==support|{w.translate(str.maketrans('12','21')) for w in support}
        if not failed:
            continue
        first={w for w in failed if all(w[:j] not in earlier for j in range(n))}
        earlier.update(failed)
        for tag,ws in [('here',failed),('first',first)]:
            show(n,tag,ws)
            show(n,tag+'-zero', {w for w in ws if '0' in w})
            show(n,tag+'-unit', {w for w in ws if '0' not in w},'12')
        print('zero counts',sorted(Counter(w.count('0') for w in failed).items()))
        print('first zero counts',sorted(Counter(w.count('0') for w in first).items()))
        for j in range(n):
            words={w[:j]+w[j+1:] for w in failed if w[j]=='0'}
            if words:show(n-1,'fixed-'+str(j+1),words)


if __name__=='__main__':
    census(Path(sys.argv[1]))

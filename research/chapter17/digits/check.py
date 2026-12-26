"""Run with the Chapter 17 replay directory as argument, using Python and NumPy."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys
import numpy as np

CORE = set('111211 111212 121121 212212 222121 222122'.split())
OTHER = {
    '120122': '112121 211212',
    '120211': '122121 221211 222111',
    '120212': '121122 122121 221211',
    '210121': '112122 211212',
    '210122': '112121 112122 211212 212211 212212 221212',
    '210211': '112121 121121 121122 122121 122212 211121 211211 221121 221211 221212',
}


def vulnerable(w):
    """Twelve ternary digits. No polynomial coefficients or training data accessed."""
    if len(w)!=12 or w[:3] not in ('120','210') or set(w[3:])-set('12'):
        return False
    if w[3]!=w[4]:
        return w[6:] in OTHER.get(w[:6],'').split()
    return (w[6:] in CORE
            or (w.startswith('21011') and w[6:] in ('211122','211211'))
            or (w.startswith('21022') and w[6:]=='122111'))


def family_census(path, cutoff):
    # Count differing bytes by OR-ing the low two bits of the XOR.
    # The rows store ASCII 0,1,2, so these bits suffice.
    codes = [[],[]]
    mask = int.from_bytes(bytes([1])*(cutoff-1),'little')
    for line in path.read_bytes().splitlines():
        w,p,q,s=line.split()
        assert len(s)>=cutoff-1 and set(s)<=set(b'012')
        codes[p!=q].append((w.decode(),int.from_bytes(s[:cutoff-1],'little')))
    endpoints=set()
    hist=Counter()
    for u,a in codes[0]:
        for v,b in codes[1]:
            x=a^b
            d=((x | (x>>1)) & mask).bit_count()
            if d<=3:
                hist[d]+=1
                endpoints.update((u,v))
    print('distances', *(hist[d] for d in (1,2,3)))
    return endpoints


def closure(X,positive,degree):
    # Each row is the square-free monomial evaluation vector at one word.
    M=np.stack([X[:,t].prod(1)%3 for d in range(degree+1)
                for t in combinations(range(X.shape[1]),d)],axis=1).astype('int16')
    a=M[positive]
    pivots=[]
    for j in range(M.shape[1]):
        r=len(pivots)
        above=np.flatnonzero(a[r:,j])
        if not len(above):
            continue
        k=r+above[0]
        a[[r,k]]=a[[k,r]]
        a[r]=a[r]*a[r,j]%3
        b=a[:,j].copy()
        b[r]=0
        a=(a-b[:,None]*a[r])%3
        pivots.append(j)
    r=len(pivots)
    # Chunk to bound memory. The exact integer dot products are at most 4*140.
    hit=np.concatenate([((m[:,pivots]@a[:r])%3==m).all(1)
                        for m in np.array_split(M,16)])
    assert hit[positive].all()
    return r,hit


if __name__=='__main__':
    root=Path(sys.argv[1])
    census={w for line in (root/'witnesses.tsv').read_text().splitlines()[1:]
            for w in line.split()[:2]}
    predictions={w for digits in product('012',repeat=12)
                 if vulnerable(w:=''.join(digits))}
    assert predictions==census and len(predictions)==80
    print('twelve digits all words',3**12,'predicted',len(predictions),'errors',0)
    print('equal at positions 4 and 5',sum(w[3]==w[4] for w in predictions))
    for n,cutoff in ((10,328),(12,990),(14,2970)):
        print('length',n,'cutoff',cutoff)
        E=family_census(root/f'f{n}',cutoff)
        if n==12:
            assert E==predictions
        words=[p+''.join(t) for p in ('120','210') for t in product('12',repeat=n-3)]
        X=np.array([list(map(int,w[0]+w[3:])) for w in words])
        positive=np.array([w in E for w in words])
        assert positive.sum()==len(E)
        print('endpoints',len(E))
        for degree in range(1,5):
            r,hit=closure(X,positive,degree)
            errors=np.flatnonzero(hit & ~positive)
            print('degree rank accepted first-extra',degree,r,int(hit.sum()),
                  words[errors[0]] if len(errors) else '-')
            if not len(errors):
                break
        if n>=12:
            select={w for w in words if w[-6:] in CORE
                    and (int(w[3])-sum(map(int,w[4:-6:2])))%3==0}
            print('residue core, hits, first false positive',len(select),
                  len(select&E),min(select-E,default='-'))
    # A short certificate ruling out all systems of quadratic equations.
    lhs='120211121122'
    plus='120211221211 120212121122 210111111211 210111211122 210111211211'.split()
    minus='120212221211 210112111211 210112211122 210112211211'.split()
    assert lhs not in census and set(plus+minus)<=census
    def moment(w):
        v=np.array([1]+list(map(int,w[0]+w[3:])))
        return np.outer(v,v)
    assert not ((moment(lhs)-sum(map(moment,plus))+sum(map(moment,minus)))%3).any()

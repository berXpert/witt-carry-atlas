"""Sharp precision, adaptive individual probes and linear coding."""
import src
from child import parse,q12,q256
from rows import np, silent, extend, Counter
from collections import defaultdict


def basis(E):
    # Solve E L = I over F_3 by pivot columns, zero elsewhere.
    n=len(E)
    work=np.hstack((E,np.eye(n,dtype=np.int16)))
    pivots=[]
    for j in range(E.shape[1]):
        k=len(pivots)
        indices=np.flatnonzero(work[k:,j])
        if not len(indices):
            continue
        pivots.append(j)
        t=k+indices[0]
        work[[k,t]]=work[[t,k]]
        work[k]=work[k]*work[k,j]%3
        idx=np.flatnonzero(work[:,j])
        idx=idx[idx!=k]
        work[idx]=(work[idx]-work[idx,j,None]*work[k])%3
    assert len(pivots)==n
    L=np.zeros((E.shape[1],n),dtype=np.int16)
    L[pivots]=work[:,-n:]
    assert np.array_equal(E@L%3,np.eye(n))
    return L


def tree(A,labels,budget):
    # A leaf is the (word, q256) class encoded as 300*word + q256.
    count=len(set(labels))
    if count==1:
        return int(labels[0])
    if count>3**budget:
        return None
    one=(A==1).sum(axis=0)
    two=(A==2).sum(axis=0)
    score=np.maximum(np.maximum(one,two),len(A)-one-two)
    for j in np.argsort(score,kind='stable'):
        if score[j]==len(A) or score[j]>3**(budget-1)+len(A)-count:
            break
        children={}
        for d in range(3):
            mask=A[:,j]==d
            if mask.any():
                branch=tree(A[mask],labels[mask],budget-1)
                if branch is None:
                    break
                children[d]=branch
        else:
            return int(j),children
    return None


def ask(node,row):
    depth=0
    while type(node)!=int:
        j,children=node
        node=children[int(row[j])]
        depth+=1
    return node,depth


def verify(E):
    # Orientations in D6 merge complementary suffixes for q12 >= 3.
    for keep_sign in (True,False):
        groups=defaultdict(list)
        for z in range(258):
            for w in range(4):
                k=q12(z)
                parent=(w if keep_sign or k<3 else min(w,3-w),k)
                groups[parent].append((z,w))
        max_states=max(len({(w,q256(z)) for z,w in g}) for g in groups.values())
        assert max_states==(242 if keep_sign else 484)
        depth=0
        for rows in groups.values():
            labels=np.array([300*w+q256(z) for z,w in rows])
            X=np.array([E[z,w,:1305] for z,w in rows])
            node=tree(X,labels,6)
            assert node is not None
            for row,label in zip(X,labels):
                answer,n=ask(node,row)
                assert answer==label
                depth=max(depth,n)
        assert depth==6
        print('labels',keep_sign,'parents',len(groups),'largest fiber',max_states,'queries',depth)
    ids=[z for z in range(14,258) if q256(z)==z]
    for w in range(4):
        X=E[ids,w]
        print('word',w,'best largest branch',
              *(min(max(np.bincount(col)) for col in X[:,:n].T) for n in (1305,1458)))
        if w==0:
            assert all(max(np.bincount(col))>81 for col in X.T)
        # Five forms per known suffix. Use the rank of q256 modulo 243.
        R=sorted({q256(z) for z in range(258)})
        code=np.array([R.index(q256(z))%243 for z in range(258)])
        Y=code[:,None]//(3**np.arange(5))%3
        L=basis(E[:258,w,:1305])
        forms=(L@Y)%3
        assert np.array_equal(E[:258,w,:1305]@forms%3,Y)
        lookup={}
        for z in range(258):
            assert lookup.setdefault((q12(z),code[z]),q256(z))==q256(z)
        assert np.all(E[3:,w,785]==(2 if w<2 else 0))
        print('rank',len(L.T),'support',np.count_nonzero(forms.any(axis=1)))


def main(path):
    words=silent(13)
    E=np.empty((968,4,1458),dtype=np.int16)
    with open(path) as f:
        for k in range(968*4):
            z,w,A,B=parse(next(f))
            assert (z,w)==(k//4,words[k%4])
            a,b=extend(A,B,243,w[-2:],1458)
            e=(int(a[0])*b-np.convolve(a,a)[:1458])%3
            e[::3]=0
            E[z,k%4]=e
            if z==256 and k%4==0:
                u,v=a,b
            if z==257 and k%4==0:
                assert np.array_equal(v,b)
                assert np.flatnonzero(a!=u)[0]==1304
                assert np.flatnonzero(E[256,0]!=e)[0]==1304
                for row,j in ((u,782),(v,1268)):
                    assert np.flatnonzero(row*(np.arange(1458)%3))[0]==j
                assert np.flatnonzero(u[1:])[0]+1==648
        assert f.read().strip()=='fixed 967'
    assert np.all(E[257:,:,:1305]==E[257,:,:1305])
    print('sharp relative degree 1304 for 256 and 257 zeros')
    verify(E)


if __name__=='__main__':
    main(src.sys.argv[1])

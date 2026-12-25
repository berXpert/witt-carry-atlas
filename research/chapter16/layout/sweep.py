"""Score every ordered split. The two orientations share colocated ranks."""
from layout import *


def sweep(t, worker, workers):
    n=t.shape[1]
    for mask in range(1,2**n-1,2):
        if mask//2%workers != worker:
            continue
        left=[i for i in range(n) if mask>>i&1]
        right=[i for i in range(n) if not (mask>>i&1)]
        R,S,T=profiles(t,left,right)
        for A,B in ((left,right),(right,left)):
            if A is right:
                u=np.column_stack((np.ones(len(t),dtype=np.uint8),t[:,A]))
                v=np.column_stack((np.ones(len(t),dtype=np.uint8),t[:,B]))
                z=u[:,:,None]*v[:,None,:]%3
                T=[]
                for j in range(n+1):
                    a=3**j
                    m=z.reshape(a,-1,len(A)+1,len(B)+1)
                    T.append(rank(m.transpose(0,2,1,3).reshape(a*(len(A)+1),-1)))
            c=choices((R,S,T))
            one=min((v,l) for (l,r),v in c.items() if l==r)
            two=min((v,l,r) for (l,r),v in c.items() if l<r)
            print(label(A),c[n+1,n+1],c[0,0],c[0,n+1],*one,*two,flush=True)


if __name__=='__main__':
    sweep(table(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))

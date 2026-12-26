"""Extra readings that leave all numeric right-output ranks unchanged."""
from atlas_wire import responses,balanced,space,insert,np,Counter,Path
import sys

def components(A,D):
    # Reduce the transposed evaluation table. Each row supplies a
    # direction supported inside a single connected component.
    M=A[D].T.astype(np.int16)
    groups=[{d} for d in D]
    k=0
    for j in range(len(D)):
        candidates=np.flatnonzero(M[k:,j])
        if not len(candidates):continue
        i=k+candidates[0]
        M[[k,i]]=M[[i,k]]
        M[k]=M[k]*M[k,j]%3
        a=M[:,j].copy()
        a[k]=0
        M=(M-a[:,None]*M[k])%3
        k+=1
    for r in M[:k]:
        joined=set().union(*(groups[j] for j in np.flatnonzero(r)))
        for j,d in enumerate(D):
            if d in joined:groups[j]=joined
    return sorted(set(map(tuple,map(sorted,groups))))

def check(n,path):
    A=responses(n)
    D=balanced(A)
    data=np.loadtxt(path/f'sets-{n}.csv.gz',delimiter=',',skiprows=1,dtype=np.int32)
    S=data[:,:n]
    scores=data[:,n:].prod(axis=1)
    extra=np.zeros(len(S),dtype=int)
    columns={d:next(iter(space(A[d],n).values())) for d in D}
    for group in components(A,D):
        if len(group)==1:continue
        rows=np.where(np.isin(S,group),S,-1)
        keys,index=np.unique(np.sort(rows,axis=1),axis=0,return_inverse=True)
        values=[]
        for key in keys:
            B={}
            for d in key:
                if d!=-1:insert(B,*columns[d])
            values.append(sum(len(B)==added(B,columns[d]) for d in group if d not in key))
        extra+=np.array(values)[index.ravel()]
    opt=scores==scores.min()
    print(n,'all',sorted(Counter(extra.tolist()).items()),'optimal',sorted(Counter(extra[opt].tolist()).items()),'example',S[np.argmax(extra)].tolist(),flush=True)

def added(B,pair):
    C=B.copy()
    insert(C,*pair)
    return len(C)

if __name__=='__main__':
    for n in range(2,8):check(n,Path(sys.argv[1]))

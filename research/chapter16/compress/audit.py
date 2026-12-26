from pathlib import Path
from itertools import combinations,permutations
from math import prod,log2
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'matched'))
from baseline import np,packed,responses,reduce

def table(p,m):
    return np.array([list(r[:-1]) for r in packed(m)],dtype=np.int16) if p==2 else responses(m).T.astype(np.int16)

def slices(W,p,m,I):
    J=[j for j in range(m) if j not in I]
    A=W.T.reshape((-1,)+(p,)*m)
    return A.transpose([0]+[j+1 for j in J]+[i+1 for i in I]).reshape(len(W.T),-1,p**len(I))

def thresholds(W,p,m,I):
    Y=slices(W,p,m,I)
    N=Y.shape[2]
    B={}
    out=np.full(len(Y),-1)
    for end,block in enumerate(Y):
        for v in block:
            x=v.copy()
            left=end
            while x.any():
                j=int(np.argmax(x!=0))
                x=x*x[j]%p
                if j not in B:
                    B[j]=(left,x)
                    break
                if B[j][0]<left:B[j],(left,x)=(left,x),B[j]
                x=(x-B[j][1])%p
            if len(B)==N and min(z[0] for z in B.values())==end:break
        if len(B)==N:out[end]=min(z[0] for z in B.values())
    return out

def words(W):
    i,j=np.triu_indices(len(W),1)
    last=np.full(len(i),-1)
    result=[]
    for d,x in enumerate(W.T):
        last[x[i]!=x[j]]=d
        result.append(last.min())
    return np.array(result)

def info(a,b):
    end=next(i for i,v in enumerate(a) if v>=b)
    w,t,e=min((i-v+1,v,i) for i,v in enumerate(a) if v>=0)
    return int(end-b+1),int(w),int(t),int(e)

def compute(p,m):
    W=table(p,m)
    b=p-1
    whole=thresholds(W,p,m,list(range(m)))
    word=words(W)
    n=(m+1)//2
    cuts={tuple(I):thresholds(W,p,m,list(I)) for I in combinations(range(m),n)}
    winner=[]
    for Q in permutations(range(1,m)):
        if Q[0]>Q[-1]:continue
        P=(0,)+Q
        K=[tuple(sorted((P+P)[j:j+n])) for j in range(m)]
        a=np.min([cuts[k] for k in K],axis=0)
        winner.append((info(a,b),info(np.minimum(a,word),b),''.join(str(i+1) for i in P)))
    print(p,m,'full',info(whole,b),'words',info(word,b),'natural',winner[0],'best',min(winner),'min width',min((x[1],x[2],s) for x,y,s in winner),flush=True)
    print('cuts',[(k,info(c,b)[0]) for k,c in cuts.items()],flush=True)
if __name__=='__main__':
    for p in [2,3]:
        for m in range(3,6):compute(p,m)

from inputs import *
from collections import Counter
def differences(E,labeled):
    records=[]
    from collections import defaultdict
    bins=defaultdict(list)
    for z in range(258):
        for w in range(4):
            k=q12(z),w if labeled or q12(z)<3 else min(w,3-w)
            bins[k].append((w*300+q256(z),E[z,w]))
    for group in bins.values():
        D=np.array([a for k,a in group])
        keys=np.array([k for k,a in group])
        for j in range(1,len(D)):
            records.append((D[j]-D[:j][keys[:j]!=keys[j]])%3)
    return np.concatenate(records)
def search(V,cols,n):
    M=V!=0
    M=M[np.argsort(M.sum(axis=1),kind='stable')]
    bits=[int.from_bytes(r.tobytes(),'little') for r in np.packbits(M.T,axis=1,bitorder='little')]

    answers=set()
    def visit(U,left,p):

        if not U:
            answers.add(tuple(sorted(p)))
            return True
        if not left:return
        k=(U&-U).bit_length()-1
        if left==1:
            options=M[k].copy()
            while options.any():
                j=int(np.argmax(options))
                missed=U&~bits[j]
                if not missed:
                    answers.add(tuple(sorted(p+(int(cols[j]),))))
                    options[j]=False
                else:
                    options &= M[(missed&-missed).bit_length()-1]
            return
        for j in np.flatnonzero(M[k])[::-1]:
            visit(U&~bits[j],left-1,p+(int(cols[j]),))
    visit((1<<len(M))-1,n,())

    return answers

def verify(E,driver):
    import subprocess
    weights=np.loadtxt(Path(__file__).with_name('six.txt'),dtype=int)
    assert weights.shape==(1305,) and np.all((0<=weights)&(weights<729))
    L=weights[:,None]//3**np.arange(6)%3
    code=E.astype(np.int32)@L%3@3**np.arange(6)
    lookup={}
    for z in range(968):
        for w in range(4):
            k=q12(z),w if q12(z)<3 else min(w,3-w),code[z,w]
            assert lookup.setdefault(k,(w,q256(z)))==(w,q256(z))
    print('six fixed forms, support',np.count_nonzero(weights),'keys',len(lookup))
    assert np.all(E[257:]==E[257])
    E=E[:258].astype(np.int8)
    cols=np.flatnonzero((E!=E[-1,0]).any(axis=(0,1)))
    for labeled in (True,False):
        V=differences(E[:,:,cols],labeled)
        assert not search(V,cols,8)
        S=sorted(search(V,cols,9))
        assert len(S)==(4429 if labeled else 17)
        print('labeled',labeled,'pairs',len(V),'nine sets',len(S),'first',S[0])
        if labeled:
            inp=[str(len(S))]+[' '.join(map(str,s)) for s in S]
            inp+=[''.join(map(str,v.tolist())) for v in E.reshape(-1,1305)]
            print(subprocess.check_output([driver],input='\n'.join(inp).encode()).decode().strip())
        else:
            idx={int(x):j for j,x in enumerate(cols)}
            for support in S:
                D=V[:,[idx[j] for j in support]]
                powers=3**np.arange(9)
                used=np.zeros(3**9,dtype=bool)
                used[D@powers]=True
                used[(2*D%3)@powers]=True
                assert not used[0] and used[1:].all()

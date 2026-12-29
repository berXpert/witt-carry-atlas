"""Independent small row check. No seventeen-unit jets required."""
import sys
from types import FunctionType
sys.path.insert(0,'../orbit5')
from rows import sparse,root,run_path,extend,np

words=['12211211111121222','12211211112121222',
       '21122122222212111','21122122221212111']
step,read,state=run_path(str(root/'decoder/deep.py'))['machine'](52)

def verify(w,z,state):
    t=int(w[0])
    for j,ch in enumerate(w[:5],1):
        state=step(state)[int(ch)]
        if j in (3,5):
            a=np.array(read(state),dtype=np.int32)
            b=(np.array(read(step(state)[0]),dtype=np.int32)-a)%3
            if j==3:
                u,v=int(a[11]),int(b[17])
    assert u==t*(1+(z==0))%3 and v==(2+2*t)%3
    assert a[29]==(u+v)%3==(2+t*(z==0))%3 and b[47]==0
    assert sparse['quiet'](*sparse['slots'](w))
    # Supply the actual five-unit input to the six-pair pullback.
    project=sparse['project']
    def short(p):
        assert p==w[:5]
        return a[27:33].tolist(),b[45:51].tolist()
    project=FunctionType(project.__code__,dict(project.__globals__,short=short))
    x,s=sparse['slots'](w)[0][0],sparse['slots'](w)[1][0]
    U,V={0:-x,1:s},{0:s,1:x}
    for j in range(15,4,-2):
        p,q=map(int,w[j:j+2])
        z1=sparse['slots'](w[:j+2])[1][0]
        U,V=sparse['row_back'](U,V,p,q,z1,x)
    assert U=={k:t*c%3 for k,c in enumerate((1,2,2,1),4)}
    assert V=={k:t*c%3 for k,c in enumerate((2,1,1,2),4)}
    I,D,C=project(w)
    assert not any(k<243 for k in D) and D[243]==(-t*int(w[10]))%3
    assert {k:x for k,x in I.items() if k<=162}==({162:t*int(a[29])%3} if a[29] else {})
    if not a[29]:
        assert not any(k<=243 for k in I)
    hit=min(C)
    assert hit==(243 if not a[29] else 162)
    # Three low precision transfers and the review8 constants.
    a,b=a[18:35],b[36:]
    for scale,j,length,h in [(9,5,35,34),(27,7,89,88),(81,9,251,250)]:
        a,b=extend(a,b,scale,w[j:j+2],length)
        assert next(k for k,c in enumerate(a) if k%3 and c)==h
    m,n,P,Q,p,q=map(int,w[11:])
    A,B=sparse['slots'](w[:13])
    x,a1=A[:2]
    y,b1=B[:2]
    c=(y-P)%3
    assert c==(-Q)%3 and (c-p)*q%3==1
    gamma=P*Q*(x*(b1+P*x*a1)+c*a1)
    lam=m*x*(1+n*y)
    mu=n*y*m*x
    assert (gamma*lam+Q*c*mu)%3
    return hit,C[hit]

for z in range(100):
    ans=[verify(w,z,state) for w in words]
    if z<2:
        print('zeros',z,'hits',ans)
    nxt=step(state)[0]
    if state==nxt:
        assert z==21
        print('fixed state',z,'through degree 52')
        break
    state=nxt
else:
    raise AssertionError('missing fixed point')

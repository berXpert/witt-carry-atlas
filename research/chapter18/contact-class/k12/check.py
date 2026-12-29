from layer import jets,error
from boundary import *
from sparse import rows,depth
import contact25


def check(R,D):
    residual=Counter()
    exceptions=[]
    controls=Counter()
    for i,p in enumerate(words(9)):
        data=prepare(R,p,i)[3]
        J=jets(R,p,i)
        for z in (0,1):
            if data[z][1]:
                continue
            V=set(J[1:] if z else J[:1])
            assert len({a[:2] for a in V})==1
            residual[z,len(V)]+=1
            if len(V)>1:
                first=next(j for j in range(55) if len({v[j] for _,_,v in V})>1)
                assert first==35 and all(v[28] for _,_,v in V)
                exceptions.append(p)
        x,s,den,_,_=prepare(R,p,i)
        for z in (0,1):
            old=save(*inputs(R,p,z))
            h,l,V=J[z]
            for t,ans in table()['smallStates'][old][1].items():
                g,rem=div(pull(x,t,s)[1],den)
                k=next(j for j,y in enumerate(g) if y)
                d=3**k
                if ans[0]<=27*d:
                    continue
                corr=error(p,t,k,h,l)
                for a in range(27,55):
                    corr[d*a]=(corr.get(d*a,0)+g[k]*V[a])%3
                r=min((u for u,v in corr.items() if v),default=None)
                assert ans==[r,corr[r]] if r is not None else ans[0]>54*d
                controls[r is not None]+=1
            key=contact25.save(*inputs(R,p,z))
            for t in ('11'*8,'12'*8,p[:8]*2):
                a,b=slots(p+t)
                u=contact25.decode(key,t)
                if not b[0]:
                    assert u=='nontie'
                else:
                    c=rows(a,b)[0]
                    j=depth(c)
                    if j is not None:
                        assert (u[0]*531441,u[1])==(-3**(12-j),c[j])
    print('23-unit layer',sorted(controls.items()))
    print('residual jets',sorted(residual.items()),exceptions)
    for w,v in D.items():
        for z in (0,1):
            key=contact25.save(*inputs(R,w,z))
            u,c,j=contact25.decode(key,w[9:])
            assert [int(531441*u),c]==v[z] and 378*j==9+u
            assert contact25.decode(key,w[9:],True)==decode(save(*inputs(R,w,z)),w[9:])
    print('decoder checks',2*len(D))


if __name__=='__main__':
    check(np.fromfile(sys.argv[1],'u1').reshape(320,512,648),json.loads(Path(sys.argv[2]).read_text()))

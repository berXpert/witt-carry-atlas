from residual import *
from sparse import rows,depth
import contact27,contact25


def check(R,D):
    keys={}
    for i,p in enumerate(words(9)):
        for z in (0,1):
            A,B=inputs(R,p,z)
            key=contact27.save(A,B)
            old=contact25.save(A,B)
            assert contact27.table()['states'][key][0]==old
            keys[p,z]=key
            for t in ('11'*9,'12'*9,p*2):
                a,b=slots(p+t)
                u=contact27.decode(key,t)
                if not b[0]:
                    assert u=='nontie'
                else:
                    c=rows(a,b)[0]
                    j=depth(c)
                    if j is not None:
                        assert (u[0]*1594323,u[1])==(-3**(13-j),c[j])
    for w,v in D.items():
        for z in (0,1):
            u,c,j=contact27.decode(keys[w[:9],z],w[9:])
            assert [1594323*u,c]==v[z] and 378*j==9+u
    print('decoder checks',2*len(D))


if __name__=='__main__':
    check(np.fromfile(sys.argv[1],'u1').reshape(320,512,648),json.loads(Path(sys.argv[2]).read_text()))

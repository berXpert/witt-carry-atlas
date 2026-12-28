"""Affine gate identities over F3 for arbitrary sparse inputs."""
from forms import descend
step=descend.__globals__['step']

def read(A,B,g):
    l=A[0]
    assert B[0]==(g+1)%3
    L=[1]+[(y+g*l*x)%3 for x,y in zip(A[1:],B[1:])]
    a=[A[1]+g-1]+[A[i+1]+g*l*A[i]+L[i] for i in range(1,6)]
    v=L[1:]
    d=[a[0]]+[a[i]+v[i-1]+l*a[i-1] for i in range(1,6)]
    b=[v[i]-l*a[i] for i in range(6)]
    f=[d[0]]+[d[i]+b[i-1]-l*d[i-1] for i in range(1,6)]
    z=[b[i]+l*(d[i]+f[i]) for i in range(6)]
    T=[l*(z[i+2]-f[i+1]-l*z[i+1])-f[i] for i in range(4)]
    J=[-l*(T[i+1]+b[i]) for i in range(3)]
    D=[-l*(J[i+1]+v[i]) for i in range(2)]
    return [z[0]-l,z[1]-f[0]+1,T[0]+1,J[0]-1,D[0]+1,g*l*(-D[1]-B[1]-(g-1)*l*A[1])]

def rows(l,g,x):
    A,B=(l,*x[:6]),((g+1)%3,*x[6:])
    a,b=step(A,B,g,1)
    old=read(A,B,g)
    new=read(tuple(-u%3 for u in a),tuple(-v%3 for v in b),1)
    return old[:5]+new[:5]+[new[5]+g*old[5]-int(g==1)]

for l in (1,2):
    for g in (1,2):
        points=[[0]*12]+[[int(i==j) for i in range(12)] for j in range(12)]
        mat=list(zip(*(rows(l,g,x) for x in points)))
        for i in range(5):
            j=next(j for j,x in enumerate(mat[i]) if x%3)
            for k in range(i+1,len(mat)):
                r=mat[k][j]*mat[i][j]%3
                mat[k]=[(a-r*b)%3 for a,b in zip(mat[k],mat[i])]
        assert not any(any(row) for row in mat[5:])
        print('checked',l,g)

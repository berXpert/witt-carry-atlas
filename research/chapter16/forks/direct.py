from subprocess import check_output
from sys import argv
from itertools import product

def digit(x):
    return str(x%3)

def read(w,cap):
    v=check_output([argv[1],w,str(cap)],text=True).splitlines()[-1]
    assert v.split()[0]==w
    return tuple(map(int,v.split()[1:]))

def neg(w):
    return w.translate(str.maketrans('12','21'))

def test(z,c,r,m,skip,fast):
    e=1
    for i in range(skip+fast):
        if i<skip:
            z+=digit(-c)+digit(c)
            m=min(3*m,16*r+m)
        else:
            z+=digit(e*c)+digit(c)
            m+=15*r
            e=-1
        r*=3
        c=-c
    return z+digit(e*c),c,r,m

def survey():
    for z,c,x,y in [('12211111',1,426,411),('12221121',-1,423,433)]:
        for k in range(4):
            for j in range(4-k):
                U=[]
                for a,b,m in [(z,c,x),(neg(z),-c,y)]:
                    w,f,r,M=test(a,b,54,m,k,j)
                    d,h,p,q=read(w,M+1)
                    assert (d,h)==(3*r,6*r)
                    assert (p,q)==((6*r,M) if f==1 else (M,6*r)),(w,f,r,M,p,q)
                    U.append(M)
                print(neg(w),k,j,d,*U,U[1]-U[0],flush=True)
def branches(z,c,r,m,e):
    for a,b in product((0,1,-1),repeat=2):
        w=z+digit(a)+digit(b)
        actual=read(w,10*r)
        if a==0:
            expected=(2*r,9*r,4*r,4*r) if b==0 else (
                4*r,8*r,9*r if b==1 else 8*r,9*r if b==-1 else 8*r)
        elif b==0:
            expected=(3*r,9*r,6*r,6*r)
        elif b==c:
            expected=(6*r,9*r,9*r,9*r)
        else:
            expected=(m if a==e*c else 7*r,9*r,9*r,9*r)
        assert actual==expected,(w,actual,expected)

if __name__=='__main__':
    survey()
    for z,c,m,M in [('12211111',1,426,411),('12221121',-1,423,433)]:
        for a,b,v in [(z,c,m),(neg(z),-c,M)]:
            branches(a,b,54,v,1)
            branches(a+digit(b)*2,-b,162,v+810,-1)
    print('72 branch checks passed')

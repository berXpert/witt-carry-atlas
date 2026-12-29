from collections import defaultdict
def add(*args):
 r=defaultdict(int)
 for c,g in args:
    for k,v in g.items():r[k]+=c*v
 return {k:v%3 for k,v in r.items() if v%3}
def m(a,b):
 r=defaultdict(int)
 for (i,j),v in a.items():
    for (p,q),w in b.items():
        if 3*(i+p)+j+q<=123:r[i+p,j+q]+=v*w
 return {k:v%3 for k,v in r.items() if v%3}
def cube(a):return {(3*i,3*j):v for (i,j),v in a.items() if 9*i+3*j<=123}
def law(b):
 x={(0,0):1}
 y={(0,1):1}
 for d,p,q in [(1,b,-b),(3,b,-b),(9,-b,-b)]:
    u=add((1,y),(-p,m(x,x)))
    y=cube(u)
    if d==1:y=add((1,y),(q,m({(2,0):1},m(u,y))))
    old=x
    x=add((1,cube(x)),(p,m({(d,0):1},m(x,cube(x)))),(-q,m({(d,0):1},m(u,u))))
    if d==1:x=add((1,x),(1,m({(2,0):1},m(cube(old),m(old,old)))))
 e=add((-b,y),(-1,m(x,x)))
 h=add((1,m(m(m(x,x),cube(x)),y)),(1,cube({(i-9,j):v for (i,j),v in e.items()})))
 print(sorted((3*i+j,i,j,v) for (i,j),v in h.items() if 3*i+j<=42))
law(1)
law(2)

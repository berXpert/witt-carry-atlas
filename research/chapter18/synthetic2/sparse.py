"""Sparse joint cost at the two sharp endpoints. All indices are absolute."""
from itertools import combinations_with_replacement, product
from joint import mixed, move

F = range(3)
signs = (1, 2)


def points():
    for s,c,u,v,a,b,h,p,q in product(signs,F,signs,(0,1),F,F,F,F,F):
        r = (v*u+a+b+s*q+c*(h-s*p))%3
        yield dict(s=s,x=(u-s*c)%3,c=c,z=-s*c%3,C=c*c%3,Z=s*c*c%3,
                   a=a,A=s*a%3,b=b,B=s*(b+c)%3,h=h,p=p,q=q,r=r,v=v)


def packed(vals):
    # Disjoint bit sets for 1 and -1.
    return tuple(int(''.join('1' if x==i else '0' for x in vals),2) for i in signs)


def add(x,y):
    a,b=x
    c,d=y
    return (a&~(c|d))|(c&~(a|b))|(b&d), (b&~(c|d))|(d&~(a|b))|(a&c)


def mul(x,y):
    a,b=x
    c,d=y
    return (a&c)|(b&d),(a&d)|(b&c)


def reduce_col(col,basis):
    while True:
        i = max(col[0].bit_length(),col[1].bit_length())
        if not i:
            return False
        if col[1].bit_length()==i:
            col=col[::-1]
        if i not in basis:
            basis[i]=col
            return True
        col=add(col,basis[i][::-1])


def ranks(cols,keys):
    basis={}
    for t in combinations_with_replacement('1'+keys,3):
        col=mul(mul(cols[t[0]],cols[t[1]]),cols[t[2]])
        reduce_col(col,basis)
    n=len(basis)
    reduce_col(cols['v'],basis)
    return n,len(basis)


def check():
    rows=list(points())
    cols={k:packed([r[k] for r in rows]) for k in rows[0]}
    cols['1']=packed([1]*len(rows))
    # Any sufficient projection includes h,p,q,r, an a slot and
    # a b slot. Overcount by admitting both a and A independently.
    from itertools import combinations
    tested=0
    for tail in combinations('xaAbBczCZ',4):
        if not set(tail).intersection('aA') or not set(tail).intersection('bB'):
            continue
        keys='shpqr'+''.join(tail)
        n,m=ranks(cols,keys)
        assert m==n+1
        print(keys,n,m)
        tested+=1
    assert tested==61
    print(tested,'projections')


def realize():
    seen=set()
    for row in points():
        # Set the step at 2 to zero. The remaining pivots are triangular.
        key=s,c,a,b,h,r=tuple(row[k] for k in "scabhr")
        if key in seen:
            continue
        seen.add(key)
        E,Y=mixed(s)
        H={378:1,402:-1,406:-1,407:-c,408:1-c*c,409:a,411:b,414:h,423:r}
        D={324:1,378:-1,405:-c,408:1,411:c,417:-a,422:-1,423:-a-b}
        for j in range(1,18):
            i=406+j
            t=0 if j==2 else (E[3*i-1134]-H.get(i,0))%3
            E,Y=move(E,Y,j,t)
        assert all(E[i-1134]==(0 if i%3 else H.get(i//3,0)%3) for i in range(1134,1270))
        assert all(Y[i-324]==s*(H.get(i,0)+D.get(i,0))%3 for i in range(324,424))
    assert len(seen)==486
    print(len(seen),'origins')


if __name__=='__main__':
    realize()
    check()

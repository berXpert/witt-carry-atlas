"""Final-reading ranks, fixed square deficits and the length-seven kernels."""
from math import log
from pathlib import Path
import sys


def rank(rows):
    pivots={}
    reduce3=bytes(i%3 for i in range(256))
    for row in rows:
        n=len(row)
        while (t:=row.lstrip(b'\0')):
            j=n-len(t)
            x=int.from_bytes(row,'little')
            if j not in pivots:
                pivots[j]=(x,t[0])
                break
            y,c=pivots[j]
            # Add one or two times the pivot row. Before reduction
            # each byte is at most 6, so no cross-byte carry occurs.
            row=(x+(2 if c==t[0] else 1)*y).to_bytes(n,'little').translate(reduce3)
    return len(pivots)


def determinant(rows):
    m=list(map(list,rows))
    n=len(m)
    sign=prev=1
    for j in range(n-1):
        h=next((i for i in range(j,n) if m[i][j]),None)
        if h is None:return 0
        if h!=j:
            m[j],m[h]=m[h],m[j]
            sign=-sign
        x=m[j][j]
        for i in range(j+1,n):
            y=m[i][j]
            for k in range(j+1,n):
                m[i][k],r=divmod(m[i][k]*x-y*m[j][k],prev)
                assert r==0
        prev=x
    return sign*m[-1][-1]


def check(n):
    t=Path(sys.argv[1]+str(n)).read_bytes().splitlines()
    assert len(t)==3**n and all(len(row)==n for row in t)
    last=bytes(row[-1]-48 for row in t)
    assert max(last)<=2
    assert all(x==(last[i-i%3]-i%3)%3 for i,x in enumerate(last))
    N=n-1
    a=N//2
    b=N-a
    q=3**a
    g=last[::3]
    square=[g[i:i+q] for i in range(0,len(g),3**b)]
    c=q-rank(square)
    det=determinant(square)
    assert det
    val=0
    while det%3==0:
        val+=1
        det//=3
    assert c<=val
    if n==7:
        u=bytes(map(int,'200112212200221112101021111'))
        v=bytes(map(int,'120111020010221222121200121'))
        assert c==1 and sum(u)%3==0
        for i in range(q):
            assert sum(u[j]*square[j][i] for j in range(q))%3==0
            assert sum(v[j]*square[i][j] for j in range(q))%3==0
    ranks=[]
    for j in range(1,n+1):
        width=3**(n-j)
        s=rank(last[k:k+width] for k in range(0,len(last),width))
        if j<=a:
            assert 0<=3**j-s<=c//3**(a-j)
        if b<=j<=N:
            assert 0<=3**(N-j)+1-s<=(c+1)//3**(j-b)
        ranks.append(s)
    assert ranks[-1]==1
    loss=sum(log(min(3**j,1+3**(N-j))/s,3) for j,s in enumerate(ranks[:-1],1))
    assert all(s==min(3**j,1+3**(N-j))-int((n,j)==(7,3))
               for j,s in enumerate(ranks[:-1],1))
    print(n,q,c,val,det%3,'|',*ranks,'|',f'{loss:.8f}')


if __name__=='__main__':
    for n in range(3,11):
        check(n)

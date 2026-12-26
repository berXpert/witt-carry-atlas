"""Rank the augmented last two pivots across the adjacent binary cuts."""
from concurrent.futures import ThreadPoolExecutor
from math import prod
from pathlib import Path
from subprocess import check_output
import sys


def rank(rows):
    basis={}
    for r in rows:
        while r:
            j=r.bit_length()
            if j not in basis:
                basis[j]=r
                break
            r^=basis[j]
    return len(basis)


def cut(t,j,k):
    # For each prefix, one constant row and k suffix rows packed separately.
    q=2**(len(t[0])-j)
    one=(1<<q)-1
    groups=[[one]+[int(''.join(z[i] for z in t[h:h+q]),2) for i in range(-k,0)]
            for h in range(0,len(t),q)]
    R=rank(sum(x<<(i*q) for i,x in enumerate(g)) for g in groups)
    S=rank(x for g in groups for x in g)
    return R,S


def score(m,t):
    assert len(t)==len(set(t))==2**m and all(len(r)==m for r in t)
    for i in range(m):
        block=2**(m-i-1)
        assert all(int(w[i])==int(t[(j//(2*block))*2*block][i])^((j//block)%2)
                   for j,w in enumerate(t))
    s=(m+1)//2
    left,right=2**(s-1),1+2**(m-1-s)
    a,b=cut(t,s-1,2)
    c,d=cut(t,s,2)
    assert a==left<b and d==right
    assert c>right or (m==4 and cut(t,s,m)[0]==4)
    assert cut(t,s,1)[1]==right
    P=prod(2**j for j in range(s))*prod(1+2**j for j in range(m-s))
    degree=2**m-2**(s+1)-(m-s-1)
    print(m,s,cut(t,s-1,1)[0],a,b,c,d,P,P//right*(right+1),degree,flush=True)


if __name__=='__main__':
    for m in range(4,1+int(sys.argv[2])):
        if sys.argv[1]=='--cached':
            table=[x for p in sorted(Path(sys.argv[3]).glob(f'bp{m}-*'))
                   for x in p.read_text().splitlines()]
        else:
            with ThreadPoolExecutor(max_workers=8) as pool:
                chunks=pool.map(lambda k:check_output([sys.argv[1],str(m),f'{k:03b}']),range(8))
                table=b''.join(chunks).decode().splitlines()
        score(m,table)

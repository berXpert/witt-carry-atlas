"""Exact certificate for endlessly repeated address words. Python 3."""
from collections import Counter
import csv
from pathlib import Path

def history(a,N=81):
    return '1'+'2211'*(N-a)+'2112'*a

def period(a,k,N=81,require_nonzero=True):
    """Two disjoint bit planes for coefficients one and two below degree k."""
    mask=(1<<k)-1
    def add(x,y):
        a,b=x
        c,d=y
        r=mask^(a|b)
        s=mask^(c|d)
        return (a&s)|(r&c)|(b&d),(b&s)|(r&d)|(a&c)
    def mul(x,u):
        return ((0,0),x,x[::-1])[u%3]
    h=history(a,N)
    block=h[1:]+h+'1'
    start=((1,0),(0,0),1)
    x,y,b=start
    ties=Counter()
    missed=[]
    for index in range(3**9):
        if index and (x,y,b)==start:
            return index,ties,missed
        for j in range(0,len(block),2):
            u,c=int(block[j]),int(block[j+1])
            if u==b:
                v=y[0]|y[1]
                if not v:
                    if require_nonzero:return None
                    missed.append((index,j))
                else:ties[(v&-v).bit_length()-1]+=1
            b=(b-u)%3
            f=tuple((v<<1)&mask for v in add(mul(x,u-c*b*b),mul(y,c*b)))
            x,y=add(x,f),add(y,mul(f,b))
    raise RuntimeError('period not found')

if __name__=='__main__':
    with open('certified.csv','w') as out:
        writer=csv.writer(out,lineterminator="\n")
        writer.writerow(['address','precision','double_blocks','maximum_tied_index','proof'])
        p,t,h=period(0,82,require_nonzero=False)
        assert p==729 and h==[(j,324) for j in range(0,729,3)]
        writer.writerow([0,82,p,'unbounded','finite check plus matrix powers and conservation'])
        sizes=Counter()
        for a in range(1,81):
            for k in [11,28,82]:
                result=period(a,k)
                if result is not None:break
            assert result is not None
            p,t,h=result
            assert not h
            if a==35:print('35',p,t)
            writer.writerow([a,k,p,max(t),'finite cycle'])
            sizes[max(t)]+=1
        print(sizes)
        assert sizes=={4:27,5:18,6:9,10:18,28:4,29:2,81:2}

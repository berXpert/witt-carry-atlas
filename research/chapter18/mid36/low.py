"""Simultaneous degree-46 ghost seed and exact low-level enumeration."""
from itertools import product
from runpy import run_path

old=run_path('../mid35/verify.py')
Machine,walk,move,start,pairs=(old[k] for k in ('Machine','walk','move','start','pairs'))

def seeds():
    machine=Machine(46)
    zeros=machine.root
    table={}
    for n in range(19):
        for w in product((1,2),repeat=5):
            state=zeros
            for c in w:state=machine.step(state)[c]
            A=machine.lift(state[0])
            B=machine.lift(machine.step(state)[0][0])
            assert (B[46]-A[46])%3==0
            l=3-w[0]
            word=tuple(zip(w[1::2],w[2::2]))
            jet,v=old['from_seed'](l,2,word)
            assert v==(A[27]%3,(B[45]-A[45])%3)
            assert jet==(tuple(A[27-i]%3 for i in (9,3,1)),
                         tuple((B[45-i]-A[45-i])%3 for i in (9,3,1)))
            k=(l,word,min(n,1))
            assert table.setdefault(k,A[28]%3)==A[28]%3
        if n==18:assert machine.step(zeros)[0]==zeros
        zeros=machine.step(zeros)[0]
    return {(l,w):(a,table[l,w,1]) for (l,w,n),a in table.items() if n==0}

def initial(seeds,l,m):
    for (sign,word),u in seeds.items():
        if sign==l:
            jet,v=old['from_seed'](l,max(2,m),word)
            yield ((jet[0][:m+1],jet[1][:m+1]),v,u),word

def advance(state,pair,cache):
    jet,v,u=state
    l,z=jet[0][0],jet[1][0]
    p,q=pair
    if (jet,pair) not in cache:cache[jet,pair]=walk(jet,(pair,))
    a=p*l*(1+q*(z-p))
    return cache[jet,pair],move(v,l,z,p,q),tuple(a*x%3 for x in u)


def cover(seeds,l,m):
    # A nine-bit mask represents pairs of offsets over each sparse/midpoint key.
    neg=[sum(((v>>(3*i+j))&1)<<(3*(-i%3)+(-j%3))
             for i,j in product(range(3),repeat=2)) for v in range(512)]
    maps=[[int(v!=0) for v in range(512)],list(range(512)),neg]
    a={}
    for (jet,v,(x,y)),_ in initial(seeds,l,m):
        a[jet,v]=a.get((jet,v),0)|(1<<(3*x+y))
    full=3*9**(m+2)
    cache,links={},{}
    first={}
    def check(keys,n):
        if n<m or len(first)==3:return
        for (jet,v),mask in keys.items():
            if not jet[1][0] or not any(v):continue
            for j in (0,1):
                if len({(k//3 if not j else k%3) for k in range(9) if mask&(1<<k)})>1:
                    first.setdefault(j,n)
            if mask==511:first.setdefault(2,n)
    check(a,2)
    for n in range(3,51):
        b={}
        for k,mask in a.items():
            if k not in links:
                edges=[]
                for p in pairs:
                    jet,v,u=advance((*k,(1,0)),p,cache)
                    edges.append(((jet,v),maps[u[0]]))
                links[k]=edges
            for key,f in links[k]:
                b[key]=b.get(key,0)|f[mask]
        check(b,n)
        total=sum(bin(v).count('1') for v in b.values())
        if total==full:break
        before=total
        a=b
    assert total==full
    print('variation',l,m,*(first[i] for i in range(3)))
    print('coverage',l,m,'pairs',n,'previous',before,'full',full)
    return n

def prefix_table(seeds,l):
    a=dict(initial(seeds,l,0))
    cache={}
    for n in range(3,19):
        a={advance(t,p,cache):w+(p,) for t,w in a.items() for p in pairs}
    assert len(a)==243
    return {(jet[1][0],v,u):w for (jet,v,u),w in a.items()}

if __name__=='__main__':
    s=seeds()
    print('ghosts 608 five-unit starts, two initial-zero classes')
    for l in (1,2):
        for (j,v,u),w in initial(s,l,2):
            word=str(3-l)+''.join(str(c) for p in w for c in p)
            if word in ('22112','22212','11112','11212'):print(word,j,v,u)
    for m in range(4):
        for l in (1,2):cover(s,l,m)

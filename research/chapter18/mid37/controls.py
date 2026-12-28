"""Exact joint-jet coverage and last holes by midpoint masks."""
import sys
sys.path.insert(0,'../mid36')
from low import seeds, initial, walk, move, old, pairs
from array import array
from itertools import product

def pack(jet):
    X,Y=jet
    k=Y[0]
    for x,y in zip(X[1:],Y[1:]):k=9*k+3*x+y
    return k

def unpack(l,m,k):
    X,Y=[l]+[0]*m,[0]*(m+1)
    for i in range(m,0,-1):
        k,Y[i]=divmod(k,3)
        k,X[i]=divmod(k,3)
    Y[0]=k
    return tuple(X),tuple(Y)

def label(v):return 3*v[0]+v[1]
def show(v):return ''.join(map(str,v))

def cover(data,l,m):
    count=3*9**m
    neg=[sum(((u>>label((i,j)))&1)<<label((-i%3,-j%3))
             for i,j in product(range(3),repeat=2)) for u in range(512)]
    maps=[[int(u!=0) for u in range(512)],list(range(512)),neg]
    a=[0]*(9*count)
    for (jet,v,r),_ in initial(data,l,m):
        a[9*pack(jet)+label(v)]|=1<<label(r)
    move_table={}
    for z,p,q in product(range(3),(1,2),(1,2)):
        move_table[z,p,q]=[label(move(v,l,z,p,q)) for v in product(range(3),repeat=2)]
    edges=[]
    for k in range(count):
        jet=unpack(l,m,k)
        z=jet[1][0]
        assert pack(jet)==k
        for p in (1,2):
            for q in ((1,) if z==p else (1,2)):
                t=walk(jet,((p,q),))
                edges.append((k*9,pack(t)*9,maps[p*l*(1+q*(z-p))%3],move_table[z,p,q]))
    history=[]
    for n in range(3,51):
        history.append(array("H",a))
        b=[0]*len(a)
        for x,y,f,v in edges:
            for j in range(9):
                b[y+v[j]]|=f[a[x+j]]
        if all(u==511 for u in b):break
        a=b
    assert all(u==511 for u in b)
    assert sum(bin(511-u).count('1') for u in a)==1
    j=next(i for i,u in enumerate(a) if u!=511)
    X,Y=unpack(l,m,j//9)
    v=divmod(j%9,3)
    r=divmod((511-a[j]).bit_length()-1,3)
    assert b[j]&(1<<label(r))
    print('width',m,'sign',l,'full at',n,'previously missing',*(show(w) for w in (X,Y,v,r)))

    # Reconstruct one next-level witness from the earlier masks.
    state=((X,Y),v,r)
    def previous(layer,jet,v,r):
        for p,q in pairs:
            pre=old['undo'](jet,((p,q),))
            z=pre[1][0]
            for x in product(range(3),repeat=2):
                if move(x,l,z,p,q)!=v:continue
                mask=layer[9*pack(pre)+label(x)]
                a=p*l*(1+q*(z-p))
                for u in product(range(3),repeat=2):
                    if mask&(1<<label(u)) and tuple(a*t%3 for t in u)==r:
                        return (pre,x,u),(p,q)
        raise AssertionError
    suffix=[]
    for layer in reversed(history):
        state,pair=previous(layer,*state)
        suffix.append(pair)
    pre=next(w for t,w in initial(data,l,m) if t==state)
    word=pre+tuple(reversed(suffix))
    assert len(word)==n and old['from_seed'](l,m,word)==((X,Y),v)
    alpha=data[l,pre]
    z=state[0][1][0]
    for p,q in word[2:]:
        z=(z-p)%3
        alpha=tuple(p*l*(1+q*z)*t%3 for t in alpha)
    assert alpha==r
    print('word',str(3-l)+''.join(str(t) for pair in word for t in pair))

if __name__=='__main__':
    data=seeds()
    for m,l in product((3,4),(1,2)):cover(data,l,m)

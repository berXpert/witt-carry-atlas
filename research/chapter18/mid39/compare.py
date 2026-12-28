"""Geometric rotations and a separate large-anchor length calculation."""
from recursive import install,blocks,power
from functools import lru_cache
from itertools import product
from construct import seeds,prefix_table,action,expand,walk,old
install()

def geometric(data,table,r,l,v,alpha):
    m=4*3**(r-1)
    slots=[3**j+3**h for j in range(1,r+1) for h in range(j)]
    assert len(set(slots))==len(slots)==r*(r+1)//2
    e=(int(any(v)),0)
    for j in range(8):
        suffix=expand(l,0,'111'*j+'11')
        z,b,d=action(l,0,e,alpha,suffix)
        if b==v:break
    assert (z,b,d)==(l,v,alpha)
    pad=23-len(suffix)
    tail=expand(l,pad*l%3,'1'*pad)
    pre=next(w for (zz,b,d),w in table.items()
             if zz==pad*l%3 and action(l,zz,b,d,tail)==(0,e,alpha))
    start=old['from_seed'](l,m,pre+tail)[0]
    trits={}
    def build():
        raw=[]
        for j,k in product(range(1,r+1),'HK'):
            i=3**j
            h=sum(trits.get((k,i+3**a),0)*3**a for a in range(j))
            raw.append(blocks.family(k,(i,),i,h))
        return expand(l,0,''.join(raw))+suffix
    target={i:((2*i+l)%3,(i//3+l)%3) for i in slots}
    for i in slots:
        state=walk(start,build())
        # Fixed suffix may mix the two coordinates at a slot.
        # On our triple and final two p=ell pairs the constant
        # matrix is [[1,0],[2,1]].
        a=(state[0][i]-target[i][0])%3
        b=(state[1][i]-target[i][1]-2*a)%3
        trits['H',i]=a*l%3
        trits['K',i]=b*l%3
    word=pre+tail+build()
    X,w=old['from_seed'](l,m,word)
    assert len(word)==41+63*(3**(r+1)-3) and w==v
    assert all((X[0][i],X[1][i])==target[i] for i in slots)
    X0,v0=old['from_seed'](l,m,pre[:2])
    assert action(l,X0[1][0],v0,data[l,pre[:2]],word[2:])==(z,v,alpha)
    print('geometric',l,m,2*len(slots),len(word))

@lru_cache(None)
def dense_cost(k,n):
    # Degree with n ternary ones. No words or polynomial arrays allocated.
    if n==1:return 14 if k=='S' else 21
    low=n//2
    hi=n-low
    a,b={'H':'KS','K':'HS','S':'HK'}[k]
    d=(3**n-1)//2
    t=(3**low-1)//2
    return 3*3**low*dense_cost(a,hi)+power(d//t+1)*dense_cost(b,low)

def dense(n):
    lengths=[]
    h=0
    while h<n:
        b=min(n-h,2**(h//2))
        lengths.append(b)
        h+=b
    z='K' if len(lengths)%2 else 'H'
    h=lengths[0]
    d=3**(n-h)
    a=dense_cost(z,h)*d
    rot=14*power(3*((3**h-1)//2)*d)
    u,v=rot+a,rot+2*a
    for b in lengths[1:]:
        h+=b
        w=dense_cost('S',b)*3**(n-h)
        u,v=u+v+w,u+v+2*w
    print('dense digits',n,'groups',len(lengths),'floor cost/anchor',u//((3**n-1)//2))

if __name__=='__main__':
    data=seeds()
    for l in (1,2):
        geometric(data,prefix_table(data,l),3,l,(1,2) if l==1 else (0,0),(1,2))
    for n in (8,32,128,512,2048,8192):dense(n)

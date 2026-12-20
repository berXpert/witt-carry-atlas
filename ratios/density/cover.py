"""Exact covering checks, certified dimension brackets, and an interval-to-word algorithm."""
from maps import *
from decimal import Decimal as D, getcontext
import csv
getcontext().prec=50
def dec(x):return D(x.numerator)/D(x.denominator)
def slope(name,p):
    k=int(name[1])
    r=Q(2,3*2**k)
    return r if name[0]=='F' else 3*r/f(k,p)**2
def inverse(name,p):
    k=int(name[1])
    a=p if name[0]=='F' else 3/p
    return (a-Q(16,9))*Q(3*2**k,2)+Q(8,3)
def image(name,end=Y):
    start=X if name!='G1' else Q(11,6)
    return sorted([value(name,start),value(name,end)])
def root(rr):
    lo,hi=D(0),D(1)
    r=list(map(dec,rr))
    for _ in range(90):
        mid=(lo+hi)/2
        if sum(a**mid for a in r)>1:lo=mid
        else:hi=mid
    return (lo+hi)/2
def certify(rr,lower):
    # Find rational bounds numerically, then certify all comparisons by integer powers.
    v=root(rr)
    z=Q(int(v*10000)+(0 if lower else 1),10000)
    n,d=z.numerator,z.denominator
    M=10**9
    u=[int(M*dec(q)**dec(z))+(0 if lower else 1) for q in rr]
    for i,q in zip(u,rr):
        l,r=i**d*q.denominator**n,M**d*q.numerator**n
        assert l<r if lower else l>r
    assert sum(u)>M if lower else sum(u)<M
    return f'{float(z):.4f}'
bounds=[X,Q(14,9),Q(5,3),Q(31,18),Q(7,4),Q(9,5),Z,Y]
cells=list(zip(blocks,bounds,bounds[1:]))
factor=Q(2297,3528)
basepoints=[([],Q(3,2))]+[([b],value(b,Q(3,2))) for b in blocks[:-1]]
basepoints.append((['G2','G1'],value('G1',value('G2',Q(3,2)))))
def covercheck():
    lips=[]
    for name,a,b in cells:
        low,hi=image(name)
        assert low<=a<b<=hi
        assert any(a<p<b for _,p in basepoints)
        lips.append(slope(name, X if name!='G1' else Q(11,6)))
        print(name,suffix(name),'image',low,hi,'cell',a,b,'L',lips[-1])
    assert max(a+b for a,b in zip(lips,lips[1:]))==factor<1
    print('Adjacent Lipschitz bound',factor,float(factor))
    prev=None
    for name in blocks[:-1]:
        a,b=image(name,Z)
        assert X<=a<b<=Z and (prev is None or prev<a)
        prev=b
    for i in range(2,7):
        m=[slope(b,Z) for b in blocks[:i]]
        M=[slope(b,X) for b in blocks[:i]]
        print(i,certify(m,True),certify(M,False))
def witness(a,b):
    """Return a ternary interior whose e/d lies strictly between rational a,b."""
    a,b=Q(a),Q(b)
    if not X<=a<b<=Y:raise ValueError('Use 4/3 <= a < b <= 2')
    orig=(a,b)
    outer=[]
    while True:
        for route,p in basepoints:
            if a<p<b:
                route=route+outer[::-1]
                w,d,e=build(route)
                assert orig[0]<Q(e,d)<orig[1]
                return route,w,d,e
        options=[]
        for name,l,r in cells:
            lo,hi=max(l,a),min(r,b)
            if lo<hi:
                u,v=sorted([inverse(name,lo),inverse(name,hi)])
                options.append((v-u,name,u,v))
        assert 1<=len(options)<=2
        gap,name,u,v=max(options)
        assert X<=u<v<=Y and factor*gap>=b-a
        outer.append(name)
        a,b=u,v
if __name__=='__main__':
    import sys
    if len(sys.argv)==3:
        route,w,d,e=witness(*sys.argv[1:])
        print('Route',route,'word',w,'d',d,'e',e,'ratio',Q(e,d),float(Q(e,d)))
    else:
        covercheck()
        with open('witnesses.csv','w',newline='') as out:
            wr=csv.writer(out)
            wr.writerow(['left_excluded','right_excluded','route','word_low_to_high','length','d','e','ratio','decimal'])
            for l,r in [(Q(212,135),Q(232,147)),(Q(1852,1173),Q(244,153)),(Q(1574999999999,10**12),Q(1575000000001,10**12)),(Q(80,51),Q(8,5))]:
                n=1000 if l==Q(80,51) else 1
                for i in range(n):
                    a,b=l+(r-l)*i/n,l+(r-l)*(i+1)/n
                    route,w,d,e=witness(a,b)
                    wr.writerow([a,b,' '.join(route),w,len(w),d,e,Q(e,d),str(dec(Q(e,d)))])
                    if n==1:print(a,b,route,len(w),Q(e,d),dec(Q(e,d)))
        print('Constructed all 1000 interior witnesses.')

"""Check the three real-branch degree-15 forcing coefficients over F3[d]."""
import argparse
import json
import hahn_trace as ht

def check(data,n):
    f,g,_,_,target,_=data
    # d³−d=1. The generalized R relation now has shift zero, wt(d)=0.
    R=ht.Ring(n,relation_shift=0)
    R.rinit(R.one)
    u=(R.term(0,a=1)-R.term(2)+R.term(0,v=1)+R.term(4,j=1))%3
    t=R.proj15(target)
    orders=[]
    for _ in range(12):
        val,a=R.evaluate(u,f,19,t)
        h=R.low(val)
        orders.append(h)
        if h>116:break
        assert h>2
        u=(u+R.mul(val,R.unit((-a)%3,n//2)))%3
    else:raise RuntimeError("No Newton convergence")
    G,b=R.evaluate(u,g,289)
    L=R.unit(R.mul((-a)%3,R.unit(b,n//2)),n//2,root=True)
    assert R.low((R.mul(R.mul(L,L),b)+a)%3)>116
    force=R.mul(G,R.cube(L))
    coeff=[R.coeff(force,232,j) for j in range(3)]
    print("REAL",n,"residuals",*(str(e) for e in orders),"forcing",coeff,flush=True)
    assert coeff==[(0,0)]*3

if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    p=argparse.ArgumentParser()
    p.add_argument("--seed-json")
    p.add_argument("--grid",type=int,nargs="+",default=[321,401])
    args=p.parse_args()
    if min(args.grid)<301:p.error("grid must fit the original 301-term ring")
    if args.seed_json:
        with open(args.seed_json) as fi: W,Y=json.load(fi)
    else:
        W=ht.seed("1"*22+"2",1594323,243,-1,123)
        Y=ht.seed("20"+"1"*20+"2",590490,108,1,123)
    ht.h15.V3=[(0,0,8,-1,0),(1,0,8,-1,0),(2,0,8,1,0),(1,0,10,-1,0),(0,1,8,1,0)]
    ht.h15.reduce_basis.cache_clear()
    ht.h15.half.cache_clear()
    data=ht.inputs(W,Y)
    for n in args.grid:check(data,n)


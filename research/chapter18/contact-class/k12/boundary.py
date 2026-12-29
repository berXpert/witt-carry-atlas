"""Primitive test including the first nonlinear boundary."""
import sys
sys.path[:0]=['k11','k10','k9','k8','k7','k5']
from primitive import primitive,div,observe
from precision import slots,np,inputs,Counter,words
from parent import pull
from predict import row_back
from exact import save,decode
from contact23 import table
from pathlib import Path
import json


def corrections(p,t,k):
    a,b=slots(p)
    x,s,P,Q=a[0],b[0],a[1],b[1]
    steps=[]
    for u,v in zip(map(int,t[::2]),map(int,t[1::2])):
        s=(s-u)%3
        W=(Q+u*x*P)%3
        steps.append((u,v,s,-u*v*s*P**2-v*W**2,-u*P**2+v*s**4))
        P,Q=(P+u-v*s*s)%3,W
    assert k<len(steps)
    ans=0
    A,B={0:-x,1:s},{0:s,1:x}
    for i in reversed(range(len(steps))):
        u,v,z,d,e=steps[i]
        ans+=A.get(k-i,0)*d+B.get(k-i-1,0)*e
        A,B=row_back(A,B,u,v,z,x)
    return ans%3


def prepare(R,p,i):
    a,b=primitive(p)
    x,s=slots(p)[0][0],slots(p)[1][0]
    data=observe(a,b,R[:,i])
    v=np.zeros(320,int)
    for poly,start in ((a,81),(b,405)):
        for j,c in enumerate(poly[:4]):
            v+=c*R[:,i,start+27//3**j].astype(int)
    v%=3
    if not data[1][1]: assert (v[1:]==v[1]).all(),p
    return x,s,b,data,v[:2]


def answers(p,t,info):
    x,s,b,data,v=info
    A,B=pull(x,t,s)
    g,rem=div(B,b)
    assert g and not rem
    k=next(j for j,c in enumerate(g) if c)
    err=None
    for z,(constant,r,c) in enumerate(data):
        d=constant*sum(g)%3
        if d:
            yield 0,d
        elif r:
            yield r*3**k,c*g[k]%3
        else:
            if err is None:
                err=corrections(p,t,k)
            yield 27*3**k,int((v[z]*g[k]+err)%3)


def generate(R,T,out):
    info={}
    counts=Counter()
    labels={}
    for i,p in enumerate(words(9)):
        info[p]=prepare(R,p,i)
        labels[p]=[save(*inputs(R,p,z)) for z in range(2)]
        for z,key in enumerate(labels[p]):
            for t,old in table()['smallStates'][key][1].items():
                r,c=list(answers(p,t,info[p]))[z]
                assert [r,c]==old if c else old[0]>r,(p,t,z,r,c,old)
                counts['control',bool(c)]+=1
    records={}
    for w in T:
        p,t=w[:9],w[9:]
        record=[]
        for z,(r,c) in enumerate(answers(p,t,info[p])):
            value=decode(labels[p][z],t)
            if not isinstance(value,str):
                u,d=int(value[0]*531441),value[1]
                assert (u,d)==(r,c) if c else u>r
                counts['eligible',z]+=1
                r,c=u,d
            counts['pending',z]+=int(not c)
            record.append([r,c])
        records[w]=record
    print(sorted(counts.items()))
    Path(out).write_text(json.dumps(records))


if __name__=='__main__':
    R=np.fromfile(sys.argv[1],'u1').reshape(320,512,648)
    T=Path(sys.argv[2]).read_text().split()
    assert len(T)==len(set(T))==33052
    generate(R,T,sys.argv[3])

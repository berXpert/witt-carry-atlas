"""Fixed raw query bounds on all parameter changes of the depth-486 sample."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from math import comb
from pathlib import Path

if not __debug__:
    raise RuntimeError("run with assertions")
degrees = (1134,1188,1206,1212,1214,*range(1215,1245))
names = "s g486 g648 g702 g720 g726 g728".split()+[f"E{i}" for i in degrees]
table = Path(__file__).resolve().parents[1]/"orbits/expected.txt"
profiles = []
for line in table.read_text().split("representative\n")[1].splitlines():
    *low,terms,m,b,w = line.split()
    e = dict(tuple(map(int,x.split("="))) for x in terms.split(",") if x!="-")
    assert set(e)<=set(degrees)
    a = tuple(map(int,low))+tuple(e.get(n,0) for n in degrees)
    m,b = int(m),int(b)
    assert a[0]*(m-a[2])%3==b
    profiles.append((a,m,b,w))
assert len(profiles)==684

early = (1,2,3,4,7,8,9)
late = (1220,1223,1225,1226,1228,1229,1241,1243,1244)


@lru_cache(None)
def terms(h,c,end):
    return [(i+7,degrees.index(n+j*h)+7,factor)
            for i,n in enumerate(degrees)
            for j in range(1,(end-n)//h+1)
            if (factor:=comb(n,j)*c**j%3)]


def substitute(x,h,c,end=1244):
    # Apply t -> t+c*t^(1+h). Leave the unused tail untouched.
    y=list(x)
    for i,j,v in terms(h,c,end):
        y[j]=(y[j]+v*x[i])%3
    return tuple(y)


def initial_bits(x):
    # The linear sign is immaterial for zero tests and even early exponents.
    states={x}
    for h in range(1,5):
        states={substitute(y,h,c,1218) for y in states for c in range(3)}
    return {(int(y[12]!=0),int(y[15]!=0)) for y in states}


def upper():
    silent=defaultdict(lambda:defaultdict(set))
    contacts={}
    for x,m,b,w in profiles:
        key=tuple(x[i] for i in early)
        u=x[1]
        for i,(g,e,f) in enumerate(zip(x[1:7],(0,*x[7:12]),(*x[7:12],0))):
            if (v:=(g+u*e+f)%3):
                assert contacts.setdefault(key,(i,-u*v%3))==(i,-u*v%3)
                break
        else:
            raise AssertionError("unresolved contact")
        d=next((n for n,c in zip(degrees,x[7:]) if n%3 and c),1245)
        sign=(m-x[2])%3
        assert sign==x[0]*b%3
        if d<1245:
            assert sign==1
        if d not in late:
            silent[key][sign].update(initial_bits(x))
    print("contact keys",len(contacts))
    print("silent groups",len(silent),"ambiguous",sum(len(v)>1 for v in silent.values()))
    print("u v w z r p q (joined), rule for M-v, contact slot, trit")
    lookup={}
    for k,contact in sorted(contacts.items()):
        answers=silent.get(k,{})
        if not answers:
            rule="hit-only"
        elif len(answers)==1:
            rule=str(next(iter(answers)))
        else:
            assert answers[1].isdisjoint(answers[2])
            rules=[]
            for i,n in enumerate((1215,1218)):
                zero={s for s,v in answers.items() if any(not a[i] for a in v)}
                hit={s for s,v in answers.items() if any(a[i] for a in v)}
                if len(zero)==len(hit)==1 and zero!=hit:
                    rules.append((n,min(zero),min(hit)))
            assert rules
            rule="E%d=%d/%d"%rules[0]
        lookup[k]=(rule,*contact)
        print("".join(map(str,k)),rule,*contact)
    return lookup


def decode(lookup,s,g,E):
    # g and E map absolute degrees to trits. Only the listed probes are read.
    key=g[486],g[648],g[702],g[720],E[1134],E[1188],E[1206]
    rule,slot,c=lookup[key]
    tests={n:bool(E[n]) for n in (1215,1218,*late)}
    if any(tests[n] for n in late):
        sign=1
    elif rule.startswith("E"):
        pos,values=rule[1:].split("=")
        sign=int(values.split("/")[tests[int(pos)]])
    else:
        assert rule!="hit-only"
        sign=int(rule)
    M=(g[648]+sign)%3
    return M,s*M%3,s*sign%3,slot,c


def raw_check(lookup):
    count=0
    for line in table.with_name("census.txt").read_text().splitlines():
        w,s,*r=line.split()
        g=dict(zip((486,648,702,720),map(int,r[:4])))
        e=dict(enumerate(map(int,r[7][:111]),1134))
        m,y,b,j,c=decode(lookup,int(s),g,e)
        assert m==int(r[6]) and b==int(w[-1]) and y==(b+int(s)*g[648])%3
        count+=1
    assert count==1344
    print("original unit census",count)


def size(mask):
    return bin(mask).count("1")


def encode(row):
    return sum((x==1)<<i for i,x in enumerate(row)),sum((x==2)<<i for i,x in enumerate(row))


def minimum(data,target):
    differences=set()
    for i,(a,b,t) in enumerate(data):
        for x,y,v in data[:i]:
            if t[target]!=v[target]:
                differences.add((a^x)|(b^y))
    cuts=[]
    for mask in sorted(differences,key=lambda v:(size(v),v)):
        assert mask
        if all(mask&c!=c for c in cuts):
            cuts.append(mask)

    @lru_cache(None)
    def optimum(edges):
        if not edges:
            return ()
        choices=[]
        mask=edges[0]
        while mask:
            bit=mask&-mask
            tail=tuple(e for e in edges if not e&bit)
            choices.append((bit.bit_length()-1,)+optimum(tail))
            mask-=bit
        return min(choices,key=len)
    value=optimum(tuple(cuts))
    print("lower",("b","M","B648")[target],len(value),
          "minimal constraints",len(cuts),"states",optimum.cache_info().currsize)
    optimum.cache_clear()
    return len(value)


def lower():
    def find(w):
        r=[p for p in profiles if p[3]==w]
        assert len(r)==1
        return r[0]
    x,m,b,w=find("21221122211")
    y,*_=find("21211211122")
    for h,c in enumerate("2010001110200002210222",3):
        x=substitute(x,h,int(c))
    print("extra row differs from 21211211122 at",
          *(names[j] for j,(r,t) in enumerate(zip(x,y)) if r!=t))
    data=[(*encode(a),(digit,M,a[0]*M%3))
          for a,M,digit,_ in profiles+[(x,m,b,w)]]
    assert [minimum(data,i) for i in range(3)]==[19,18,19]


if __name__=="__main__":
    lower()
    raw_check(upper())

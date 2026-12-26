"""Cycle 4. Signed six-digit differences and minimum repair supports."""
from collections import Counter
from itertools import combinations, product
from pathlib import Path
import sys

chapter = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(chapter / 'localization'))
from predict import add, multiply

# Bivariate expansion over F3 with A and Z of weights 4 and 9.
def sum_terms(cap,*terms):
    r={}
    for factor,poly in terms:
        for (i,j),v in poly.items():
            if 4*i+9*j<=cap:
                r[i,j]=(r.get((i,j),0)+factor*v)%3
    return {k:v for k,v in r.items() if v}


def mult(a,b,cap):
    r={}
    for (i,j),v in a.items():
        for (k,l),u in b.items():
            if 4*(i+k)+9*(j+l)<=cap:
                key=i+k,j+l
                r[key]=(r.get(key,0)+v*u)%3
    return {k:v for k,v in r.items() if v}


def cube(a):
    return {(3*i,3*j):v for (i,j),v in a.items()}


def formal(beta,suffix,extra=0):
    assert 0 <= extra <= 2
    a={(1,0):1}
    b={(2,0):beta,(0,1):1}
    for i,(p,q) in enumerate(zip(map(int,suffix[::2]),map(int,suffix[1::2]))):
        d=4*3**i
        ca=(21,57,165)[i]+extra
        cb=ca+3*d
        x=sum_terms(cb,(1,b),(-p,mult(a,a,cb)))
        a3=cube(a)
        a4=mult(a3,a,ca)
        a=sum_terms(ca,(1,a3),(p,a4),(1,mult(a4,a,ca)),(-q,mult(x,x,ca)))
        b=sum_terms(cb,(1,cube(x)),(q,mult(cube(x),x,cb)))
    return a



routes = {1: [('211211','221121'), ('211212','221121')],
          2: [('112212','122122'), ('112212','122121')]}


def identity(b,e):
    x,y=routes[b][e]
    delta=sum_terms(165,(1,formal(b,x)),(-1,formal(b,y)))
    expected={(27,6):-b,(34,3):-b,(41,0):b,(32,4):1,(30,5):b,
              (0,18):-e,(21,9):e}
    assert delta=={k:v%3 for k,v in expected.items() if v}
    return delta


def beta(w):
    return (int(w[3])-sum(map(int,w[4::2])))%3


def power(a,n,cap):
    if n==0:
        return {0:1}
    if n%3==0:
        return {3*i:x for i,x in power(a,n//3,(cap+2)//3).items()}
    return multiply(a,power(a,n-1,cap),cap)


def evaluate(delta,a,z,d,cache):
    first=81*d//2
    last=124*d//3
    parts=[]
    for (i,j),v in delta.items():
        start=(4*i+9*j)*d//4
        cap=last-start+1
        # A change in a cubed input moves three times as far.
        assert not i or cap-1 <= (3 if i%3==0 else 1)*7*d//12
        assert not j or cap-1 <= (3 if j%3==0 else 1)*d//3
        if (i,j) not in cache:
            term=multiply(power(a,i,cap),power(z,j,cap),cap)
            cache[i,j]={start+k:x for k,x in term.items()}
        parts.append((v,cache[i,j]))
    result=add(last+1,*parts)
    assert min(result,default=last)>=first
    return result


def sparse(s):
    return {i:int(x) for i,x in enumerate(s) if x!='0'}


def seeds(root,n):
    for line in (root/f's{n}').read_text().splitlines():
        w,a,b=line.split()
        yield w,sparse(a),sparse(b)


def prefixes(root):
    # Two applications of the unit-pair recurrence, from 64 ghost seeds.
    def visit(w,a,b,d,h):
        if len(w)==12:
            yield w,a,b
            return
        ca,cb=4*d+h,7*d+h
        a2=multiply(a,a,2*d+h)
        a3={3*i:c for i,c in a.items()}
        a4=multiply(a3,a,ca)
        a5=multiply(a3,a2,ca)
        for p in (1,2):
            x=add(2*d+h,(1,b),(-p,a2))
            x2=multiply(x,x,ca)
            x3={3*i:c for i,c in x.items()}
            x4=multiply(x3,x,cb)
            for q in (1,2):
                u=add(ca,(1,a3),(p,a4),(1,a5),(-q,x2))
                v=add(cb,(1,x3),(q,x4))
                yield from visit(w+str(p)+str(q),u,v,3*d,d+h)
    for w,a,b in seeds(root,8):
        yield from visit(w,a,b,72,144)


def candidates(b):
    groups={}
    for tail in product('12',repeat=6):
        s=''.join(tail)
        flag=(b-sum(map(int,s[::2])))%3==0
        key=tuple(sorted(sum_terms(161,(1,formal(b,s))).items()))
        groups.setdefault(key,[[],[]])[flag].append(s)
    result={}
    for left,right in groups.values():
        for u,v in product(left,right):
            x,y=sorted((u,v))
            result[x,y]=sum_terms(165,(1,formal(b,x)),(-1,formal(b,y)))
    return result


def test(root):
    d=648
    predicted={}
    tested=0
    table=[candidates(b) for b in range(3)]
    print("routes by residue",list(map(len,table)))
    for b in routes:
        for e,pair in enumerate(routes[b]):
            assert table[b][pair]==identity(b,e)
    for w,A,B in prefixes(root):
        b=beta(w)
        a={i-d:x for i,x in A.items() if i<=19*d//12}
        limit=9*d//4+d//3+1
        Z=add(limit,(1,B),(-b,multiply(A,A,limit)))
        z={i-9*d//4:x for i,x in Z.items()}
        assert min(a)==min(z)==0
        assert all(i>d//9 for i in z if i not in (0,d//12))
        assert all(i>d//36 for i in a if i)
        cache={}
        for (x,y),poly in table[b].items():
            assert (beta(w+x)==0)!=(beta(w+y)==0)
            diff=evaluate(poly,a,z,d,cache)
            tested+=1
            if len(diff)<=3:
                assert (x,y) in routes[b]
                predicted[w+x,w+y]=diff
        if b:
            left,right=(evaluate(table[b][pair],a,z,d,cache) for pair in routes[b])
            first=81*d//2
            toggle=add(124*d//3+1,(1,right),(-1,left))
            v=z[0]*(z.get(d//12,0)+a[0])%3
            assert toggle==({first:2,first+3*d//4:v} if v else {first:2})
    print("surviving routes",sorted(Counter((x[12:],y[12:]) for x,y in predicted).items()))
    print('routes tested',tested,'pairs retained',len(predicted))
    support=Counter(tuple(sorted(diff)) for diff in predicted.values())
    for s,count in sorted(support.items()):
        print(s,count)
    degrees=sorted(set().union(*support))
    for k in range(1,4):
        covers=[s for s in combinations(degrees,k) if all(set(s)&set(t) for t in support)]
        print('size',k,'covers',covers)
    exact=[s for s in covers if all(len(set(s)&set(t))==1 for t in support)]
    print('exact covers',exact)
    assert exact==[(26568,26649,26784)]
    expected={}
    for line in (chapter/'holdout/pairs.txt').read_text().splitlines():
        x,y,s=line.split()
        expected[x,y]=tuple(map(int,s.split(',')))
    assert {k:tuple(sorted(v)) for k,v in predicted.items()}==expected
    print('all 27 pairs and supports agree with the full scan')


if __name__=='__main__':
    test(Path(sys.argv[1]))

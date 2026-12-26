"""Predict sparse parent differences by two-unit steps from short seeds."""
from collections import Counter,defaultdict
from itertools import combinations
from pathlib import Path


def add(cap,*parts):
    out={}
    for sign,poly in parts:
        for i,x in poly.items():
            if i<cap:out[i]=(out.get(i,0)+sign*x)%3
    return {i:x for i,x in out.items() if x}

def cube(a):
    return {3*i:x for i,x in a.items()}

def multiply(a,b,cap):
    out={}
    bs=sorted(b.items())
    for i,x in a.items():
        for j,y in bs:
            if i+j>=cap:break
            out[i+j]=out.get(i+j,0)+x*y
    return {i:x%3 for i,x in out.items() if x%3}

def extend(w,a,b,d,h,n):
    if len(w)==n:
        residue=(int(w[3])-sum(map(int,w[4::2])))%3
        row=bytearray(d+h)
        for i,x in a.items():row[i]=x
        yield w,(residue!=0),bytes(row)
        return
    ca,cb=4*d+h,7*d+h
    a2=multiply(a,a,2*d+h)
    a3=cube(a)
    a4=multiply(a3,a,ca)
    a5=multiply(a3,a2,ca)
    for p in (1,2):
        x=add(2*d+h,(1,b),(-p,a2))
        x2=multiply(x,x,ca)
        x3=cube(x)
        x4=multiply(x3,x,cb)
        for q in (1,2):
            u=add(ca,(1,a3),(p,a4),(1,a5),(-q,x2))
            v=add(cb,(1,x3),(q,x4))
            yield from extend(w+str(p)+str(q),u,v,3*d,d+h,n)

def family(k,n):
    def sparse(s):return {i:int(x) for i,x in enumerate(s) if x!='0'}
    d=8*3**((k-4)//2)
    for line in Path('s'+str(k)).read_text().splitlines():
        w,a,b=line.split()
        assert len(a)==3*d and len(b)==4*d
        yield from extend(w,sparse(a),sparse(b),d,2*d,n)

def first(x,y):
    v=int.from_bytes(x,'big')^int.from_bytes(y,'big')
    assert v,'increase seed precision'
    return len(x)-1-(v.bit_length()-1)//8

def analyze(k,n):
    data=list(family(k,n))
    assert len(data)==2**(n-2)
    data.sort(key=lambda r:r[2])
    K=max(first(a,b) for (_,g,a),(_,h,b) in zip(data,data[1:]) if g!=h)
    print('length',n,'words',len(data),'last certified',len(data[0][2])-1,'first flag',K,flush=True)
    if n==16:
        other=family(12,16)
        byword={w:(g,a) for w,g,a in data}
        seen=set()
        for w,g,row in other:
            seen.add(w)
            assert (g,row[:9072])==byword[w]
        assert seen==set(byword)
        print('all 16-digit rows match from two seed lengths')
        count(data,n,8910)
    count(data,n,K)

def count(data,n,K):
    pairs=set()
    for r in range(4):
        groups=defaultdict(list)
        for w,g,a in data:groups[a[r:K+1:4]].append((w,g,a))
        for group in groups.values():
            for (u,g,a),(v,h,b) in combinations(group,2):
                if g==h:continue
                delta=int.from_bytes(a[:K+1],'little')^int.from_bytes(b[:K+1],'little')
                support=[]
                while delta and len(support)<4:
                    i=((delta&-delta).bit_length()-1)//8
                    support.append(i)
                    delta^=delta&(255<<(8*i))
                if len(support)<=3:
                    x,y=sorted((u,v))
                    pairs.add((x,y,tuple(support)))
    ends={w for u,v,t in pairs for w in (u,v)}
    print('window',K,'distance 1-3',*[sum(len(t)==j for u,v,t in pairs) for j in (1,2,3)],
          'endpoints',len(ends),'axes',sorted(Counter(t[0] for u,v,t in pairs if len(t)==1).items()),flush=True)
    Path(f'pred{n}-{K}').write_text(''.join(f'{x} {y} '+','.join(map(str,t))+'\n' for x,y,t in sorted(pairs)))
    if n==12:
        expected=set()
        for line in (Path(__file__).resolve().parents[1]/'twelve/witnesses.tsv').read_text().splitlines()[1:]:
            u,v,_,_,s=line.split()
            expected.add((u,v,tuple(int(z.split(':')[0]) for z in s.split(','))))
        assert pairs==expected
    if n in (12,14):
        exact={w:(p!=q,bytes(int(c) for c in a)) for w,p,q,a in map(str.split,Path(f'f{n}').read_text().splitlines())}
        assert all(exact[w][0]==g and exact[w][1][:len(a)-2]==a[2:] for w,g,a in data)
        print('ghost rows match',n,flush=True)

if __name__=='__main__':
    for k,n in [(8,12),(8,14),(10,16)]:analyze(k,n)

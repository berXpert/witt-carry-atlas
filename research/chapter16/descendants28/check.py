"""Descendants of the measured generated level. Run from repository root."""
from collections import defaultdict
from itertools import product
from pathlib import Path
import subprocess
import sys

sys.path.insert(0, 'research/chapter16/census13')
from flags import rank

NEG = str.maketrans('12','21')
LEDGER = Path('research/chapter16/fifteen/ledger.txt')
def read():
    lines = LEDGER.read_text().splitlines()
    assert lines[0].split()==['word','m','positive','negative','F','G']
    data = {}
    for line in lines[1:]:
        w,*vals = line.split()
        m,p,q,f,g = map(int,vals)
        assert len(w)==15 and w[-1]==('1' if p>q else '2')
        assert min(f,g)==7*m < max(f,g)<8*m
        assert min(p,q)==2*m < max(p,q)
        data[w] = (m,p,q,f,g)
    assert len(data)==1008
    return data


def extend(data):
    result={}
    for w,(m,p,q,f,g) in data.items():
        for t in '12':
            same = w[-1]==t
            a,b = (6*m if same else f), 4*m
            if t=='2':
                a,b=b,a
            u,v = (14*m,8*m+g) if same else (8*m+f,14*m)
            result[w+'0'+t]=(2*m,a,b,u,v)
    return result


def classify(data):
    tags={}
    for w,(m,p,q,f,g) in sorted(data.items()):
        M,P,Q,F,G=data[w.translate(NEG)]
        assert (f>g)==(F>G)
        a,A=max(f,g),max(F,G)
        if m!=M:
            assert (a-A)*(m-M)>0
        raw,ratio=a!=A,a*M!=A*m
        assert raw or not ratio
        tags[w]=('F' if f>g else 'G',m!=M,raw,ratio)
    return tags


def endpoints(data,binary):
    # Freeze both grandchildren of one representative pair per stratum,
    # plus the first pair of greatest depth.
    groups=defaultdict(list)
    for w,tag in classify(data).items():
        if w<w.translate(NEG):
            groups[tag].append(w)
    assert len(groups)==8
    def depth(w):
        return max(data[w][0],data[w.translate(NEG)][0])
    chosen={min(group,key=depth) for group in groups.values()}
    chosen.add(max(sorted(data),key=depth))
    chosen.update([w.translate(NEG) for w in chosen])
    target=extend({w:data[w] for w in chosen})
    bins=defaultdict(list)
    for w,(m,*_) in sorted(target.items()):
        cap=8192*((8*m+8191)//8192)
        bins[cap].append(f'{int(w,3)} {m} 1\n')
    actual={}
    for cap,batch in sorted(bins.items()):
        out=subprocess.check_output([binary,'17',str(cap),'1'],text=True,input=''.join(batch))
        for line in out.splitlines():
            i,*values=map(int,line.split())
            w=''.join(str(i//(3**j)%3) for j in range(16,-1,-1))
            assert w in target and w not in actual and tuple(values)==target[w]
            actual[w]=values
            print(w,*values,cap,flush=True)
    assert len(actual)==len(target)



def weighted(words,subset,j):
    """Eliminate with weights +1 on the subset and -1 outside it."""
    rows=defaultdict(dict)
    for w in words:
        rows[w[:j]][w[j:]]=1 if w in subset else 2
    basis={}
    for row in rows.values():
        while row:
            i=min(row)
            if i not in basis:
                basis[i]=row
                break
            pivot=basis[i]
            a=row[i]*pivot[i]
            row={k:x for k in row.keys()|pivot.keys()
                 if (x:=(row.get(k,0)-a*pivot.get(k,0))%3)}
    return len(basis)


def profile(data):
    classes=defaultdict(set)
    for w,(side,unequal,raw,ratio) in classify(data).items():
        if unequal:
            classes['U'].add(w)
        if ratio:
            classes[('Z' if unequal else 'M')+side+w[-1]].add(w)
    assert len(classes)==9
    print('words per class',*(f'{c}={len(s)}' for c,s in sorted(classes.items())))
    print('length raw-pairs normalized-pairs')
    print('cut raw normalized difference signed column-union row-union')
    for k in range(5):
        n=15+2*k
        raw=set()
        norm=set()
        for w,(_,_,a,b) in classify(data).items():
            if a:
                raw.add(w)
            if b:
                norm.add(w)
        assert norm<=raw and len(norm)==652 and len(raw)==636+184*2**k
        r={w+''.join(t) for w in classes['U'] for t in product(('01','02'),repeat=k)}
        s=set()
        for label,group in classes.items():
            if label=='U':
                continue
            b=label[-1]
            tail=''.join('0'+(b if label[1]=='G' or i%2 else b.translate(NEG))
                         for i in range(k))
            s.update(w+tail for w in group)
            if label[0]=='M':
                r.update(w+tail for w in group)
        assert raw==r and norm==s
        print(n,len(raw)//2,len(norm)//2)
        for j in range(1,n):
            x,y,z=(rank(group,j) for group in (raw,norm,raw-norm))
            t=weighted(raw,norm,j)
            p=rank([w+'a' for w in raw]+[w+'b' for w in norm],j)
            q=rank(['a'+w for w in raw]+['b'+w for w in norm],j+1)
            if j<15:
                if k<=3:
                    print(j,x,y,z,t,p,q)
            else:
                h=k-(j-15)//2
                a,b=min(2**h,5),min(2**h,4)
                assert (x,y,z,t,p,q)==(a,b,a,a,a+b,a)
        if k<4:
            data=extend(data)

if __name__=='__main__':
    if not __debug__:
        raise SystemExit('Enable assertions')
    if len(sys.argv)==2:
        endpoints(read(),sys.argv[1])
    else:
        profile(read())

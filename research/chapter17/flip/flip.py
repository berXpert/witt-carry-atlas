"""Last-digit law. Arguments: family data directory, twelve-digit witness table."""
import sys
from collections import Counter
from pathlib import Path

def multiply(a,b):
    return [sum(a[i]*b[j-i] for i in range(j+1)) for j in range(19)]

def response(word):
    # Integer ghost recursion through degree 18.
    powers=[[1,1]+[0]*17]
    for k,digit in enumerate(word+'0',1):
        powers=[multiply(multiply(x,x),x) for x in powers]
        h=[int(digit)]
        for j in range(1,19):
            v=int(j==3**k)-sum(3**i*x[j] for i,x in enumerate(powers))
            assert v%3**k==0
            h.append(v//3**k)
        powers.append(h)
    return [x%3 for x in h]

for seed in ('1201','1202','2101','2102'):
    a=response(seed)
    b=response(seed+'0')
    z=[(y-x-int(seed[-1])*s)%3 for x,y,s in zip(a,b,multiply(a,a))]
    assert not any(a[1:8]) and a[8]==3-int(seed[-1])
    assert not any(z[1:18]) and z[18]==3-int(seed[0])

def flip(word):
    # Delta for last digit 1 minus last digit 2, or None off this branch.
    b=beta=int(word[3])
    h=0
    for p,q in zip(map(int,word[4:-2:2]),map(int,word[5:-2:2])):
        beta=(beta-p)%3
        h=(h-b*beta*(p-q*beta**2))%3
    if beta!=int(word[-2]):
        return None
    d=8*3**((len(word)-6)//2)
    terms={9*d//2:1}
    if h:
        assert 55*d%12==0
        terms[55*d//12]=int(word[0])*h%3
    return terms

def diff(x,y,K):
    return {j:(int(a)-int(b))%3 for j,(a,b) in enumerate(zip(x[:K-1],y),2) if a!=b}

print('length cutoff counts for boundary coefficient 0, 1, 2')
for n in range(6,15,2):
    with (Path(sys.argv[1])/f'f{n}').open() as f:
        rows={w:s for w,p,q,s in map(str.split,f)}
    assert len(rows)==2**(n-2)
    K=55*(8*3**((n-6)//2))//12
    C=Counter()
    for w,s in rows.items():
        if w[-1]!='1':continue
        pred=flip(w)
        if pred is None:continue
        assert pred==diff(s,rows[w[:-1]+'2'],K)
        C[pred.get(K,0) if n>6 else 0]+=1
    print(n,K,*(C[i] for i in range(3)))
    if n==12: words=rows

changes=Counter()
edges={}
for line in Path(sys.argv[2]).read_text().splitlines()[1:]:
    x,y,p,q,s=line.split()
    if p!='1296,1296':x,y=y,x
    assert flip(x) and not flip(y)
    delta=diff(words[x],words[y],990)
    assert len(delta)==len(s.split(','))
    edges[x,y]=delta
assert len(edges)==78
for (x,y),delta in edges.items():
    t=flip(x)
    if len(delta)<=2:assert len(t)==2
    v=x[:-1]+str(3-int(x[-1]))
    new=delta.copy()
    for j,h in t.items():
        new[j]=(new.get(j,0)-int(x[-1])*h)%3
    new={j:a for j,a in new.items() if a}
    assert new==diff(words[v],words[y],990)
    assert ((v,y) in edges)==(len(new)<=3)
    changes[len(delta),len(new)]+=1
print('old distance, then counts at new distances 1 through 5')
for i in (1,2,3):print(i,*(changes[i,j] for j in range(1,6)))

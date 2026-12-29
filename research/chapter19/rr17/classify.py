"""RR17. Enumerate the seven necessary mixed moments from the actual intercepts."""
from hashlib import sha256
from itertools import product
from pathlib import Path
from collections import defaultdict

if not __debug__:
    raise RuntimeError('enable assertions')

F = range(3)
root = Path(__file__).resolve().parent.parent
lines = defaultdict(dict)
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    key,h,_,_ = line.split()
    p = tuple(map(int,key))
    x,s,w,u,t = p[0],p[15],p[20],p[14],p[11]
    L = (p[29]+u)%3
    H = (L+p[23]+x)%3
    if h=='32808':
        assert x==s and H==0
    elif h!='32814':
        g = x,s,w
        a = t if s!=x and w else L
        origin = p[:14]+(0,)+p[15:29]+(L,)
        assert lines[g].setdefault(a,origin)==origin
        if x==s or not w:
            assert H==(L+x)%3 and t==0
        else:
            assert H==x and L==(-x)%3
assert len(lines)==12
assert all(set(m)==set(F) and len(set(m.values()))==3 for m in lines.values())


def moments(g,p,k):
    x,s,w = g
    H = p[29]+p[23]+x
    T = (x-s)*p[11]
    B,C = (0,k*x+w) if s==x else (-x,-w)
    return B*H,B*x*H,C*H,C*x*H,C*w*H,B*T,C*T


def classify(k):
    groups = sorted((x,s,w) for x,s,w in lines if s!=x or (w+k*x)%3)
    assert len(groups)==10
    table = [[moments(g,lines[g][a],k) for a in F] for g in groups]
    found = set()
    for labels in product(F,repeat=10):
        columns = [row[a] for row,a in zip(table,labels)]
        if all(sum(col)%3==0 for col in zip(*columns)):
            found.add(labels)
    predicted = {tuple((x*l if s==x else x*r+b*w if w else 0)%3
                       for x,s,w in groups) for l,r,b in product(F,repeat=3)}
    assert found==predicted and len(found)==27
    return groups,sorted(''.join(map(str,a)) for a in found)


keys = []
for k in F:
    groups,words = classify(k)
    print('kappa',k,'groups',*(''.join(map(str,g)) for g in groups))
    print('compatible',*words)
    for allocation,signs,word in product(('01','18','26'),product('12',repeat=3),words):
        keys.append(f"{allocation} {k} {''.join(signs)} {word}")
assert len(set(keys))==1944
print('pattern and selection cases',72*3**10,'realized',len(keys),'excluded',72*3**10-len(keys))
print('sorted key SHA256',sha256(''.join(k+'\n' for k in sorted(keys)).encode()).hexdigest())

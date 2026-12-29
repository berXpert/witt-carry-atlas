"""RR15. Check the global quadratic identity fixing the normalized direction."""
from pathlib import Path

if not __debug__:
    raise RuntimeError("enable assertions")

# RR8 rows use the same ordered offsets for the U and V jets.
offsets = (-2187,-729,-243,-81,-27,0,3,6,9,12,15,18,21,24,27)
slots = [(side,k) for side in 'UV' for k in offsets]
x,a,s,w,q,t,u = [slots.index(key) for key in
                  [('U',-2187),('U',-729),('V',-2187),('V',0),
                   ('U',9),('U',18),('U',27)]]


def vector(positive,negative):
    assert set(positive+negative)<=set(slots)
    return tuple(int(k in positive)-int(k in negative) for k in slots)


L = vector([('U',-2187),('U',-243),('U',-27),('V',-81),('V',9)],
           [('U',9),('V',-2187),('V',-729),('V',-27),('V',27)])
M = vector([('U',0),('V',0)],[])
N = vector([('U',18)],[('V',18)])
d = vector([('U',27)],[('V',27)])

root = Path(__file__).resolve().parent.parent
image = {}
for line in (root/'rr8/image/rows.txt').read_text().splitlines():
    raw,depth,_,_ = line.split()
    p = tuple(map(int,raw))
    assert len(p)==30 and set(p)<={0,1,2} and p not in image
    grid = depth=='32808'
    image[p] = grid
    assert p[x] and p[a]==(-p[x] if grid else 0)%3
    if grid:
        assert p[x]==p[s]
    elif p[q]:
        assert p[q]==(p[x]-p[s])%3==(-p[x])%3
        assert all((p[i]-p[u]*d[i]-p[x]*L[i]-p[w]*M[i]-p[t]*N[i])%3==0
                   for i in range(30))
    elif p[x]!=p[s]:
        assert p[w]==p[t]==0
    for i in range(30):
        lhs = 0 if grid else p[q]*(p[i]-p[u]*d[i])
        rhs = (p[x]-p[s])*(-p[q]*L[i]+p[w]*M[i]+p[t]*N[i])
        assert (lhs-rhs)%3==0, (raw,i)

G = {p for p,grid in image.items() if grid}
assert len(image)==26376 and len(G)==26244
assert all(tuple((i+j)%3 for i,j in zip(p,d)) in G for p in G)
print('selector and quadratic identity:',len(image),'sites,',30*len(image),'scalar identities')
print('normalized direction',''.join(str(j%3) for j in d))
print('grid closed under translation:',len(G),'sites on',len(G)//3,'parallel lines')

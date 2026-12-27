"""Parent jets determined by each intrinsic window, before any late probes."""
from collections import Counter, defaultdict
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Enable assertions")
root = Path(__file__).resolve().parent
data = Path(sys.argv[1]) if len(sys.argv)>1 else root.parent/"orbits/census.txt"
slots = (0,162,216,234,240,242)
fibers = defaultdict(dict)
for line in data.read_text().splitlines():
    word,s,*readings = line.split()
    s = int(s)
    g = dict(zip(slots,map(int,readings[:6])))
    e = dict(enumerate(map(int,readings[7][:81]),162))
    assert all(not v or i in slots for i,v in e.items())
    # A_parent at 324+i, 0 <= i <= 80.
    def square(a,i):
        return sum(x*a.get(i-j,0) for j,x in a.items())%3

    a = {i:s*(e.get(3*i,0)+square(g,3*i))%3 for i in range(81)}
    assert a[0]==s
    b = int(word[-1])
    # B_parent at 486+i, 0 <= i <= 242.
    z = tuple((s*g.get(i,0)+b*square(a,i-162))%3 for i in range(243))
    assert s*z[162]%3 == int(readings[6])
    assert all(not x or i in slots for i,x in enumerate(z))
    key = (s,*g.values(),*(e[i] for i in slots[1:]))
    row = fibers[key]
    jet = tuple(a.values()),z
    assert row.setdefault(jet,word)[-1] == word[-1]

print("child windows",len(fibers),"parent counts",sorted(Counter(map(len,fibers.values())).items()))
print("parent jets",len(set().union(*fibers.values())))
print("first response jets",len({x for f in fibers.values() for x,y in f}))
diff = Counter()
for key,row in fibers.items():
    if len(row)==1:
        continue
    (a,b),(c,d) = row
    assert a==c
    changed = tuple(486+i for i in range(243) if b[i]!=d[i])
    assert changed[0]==648
    diff[changed]+=1
for k,n in sorted(diff.items()):
    print("differing degrees",*k,"windows",n)

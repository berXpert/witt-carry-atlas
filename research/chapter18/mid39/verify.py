"""Use the preceding full-word and bit-sliced checks on the new primitives."""
from recursive import blocks,install
install()
import check
check.pulse=blocks.pulse
check.matrix_checks()
data=check.seeds()
tables={l:check.prefix_table(data,l) for l in (1,2)}
for row in check.Path('../mid37/controls.txt').read_text().splitlines():
    if not row.startswith('width'):continue
    a,b,c,d=[tuple(map(int,s)) for s in row.split()[-4:]]
    l=a[0]
    print('hole',l,len(a)-1,*(check.construct(data,tables[l],(a,b),c,d,e) for e in (0,7)))
rng=check.Random(380)
for l in (1,2):
    a=(l,)+tuple(rng.randrange(3) for _ in range(12))
    b=tuple(rng.randrange(3) for _ in range(13))
    for extra,v,u in [(0,(1,2),(0,1)),(3,(0,0),(1,2)),(5,(2,2),(2,0))]:
        print('width 12',l,v,u,check.construct(data,tables[l],(a,b),v,u,extra))

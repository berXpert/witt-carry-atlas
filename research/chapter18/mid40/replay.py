"""Replay earlier controls with the new direct primitive allocation."""
from costs import b,direct,pulse
import check
from pathlib import Path
b.direct=direct
b.pulse=pulse
check.pulse=pulse
check.matrix_checks()
data=check.seeds()
tables={l:check.prefix_table(data,l) for l in (1,2)}
for row in Path('../mid37/controls.txt').read_text().splitlines():
    if not row.startswith('width'):continue
    a,y,c,d=[tuple(map(int,s)) for s in row.split()[-4:]]
    l=a[0]
    print('hole',l,len(a)-1,*(check.construct(data,tables[l],(a,y),c,d,e) for e in (0,7)))
rng=check.Random(400)
for l in (1,2):
    a=(l,)+tuple(rng.randrange(3) for _ in range(24))
    y=tuple(rng.randrange(3) for _ in range(25))
    print('full width 24',l,check.construct(data,tables[l],(a,y),(l,1),(2,l),l-1))

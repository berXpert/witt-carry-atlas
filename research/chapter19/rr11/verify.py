"""Check all supports, separator pairings and the sharp rank thresholds."""
from construct import parse, grid, R, here, lib

if not __debug__:
    raise RuntimeError("enable assertions")

image = {}
for line in (here.parent/'rr8/image/rows.txt').read_text().splitlines():
    raw,h,L,n = line.split()
    image[tuple(map(int,raw))] = tuple(int(int(h)==j) for j in
                                      (32805,32808,32814,32832,32856))+(int(L),)
assert set(image)==set(grid.values())|set(R)
assert len(image)==26376


def pair(row,fn):
    return tuple(sum(t*y for t,y in zip(row.values(),col))%3
                 for col in zip(*(fn(p) for p in row)))


def separators(p):
    a,b,u = p[5],p[8],p[14]
    return (0,0,0) if p[1] else (b*u*u,b*u,a*u)


def rank(seq):
    piv = {}
    for row in seq:
        lib['insert'](piv,lib['mask'](row))
    return len(piv)


rows = [parse(line) for line in (here/'rows.txt').read_text().splitlines()]
assert all(row.keys()<=image.keys() for row in rows)
assert list(map(len,rows))==[12]*412+[15,20,24]
M = [pair(row,separators) for row in rows]
assert M[:412]==[(0,0,0)]*412
assert M[412:]==[(2,0,0),(0,1,0),(0,1,1)]
print('last three pairings',M[412:])
for i,d in enumerate((12,15,20,24)):
    assert rank(M[:412+i])==i
    print('support',d,'independent rows',412+i)
print('total support',sum(map(len,rows)))
for j in (383,384,387,389):
    print(j,'RR8 targets',pair(rows[j-1],image.get))
assert rank(pair(row,image.get) for row in rows[:412])==2
for old in (True,False):
    data = ([parse(line) for line in (here.parent/'rr10/rows.txt').read_text().splitlines()]
            if old else rows)
    short = [row for row in data if len(row)==12]
    print('RR10' if old else 'RR11',len(short),'short rows, target rank',
          rank(pair(row,image.get) for row in short))

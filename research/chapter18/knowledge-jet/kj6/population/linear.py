"""Sharp number of fixed ternary linear readings of KJ5's normalized quotient."""
from itertools import combinations, product
import sys

sys.path.insert(0, '../../kj5/decoder')
from lookup import canonical, read

AXES = (111,114,116,117,119)


def digits(v):
    return ''.join(map(str,v))


def direction(v):
    # Normalize a nonzero vector by its first nonzero trit.
    first = next(x for x in v if x)
    return bytes(first*x%3 for x in v)


def collect(groups,L,N):
    tables = {}
    differences, local = set(), set()
    for key,rows in sorted(groups.items()):
        answers = {a for e,t,a in rows}
        if len(answers)==1:
            tables[key] = {b'': answers.pop()}
            continue
        table = {}
        for e,t,answer in sorted({(e[:L],t[:N],a) for e,t,a in rows}):
            v = canonical(key[2],e,t).ljust(N,b'\0')
            assert table.setdefault(v,answer)==answer
        for a,b in combinations(table,2):
            if table[a]==table[b]:
                continue
            # Every separating pair also disagrees on the depths.
            assert [d for d,c in table[a]] != [d for d,c in table[b]]
            v = direction(bytes((x-y)%3 for x,y in zip(a,b)))
            differences.add(v)
            if key[2]==191 and all(not x or i in AXES for i,x in enumerate(v)):
                local.add(bytes(v[i] for i in AXES))
        tables[key] = table
    sizes = [len(t) for t in tables.values() if len(t)>1]
    print('keys',len(tables),'nonconstant',len(sizes),'normalized records there',sum(sizes))
    print('global conflicting directions',len(differences))
    return tables,differences,local


def lower(local):
    space = {direction(v) for v in product(range(3),repeat=5) if any(v)}
    assert len(space)==121 and len(local)==101
    missing = space-local
    assert len(missing)==20
    checks = 0
    for p,q in combinations(missing,2):
        assert any(direction(bytes((x+s*y)%3 for x,y in zip(p,q))) in local
                   for s in [1,-1])
        checks += 1
    print('k=191 forbidden directions',len(local),'axes',*AXES)
    print('complement',*map(digits,sorted(missing)))
    print('pairs excluded',checks)
    return missing


def construct(differences):
    # Greedy column ordering. Favor short constraints among still active offsets.
    active = {i for v in differences for i,x in enumerate(v) if x}
    rows = [tuple((i,x) for i,x in enumerate(v) if x) for v in sorted(differences)]
    matrix = [[] for _ in range(4)]
    columns = {}
    while active:
        score = {i:0 for i in active}
        for row in rows:
            unseen = [i for i,x in row if i in active]
            for i in unseen:
                score[i] += 64**(len(active)-len(unseen))
        i = max(active,key=lambda j:(score[j],j))
        active.remove(i)
        forbidden = set()
        keep = []
        for row in rows:
            if any(j in active for j,x in row):
                keep.append(row)
                continue
            coeff = dict(row)[i]
            forbidden.add(tuple(-coeff*sum(x*columns[j][a] for j,x in row if j!=i)%3
                                for a in range(4)))
        columns[i] = next(c for c in product(range(3),repeat=4) if c not in forbidden)
        rows = keep
    for i,column in sorted(columns.items()):
        for a,c in enumerate(column):
            if c:
                matrix[a].append(i if c==1 else -i)
    return matrix


def lookup(tables,differences):
    matrix = construct(differences)
    for row in matrix:
        print('row',*row)

    def code(v):
        return digits(sum(v[i] if i>=0 else -v[-i] for i in row)%3 for row in matrix)

    assert all(code(v)!='0000' for v in differences)
    print('x s k c | answers | codes')
    for key,table in tables.items():
        labels = {}
        for v,answer in table.items():
            assert labels.setdefault(code(v) if v else '-',answer)==answer
        for a in sorted(set(labels.values())):
            print(*key,'|',*a,'|',*sorted(c for c in labels if labels[c]==a))


if __name__=='__main__':
    with open(sys.argv[1],'rb') as data:
        groups = read(data)
    holes = []
    for L,N in [(6,120),(4,123)]:
        print('E,T',L,N)
        tables,differences,local = collect(groups,L,N)
        holes.append(lower(local))
        lookup(tables,differences)
    assert holes[0]==holes[1]

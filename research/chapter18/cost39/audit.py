"""Identify the unresolved prefixes and compare all unprefixed coefficients."""
from next import Path,sys,plan,Counter
def read(line):
    z,j,t,x,y=line.split()
    return int(z),(int(j),t),(tuple(map(int,x)),tuple(map(int,y)))
def series(pair,terms,edge):
    out=[0]*990
    out[729]=edge
    for side,d,b,m in terms:
        for i in range((-b)%d,990,d):out[i]+=m*pair[side][(b+i)//d]
    return tuple(v%3 for v in out)

with open(sys.argv[1]) as f:
    raw={key:pair for z,key,pair in map(read,f)}
assert len(raw)==20
rows={}
with open(sys.argv[2]) as f:
    for z,key,pair in map(read,f):
        assert key not in rows.setdefault(z,{})
        rows[z][key]=pair
assert sorted(rows)==list(range(403))
assert list(map(len,rows.values()))==[20]+[16]*402
# Group only byte-identical input pairs, preserving every state's membership.
groups={}
for z,g in rows.items():
    for j,p in g.items():groups.setdefault(j,{}).setdefault(p,[]).append(z)
counts=Counter()
for r in Path('../cost38/residual.txt').read_text().splitlines():
    w,s,g,d,k,f=r.split()
    key=int(w[:11].translate(str.maketrans('12','01')),2),w[11:15]
    edge,terms,data=plan(w,int(s),int(k))
    assert series(raw[key],terms,edge)==series(rows[0][key],terms,edge)
    states=set()
    for p,zz in groups[key].items():
        if not any(series(p,terms,edge)):states.update(z for z in zz if not z or int(f))
    if states:
        print(w,s,k,int(0 in states),len(states-{0}))
        counts[int(0 in states),len(states-{0})]+=1
print(counts,file=sys.stderr)

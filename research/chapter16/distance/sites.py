"""How many binary readings fit the pivots' own cost at a fixed site?"""
from witness import M,C,P,profiles,dist
D={d for d in C if len({row[d] for row in M})>1}
assert D==set(range(1,121))
p=profiles(6,C,P)[2]
extras={d:profiles(6,C,P|{d})[2] for d in D}
for site in range(8):
    free={d for d in D if extras[d][site]==p[site]}
    assert profiles(6,C,free)[2][site]==p[site]
    print(site,p[site],len(free),dist(6,C,free)[0]-1,sorted(free-P))
# At site 3, derivative on the next two bits modulo constants.
def directions(d):
    out=set()
    for x in range(8):
        row=[M[8*x+2*v][d]^M[8*x+2*v+1][d] for v in range(4)]
        out.add(sum((row[v]^row[0])<<(v-1) for v in range(1,4)))
    return out

spaces={frozenset([0])}
for x in range(1,8):
    spaces |= {V | {u^x for u in V} for V in spaces}
assert len(spaces)==16
pools=[]
for V in sorted(spaces,key=lambda V:(len(V),sorted(V))):
    U={d for d in D if directions(d)<=V}
    assert P<=U
    r,s,c=profiles(6,C,U)
    e=dist(6,C,U)[0]-1
    pools.append((c[3],len(U),e,U))
    print('space',sorted(V),'ranks',s[3:5],'product',c[3],'size',len(U),'erasures',e)
for limit in sorted(set(x[0] for x in pools)):
    options=[x for x in pools if x[0]<=limit]
    best=max(x[1] for x in options)
    protection=max(x[2] for x in options)
    print('budget',limit,best,protection)
    for c,size,e,U in options:
        if size==best and e==protection:
            print('omitted',sorted(D-U))
            break
    else: print('separate winners')

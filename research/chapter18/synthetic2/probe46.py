"""One common input over all terminal states. Test exhaustive widths until success."""
from pathlib import Path
exec(Path('joint44.py').read_text().split('for m in (1,2,3)')[0])
action=Path('action45.py').read_text()
exec(action[action.index('def advance'):action.index('for j in range(1,15)')])

def traces(t,j):
    for s in words(1<<t,j):
        w=states[t][0]
        z=(w+sum(s))%3
        edges=[]
        for p in s:
            edges.append((z,(z-p)%3))
            z=(z-p)%3
        assert z==w
        yield edges

def passes(u,paths,trans):
    for group in paths:
        seen=set()
        for path in group:
            v=u
            for e in path:v=trans[e][v]
            if v in seen:return False
            seen.add(v)
    return True

for j in range(1,13):
    paths=[list(traces(t,j)) for t in range(0,48,4)]
    paths.sort(key=len,reverse=True)
    def image(u,path):
        a=tuple((u//9**i%3,u//9**i//3%3) for i in range(j))
        for z,w in path:a,_=advance(a,z,(z-w)%3)
        return a
    full=max(width([[image(u,path) for u in (0,1,3)] for path in group],j) for group in paths)
    assert full
    for m in range(full,j+1):
        if m<=3:
            code,trans=maps(m)
            u=next((u for u in range(9**m) if passes(u,paths,trans)),None)
        else:
            # For these lengths the standard probe already attains the lower bound.
            u=1
            assert all(len({image(u,path)[:m] for path in group})==len(group) for group in paths)
        if u is not None:break
    assert u is not None
    print('best',j,full,m,u,flush=True)

for m in (1,2,3):
    N=9**m
    code,trans=maps(m)
    for l in units:
        cache={}
        front=[s for s,w in low['initial'](seeds,l,6) if live(s)]
        for _ in range(4):
            front=[t for s in front for pair in low['pairs'] if live(t:=low['advance'](s,pair,cache))]
        for D in (1,2,4):
            cover={(index(s),code(scale(s[0][0],l),scale(s[0][1],l))) for s in front if deficit(s,6)==D}
            good=[]
            for n in range(6,60):
                if sum(u==1 for i,u in cover)==48:good.append(n)
                if len(cover)==48*N:break
                cover={(h,trans[states[i][0],states[h][0]][u]) for i,u in cover for h in rows[i]}
            assert len(cover)==48*N
            print('access',m,l,D,min(good),1+max(set(range(6,n))-set(good)),n)

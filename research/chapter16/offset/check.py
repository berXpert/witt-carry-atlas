from pathlib import Path
from runpy import run_path
src=run_path(str(Path(__file__).resolve().parents[1]/'sparse'/'check.py'))
for name in ['samples','prepare','deficit','order','Span','omit_search']:globals()[name]=src[name]

def rows(n):
    for w,A,B,P,M in samples(n,cap=160 if n<7 else 314):
        a,b=order(P),order(M)
        if a==b:continue
        yield w,a,b,2*min(a,b)-max(a,b),bytes(P),bytes(M)

def bands(rows):
    vectors={}
    for i,(w,a,b,c,*_) in enumerate(rows):
        for label in [('+',a),('-',b),('off',c),('edge',a,b),('pair',min(a,b),max(a,b))]:
            vectors[label]=vectors.get(label,0)|(1<<i)
    spaces={name:Span() for name in ['base','off','edge','pair']}
    for label,v in vectors.items():
        for key,B in spaces.items():
            if label[0] in ['+','-',key]:B.add(v)
    return spaces

def projections(rows):
    obs=[]
    for k in range(len(rows[0][4])):
        obs.append([tuple(sum(1<<i for i,r in enumerate(rows) if r[s][k]==c) for c in (1,2)) for s in (4,5)])
    return obs

def profile(groups,obs):
    delta=len(groups[1])-len(groups[0])
    if delta==0:return []
    results=[]
    for hot in [True,False]:
        T=prepare(groups,obs,hot)
        B=[Span(),Span()]
        last=delta
        for k,pair in enumerate(T):
            for base,C in zip(B,pair):
                for v in C:base.add(*v)
            diff=delta+len(B[1])-len(B[0])
            if diff!=last:
                print(hot,k,diff)
                last=diff
            if not diff:
                results.append((k,omit_search(groups,T,k)))
                break

    return results
def witness(R,indices,target):
    v={}
    for r in R:
        key=tuple((r[4][k],r[5][k]) for k in indices)
        if key in v and v[key][target]!=r[target]:
            return v[key],r
        v[key]=r

def separate(R):
    for j in range(1,len(R[0][4])+1):
        if not witness(R,range(j),3):break
    print('prefix',j-1,'last',[(r[0],r[3]) for r in witness(R,range(j-1),3)])
    possible=range(j)
    must=[k for k in possible if witness(R,set(possible)-{k},3)]
    print('forced',must)
    masks=set()
    for i,r in enumerate(R):
        for s in R[:i]:
            if r[3]==s[3]:continue
            if any((r[4][k],r[5][k])!=(s[4][k],s[5][k]) for k in must):continue
            mask=sum(1<<k for k in possible if (r[4][k],r[5][k])!=(s[4][k],s[5][k]))
            masks.add(mask)
    print('masks',len(masks))
    mins=[]
    for m in sorted(masks,key=int.bit_count):
        if not any(m&t==t for t in mins):mins.append(m)
    from itertools import combinations
    capture={k:sum(1<<i for i,m in enumerate(mins) if (m>>k)&1) for k in possible if k not in must}
    for size in range(8):
        for trial in combinations(capture,size):
            seen=0
            for k in trial: seen|=capture[k]
            if seen==(1<<len(mins))-1:
                assert not witness(R,must+list(trial),3)
                print('keep',must+list(trial))
                return j-1,len(trial)+len(must)
    assert False


def certificate(sym):
    groups=[['220200121','021210202','202202002','222002102'],
            ['022022202','020220202','021010122','212102002']]
    target=set(sum(groups,[]))
    result={}
    for w,a,b in sym['rows'](9,500,target):
        s=sym['square'](a,500)
        p=order([(x-y)%3 for x,y in zip(b,s)])
        q=order([(x+y)%3 for x,y in zip(b,s)])
        assert min(p,q)==2*order(a)==order(b) and p!=q
        result[w]=(p,q,2*min(p,q)-max(p,q))
    L,R=[[result[w] for w in g] for g in groups]
    print(L,R)
    assert all(sorted(v[i] for v in L)==sorted(v[i] for v in R) for i in range(3))
    assert len({tuple(sorted(t[:2])) for t in L+R})==8


def ranks(n,R,expected):
    B=bands(R)
    sizes=tuple(len(B[key]) for key in ('base','off','pair','edge'))
    print(n,sizes)
    assert sizes==expected
    return B


if __name__=='__main__':
    import sys
    from itertools import combinations
    expected={5:((39,39,39,40),(42,4),[]),
              6:((51,52,52,54),(42,4),[(24,10),(82,66)]),
              7:((111,122,122,134),(135,5),[(164,151),(313,302)])}
    for n,(dims,individual,mixed) in expected.items():
        R=list(rows(n))
        B=ranks(n,R,dims)
        assert separate(R)==individual
        assert profile([B['base'],B['off']],projections(R))==mixed
    sym=run_path(str(Path(__file__).resolve().parents[1]/'symmetry'/'check.py'))
    certificate(sym)
    for n,dims in [(8,(141,160,160,180)),(9,(267,319,328,390))]:
        E={tuple(map(int,line.split())) for line in
           Path(__file__).with_name(f'edges{n}.txt').read_text().splitlines()}
        if '--full' in sys.argv:
            assert E==set(sym['scan'](n,400 if n==8 else 800).values())
        ranks(n,[(None,a,b,2*min(a,b)-max(a,b)) for a,b in sorted(E)],dims)

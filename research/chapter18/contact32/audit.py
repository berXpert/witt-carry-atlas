"""Detect exceptional residues before applying the closed-form insertion law."""
from period import cases,series,hit,add,R,Counter
from itertools import islice
from wide import data,conflicts
from decoder import read
from subprocess import run,check_output
from pathlib import Path
from tempfile import TemporaryDirectory

# Index 54 is a table slot for 53 + 2/3. We never evaluate graph offset 54.
cuts={51:'51',53:'53',54:'53+2/3'}
W=bytes(int(i in (5,6,9)) for i in range(41))


def inspect(C):
    fixed=Counter()
    late=Counter()
    periods=Counter()
    paths=Counter()
    for i,w,n,obs,x,f,t in C:
        paths[n]+=1
        stages=list(islice(series(x,f,t),1 if n==6 else 3))
        readings=[[hit(L,a) for a in stages] for L in obs]
        for z,row in enumerate(readings):
            assert all(row)
            assert all(k != 52 for k,_ in row)
            assert row==readings[min(z,1)]
            if n==6:
                fixed[row[0]]+=1
                assert row[0][0]<=53
                continue
            if z<2:
                for k in cuts:
                    signed={r if r[0]<=k else None for r in row}
                    boolean={r[0]>k for r in row}
                    periods[k,'signed',1 if len(signed)==1 else 3]+=1
                    periods[k,'boolean',1 if len(boolean)==1 else 3]+=1
            for j,(a,v) in enumerate(zip(stages,row)):
                if v[0]<=53:continue
                assert v[0]==54
                if not any(t):
                    assert z==0 and a[5:]==bytes([2])+bytes(35)
                    late[w,j,'constant']+=1
                else:
                    assert j==0 and a[5:]==W[5:]
                    assert not any(t[14:])
                    assert add(bytes(2)+t[:-2],R(R(R(W))))==bytes(41)
                    assert all(v[0]<=51 for v in row[1:])
                    late[w,j,'variable']+=1
                    if z<2:
                        # At j=0,1,2 the signed hit changes but every hit
                        # is visible. At j=6 even the boolean changes.
                        periods[54,"signed",3]-=1
                        periods[54,"boolean",1]-=1
                        for name in ("signed","boolean"):
                            periods[54,name,9]+=1
    print('paths',sorted(paths.items()))
    print('N6 samples',sum(fixed.values()),'latest',max(fixed),'counts after 51',
          sorted((k,v) for k,v in fixed.items() if k[0]>51))
    assert len(late)==12
    for (w,j,k),num in sorted(late.items()):
        assert num==(1 if k=='constant' else 6)
        print('late',k,w,j,num)
    for (k,name,p),n in sorted(periods.items()):
        if n:print('period',cuts[k],name,p,n)


def cost(C):
    T={k:[{} for i in range(64)] for k in cuts}
    for i,w,n,obs,x,f,t in C:
        for j,a in enumerate(islice(series(x,f,t),1 if n==6 else 9)):
            for z,L in enumerate(obs[:2]):
                v=hit(L,a)
                assert v
                for k,tables in T.items():
                    table=tables[i//16+32*z]
                    key=(w[5:],j)
                    assert key not in table
                    table[key]=v[0]>k
    A=data()
    old=(17,10,9,3,0,0,0,1,0,0)
    unit=(0,0,1,0,0,0,0,0,0,0)
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'search')
        run(['c++','-std=c++17','-O3','../contact29/search.cpp','-o',exe],check=True)
        for k,tables in T.items():
            D=conflicts(A,tables,'promise')
            print('directions',cuts[k],len(D))
            assert all(any(read(tuple(map(int,d)),old)) for d in D)
            if k==54:
                assert D and all(any(read(tuple(map(int,d)),unit)) for d in D)
                continue
            result=check_output([exe],input='2\n'+'\n'.join(D),text=True)
            assert result.startswith('none ')
            print(result.strip())


if __name__=='__main__':
    C=list(cases())
    inspect(C)
    cost(C)

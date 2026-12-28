"""Open-window offset decoder on all eligible input labels."""
import sys
sys.path.insert(0,'../contact32')
from period import cases,series,hit
from wide import data,paths,conflicts
from decoder import read,HIT,LABEL
from itertools import islice
from pathlib import Path
from tempfile import TemporaryDirectory
from subprocess import run,check_output


def observations(C):
    assert len(C)==8192
    out=[{} for _ in range(64)]
    for (i,w,n,obs,x,f,t),(u,v,m,quiet) in zip(C,paths()):
        assert (u,v,m)==(i,w,n)
        for j,a in enumerate(islice(series(x,f,t),3)):
            for z,L in enumerate(obs[:2]):
                r=hit(L,a)
                assert r is not None
                assert r[0]>=9 or r[0] in (0,3,6)
                if r[0]==54 and any(t):
                    assert j==0 and n==8 and r[1]==1
                    r=('variable',1)
                table=out[i//16+32*z]
                key=(w[5:],j)
                assert key not in table
                table[key]=(quiet,*r)
    assert sum(map(len,out))==2*(2816+3*5376)
    return out


def view(T,kind):
    def value(q,o,t):
        return dict(negative=q,offset=o,signed=(o,t),both=(q,o,t),
                    guarded=(o,t) if q else False,passing=(o,t))[kind]
    return [{k:value(*v) for k,v in row.items() if kind!='passing' or v[0]} for row in T]


def works(D,cols):
    return all(any(read(tuple(map(int,v)),cols)) for v in D)


def cutoff(T,end,signed):
    return [{k:((o,t) if signed else o) if o!='variable' and o<=end else None
             for k,(q,o,t) in row.items()} for row in T]


def verify(T):
    A=data()
    neg=(3,3,3,1,0,0,0,0,0,0)
    neg_full=(44,27,9,8,1,1,2,3,1,0)
    small=(11,0,9,1,3,1,0,0,0,0)
    guard=(17,9,8,3,0,1,0,0,0,0)
    guard_full=(17,57,71,73,27,9,6,7,3,1)
    passing=(0,3,0,0,0,1,0,0,0,0)
    with TemporaryDirectory() as tmp:
        exe=str(Path(tmp)/'search')
        run(['c++','-std=c++17','-O3','../contact29/search.cpp','-o',exe],check=True)
        def test(name,tables,mode,cols,lower=True):
            D=conflicts(A,tables,mode)
            assert works(D,cols)
            n=len(read(A[0],cols))
            print(name,mode,len(D),n,*cols,flush=True)
            if lower:
                result=check_output([exe],input=str(n-1)+'\n'+'\n'.join(D),text=True)
                assert result.startswith('none ')
                print(result.strip(),flush=True)
            return D
        test('zero',cutoff(T,0,False),'promise',small)
        test('through6',cutoff(T,6,True),'promise',small,False)
        test('through9',cutoff(T,9,False),'promise',HIT)
        test('zero',cutoff(T,0,False),'table',neg_full)
        test('signed0',cutoff(T,0,True),'table',neg_full,False)
        test('through3',cutoff(T,3,False),'table',LABEL)
        test('negative',view(T,'negative'),'promise',neg)
        test('negative',view(T,'negative'),'table',neg_full)
        test('guarded',view(T,'guarded'),'promise',guard)
        test('guarded',view(T,'guarded'),'table',guard_full)
        test('passing',view(T,'passing'),'promise',passing)
        for mode,cols in [('promise',HIT),('table',LABEL)]:
            for kind in ('offset','signed','both'):
                D=test(kind,view(T,kind),mode,cols,False)
                if kind=='offset':
                    assert D==conflicts(A,cutoff(T,51,False),mode)
                if kind=='signed':signed=D
                if kind=='both':assert D==signed


def decoder(T):
    out={}
    for label,row in zip(data(),T):
        for key,v in row.items():
            assert out.setdefault((read(label,HIT),key),v)==v
    def answer(readings,suffix):
        # Eligibility is promised. Suffix starts at unit six.
        n=(len(suffix)-4)//2
        j=0 if n==6 else (n-7)//2
        base=suffix[:len(suffix)-12-4*j]+suffix[-12:]
        quiet,o,t=out[tuple(readings),(base,j%3)]
        if o=='variable':
            assert j%3==0
            m=j//3+1
            power=1
            while m%3==0:
                m//=3
                power*=3
            return quiet,('rho',6*power-1),m%3
        return quiet,('rho',5) if o==54 else o,t
    return answer


if __name__=='__main__':
    T=observations(list(cases()))
    verify(T)
    answer=decoder(T)
    labels=data()
    suffix='1211122112211112111121222'[5:]
    key=read(labels[8],HIT)
    for r in range(4):
        j=3*(3**r-1)
        assert answer(key,suffix[:-12]+'2211'*j+suffix[-12:])[1:]==(('rho',6*3**r-1),1)
    for a in labels[:2]:
        print('example',answer(read(a,HIT),'112211112111121222'[:-12]+'2211'*2+'112211112111121222'[-12:]))

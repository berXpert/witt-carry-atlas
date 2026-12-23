"""Recompute the complete good-prime sweep and one tame-character control."""
from math import isqrt
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent))
from vela.symbols import solve, path, moment


def main():
    if not __debug__:
        raise RuntimeError("assertions required")
    table=solve()
    with TemporaryDirectory() as tmp:
        exe=Path(tmp)/"sweep"
        subprocess.run(["c++","-std=c++17","-O3","-Wall","-Wextra","-Werror",
                        str(HERE/"sweep.cpp"),"-o",str(exe)],check=True)
        result=subprocess.check_output([str(exe)],text=True,input=' '.join(map(str,table)))
    assert result==(HERE/"sweep.txt").read_text()
    lines=result.splitlines()
    primes=[p for p in range(5,1001) if p!=17 and all(p%d for d in range(2,isqrt(p)+1))]
    assert len(lines)==len(primes)+4
    raised=[]
    for row,p in zip(lines[1:],primes):
        q,t,v,c=map(int,row.split())
        assert p==q and t%p==0 and c==v*pow(8,-1,p)%p
        if not c: raised.append(q)
    assert raised==[19,61]
    for row,p in zip(lines[-2:],raised):
        q,t,v,c=map(int,row.split())
        assert q==p and t%p**2==0 and c==v*pow(8,-1,p**2)%p**2
        assert c and c%p==0
    print(len(primes),"good primes verified, second layer required at",*raised)
    # Auxiliary quadratic branch at p=17 on E_2 (good). No Fitting claim here.
    v=[0]*17
    for a in range(1,145):
        if a%17:
            j=((1-pow(a,16,289))//17)%17
            chi=1 if pow(a,8,17)==1 else -1
            v[j]+=chi*sum((1 if u in (1,7) else -1)*sum(table[i] for i in path(8*a+u*289,8*289))
                          for u in (1,3,5,7))
    assert [moment(v,k)%17 for k in range(3)]==[0,0,3]
    print("17 auxiliary E2 branch, 8 times the quadratic term mod 17:",moment(v,2)%17)


if __name__=="__main__":
    main()

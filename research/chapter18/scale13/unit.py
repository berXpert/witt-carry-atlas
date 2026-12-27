from array import array
from ctypes import CDLL, c_int, c_void_p
from subprocess import run
from tempfile import TemporaryDirectory
from runpy import run_path
from pathlib import Path
root=Path(__file__).resolve().parents[1]


def main():
    # Cache consecutive exact binomial coefficients.
    cache={}
    def choose(n,k):
        if n not in cache: cache[n]=[1]
        a=cache[n]
        while len(a)<=k:
            a.append(a[-1]*(n-len(a)+1)//len(a))
        return a[k]
    machine = run_path(str(root.parents[1]/'exploration/coverage08.py'))['Machine']
    machine.__init__.__globals__['comb']=choose
    m=machine(1942)
    assert m.mod==2187 and array('H').itemsize==2
    delta=array('H',(x for block in m.delta for row in block for x in row)).tobytes()
    seed=array('H',(x for row in m.root for x in row)).tobytes()
    with TemporaryDirectory() as tmp:
        lib = tmp+'/zeros.so'
        run(['c++','-O3','-std=c++17','-shared','-fPIC',str(root/'scale13/unit.cpp'),'-o',lib],check=True)
        scan=CDLL(lib).scan
        scan.argtypes=[c_int,c_int,c_void_p,c_void_p,c_void_p]
        scan.restype=None
        out=(c_int*1944)()
        scan(m.s,m.length,delta,seed,out)
    print('unit',sum(out),'visible through 33861',sum(out[:1786]),
          'silent through 33862',sum(out[1787:]))
    print([(32076+i,x) for i,x in enumerate(out) if x])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()

from array import array
from ctypes import CDLL, c_int, c_void_p
from subprocess import run
from tempfile import TemporaryDirectory
from check import root, run_path


def main():
    m = run_path(str(root.parents[1]/'exploration/coverage08.py'))['Machine'](526)
    assert m.mod==729 and array('H').itemsize==2
    delta=array('H',(x for block in m.delta for row in block for x in row)).tobytes()
    seed=array('H',(x for row in m.root for x in row)).tobytes()
    with TemporaryDirectory() as tmp:
        lib = tmp+'/zeros.so'
        run(['c++','-O3','-std=c++17','-shared','-fPIC',str(root/'compose/zeros.cpp'),'-o',lib],check=True)
        scan=CDLL(lib).scan
        scan.argtypes=[c_int,c_int,c_void_p,c_void_p,c_void_p]
        scan.restype=c_int
        out=(c_int*(204*2))()
        n = scan(m.s,m.length,delta,seed,out)
    assert n>=0
    print('zero fixed point',n)
    for name,hist in [('unit',out[:204]),('with zeros',out[204:])]:
        print(name,sum(hist),'visible through 3732',sum(hist[:169]),
              'silent through 3766',hist[-1])
        print([(3564+i,x) for i,x in enumerate(hist[:-1]) if x])


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    main()

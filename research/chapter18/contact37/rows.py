"""Gather the complete row controls, hoisting the integer division in the inner loop."""
from array import array
from ctypes import CDLL, c_int, c_void_p,create_string_buffer
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from runpy import run_path

def machine():
    M=run_path('../../../exploration/coverage08.py')['Machine']
    m=M(647)
    assert array('H').itemsize==2 and m.mod<=729
    delta=array('H',(x for block in m.delta for row in block for x in row)).tobytes()
    root=array('H',(x for row in m.root for x in row)).tobytes()
    src=Path('../decoder/transition.cpp').read_text()
    assert src.count('input[l]/s')==1
    src=src.replace('    for (int k = 1;', '    const auto base=power;\n    for (int k = 1;').replace('input[l]/s','base[l]')
    assert 'const auto base=power;' in src
    with TemporaryDirectory() as d:
        p=Path(d)/'row.cpp'
        p.write_text(src)
        run(['c++','-O3','-shared','-fPIC','-std=c++17',str(p),'-o',d+'/row.so'],check=True)
        compute=CDLL(d+'/row.so').compute
        compute.argtypes=[c_int]*3+[c_void_p]*3
        compute.restype=None
    out=create_string_buffer(3*len(root))
    def step(state):
        compute(m.s,648,m.length,delta,state,out)
        data=out.raw
        return tuple(data[k:k+len(root)] for k in range(0,len(data),len(root)))
    def read(state):
        return bytes(m.lift(memoryview(state).cast('H')[:648]))
    return step,read,root


def gather():
    step,read,state=machine()
    seen=set()
    while state not in seen:
        n=len(seen)
        seen.add(state)
        def visit(u,i,w):
            kids=step(u)
            if i==9:
                yield '0'*n+w,read(u),read(kids[0]),read(step(kids[0])[0])
            else:
                for a in ([0] if i==5 else [1,2]):
                    yield from visit(kids[a],i+1,w+str(a))
        yield from visit(state,0,'')
        state=step(state)[0]
    assert state==step(state)[0]

if __name__=='__main__':
    import sys
    with open(sys.argv[1],'xb') as f:
        for w,a,b,c in gather():f.write(a+b+c)

"""Full finite rows through 758, including the whole initial zero chain."""
from array import array
from ctypes import CDLL,c_int,c_void_p,create_string_buffer
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
from runpy import run_path
import sys

here=Path(__file__).resolve().parent
trip=run_path(str(here.parent/"tripling/check.py"))
machine=run_path(str(here.parents[2]/"exploration/coverage08.py"))["Machine"]
K=758
m=machine(K)
assert m.s==729 and m.mod==2187 and array('H').itemsize==2 and __debug__
with TemporaryDirectory() as folder:
    lib=Path(folder)/"compute.so"
    run(["c++","-std=c++17","-O3","-shared","-fPIC",
         here.parent/"decoder/transition.cpp","-o",lib],check=True)
    step=CDLL(str(lib)).compute
    step.argtypes=[c_int]*3+[c_void_p]*3
    step.restype=None
delta=array("H",(x for b in m.delta for row in b for x in row)).tobytes()
root=array("H",(x for row in m.root for x in row)).tobytes()
size=len(root)
out=create_string_buffer(3*size)

def read(a):
    return m.lift(memoryview(a).cast("H")[:K+1])

def children(a):
    read(a)
    step(m.s,K+1,m.length,delta,a,out)
    data=out.raw
    return [data[i:i+size] for i in range(0,len(data),size)]


def walk(a,w,depth,extended=False):
    kids=children(a)
    if depth<10:
        for b in (1,2):
            yield from walk(kids[b],w+str(b),depth+1,extended)
        return
    p=read(a)
    v=read(kids[0])
    q=[(y-x)%3 for x,y in zip(p,v)]
    if (trip["order"](p),trip["order"](q))!=(324,486):
        return
    s=p[324]
    for b in (1,2):
        g=bytes(s*x%3 for x in read(kids[b])[486:])
        assert g[0] and (s*q[648]-g[162])%3==s*b%3
        sq=trip["arc"]["power"](g,2,3)
        e=bytes(((s*p[324+i//3] if not i%3 else 0)-v)%3 for i,v in enumerate(sq))
        assert all(i in trip["slots"] for i,c in enumerate(g[:243]) if c)
        assert all(i in trip["slots"][1:] for i,c in enumerate(e[:243]) if c)
        row=w+str(b),s,*(g[i] for i in trip["slots"]),s*q[648]%3,"".join(map(str,e[162:]))
        yield row+("".join(map(str,p[324:415])),) if extended else row


a=root
seen={}
while a not in seen:
    i=len(seen)
    seen[a]=i
    a=children(a)[0]
    assert i<2000
print("zero states",len(seen),"repeat",seen[a],file=sys.stderr,flush=True)
extended=sys.argv[1:]==["--parent"]
for a,i in seen.items():
    if i>132:break
    for r in walk(a,"0"*i,0,extended):print(*r)
    print("done",i,file=sys.stderr,flush=True)

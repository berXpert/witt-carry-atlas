from array import array
from pathlib import Path
import ctypes
from collections import deque
import subprocess,zlib
from tempfile import TemporaryDirectory

from runpy import run_path

ROOT = Path(__file__).resolve().parents[1]
tools = run_path(str(ROOT / "paths/scan.py"))
audit, power = tools["audit"], tools["power"]


def machine(k):
    from ctypes import c_int,c_void_p
    with TemporaryDirectory() as scratch:
        library=Path(scratch)/"transition.so"
        subprocess.run(["c++","-std=c++17","-O3","-shared","-fPIC",
                        str(Path(__file__).with_name("transition.cpp")),
                        "-o",str(library)],check=True)
        step=ctypes.CDLL(str(library)).compute
        step.argtypes=[c_int]*3+[c_void_p]*3
        step.restype=None
    m=audit["Machine"](k)
    assert k<=728 and m.mod<=729 and array('H').itemsize==2
    delta=array('H',(x for block in m.delta for row in block for x in row)).tobytes()
    root=array('H',(x for row in m.root for x in row)).tobytes()
    n=k+1
    out=ctypes.create_string_buffer(3*len(root))
    def transition(raw):
        step(m.s,n,m.length,delta,raw,out)
        data=out.raw
        return tuple(data[j:j+len(root)] for j in range(0,len(data),len(root)))
    def read(raw):
        return m.lift(memoryview(raw).cast('H')[:n])
    return transition,read,root


def deep(k):
    """Yield word, trigger, g[162:k+1], E[324:163+k], digit on every unit edge."""
    assert 242 <= k <= 269
    graph,parents,_=audit["load"]()
    assert graph[709][:2] == (108,162) and graph[709][3:] == (1095,1095)
    live={709}
    head=[709]
    for i in head:
        head.extend(parents[i]-live)
        live.update(parents[i])
    step,read,root=machine(k)
    queue=deque([(0,root,"")])
    seen={(0,zlib.compress(root,1))}
    terminal=edges=0
    while queue:
        i,state,w=queue.popleft()
        kids=step(state)
        A=read(state)
        Z=read(kids[0])
        d=next((j for j,x in enumerate(A[:243+1]) if x),244)
        e=next((j for j,(x,y) in enumerate(zip(A[:244],Z[:244])) if x!=y),244)
        assert tuple(min(t,k+1) for t in (d,e))==tuple(min(t,k+1) for t in graph[i][:2])
        if i==709:
            terminal+=1
            s=A[108]
            assert s and Z[162]!=A[162]
            for b in (1,2):
                child=read(kids[b])
                assert not any(child[:162]) and child[162]
                g=bytes(s*x%3 for x in child[162:])
                sq=power(g,2,3)
                E=bytes(((s*A[108+j//3] if j%3==0 else 0)-sq[j])%3 for j in range(len(g)))
                yield w+str(b),s,g,E,b
        for b,j in enumerate(graph[i][2:]):
            if j in live:
                edges+=1
                key=(j,zlib.compress(kids[b],1))
                if key not in seen:
                    seen.add(key)
                    queue.append((j,kids[b],w+str(b)))
    print("cap",k,"vertices",len(live),"states",len(seen),"edges",edges,"parents",terminal,"unit edges",2*terminal)


if __name__=="__main__":
    import sys
    k=int(sys.argv[1])
    data={}
    for w,s,g,E,b in deep(k):
        data.setdefault((s,g,E,b),w)
    print("profiles",len(data))
    for s,g,e,b in data:
        print(s, ''.join(map(str,g)), ''.join(map(str,e)),b,data[s,g,e,b])

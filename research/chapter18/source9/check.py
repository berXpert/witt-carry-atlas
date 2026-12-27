import sys
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

if not __debug__:
    raise RuntimeError("enable assertions")
here = Path(__file__).resolve().parent
depth = here.parent / "depth"
tools = run_path(str(depth / "check.py"))
graph = [tuple(map(int,line.split())) for line in tools["TABLE"].read_text().splitlines()]
units = {j for row in graph for j in row[3:]}
pending = sorted({p for i in units for p,e,_,a,b in [graph[i]]
                  if p%2 == 0 and 96 <= p <= 108 and e == 2*p
                  and any(graph[j][:2] == (244,244) for j in (a,b))})
assert pending == [96,100,104,108]
print("remaining depths",pending,flush=True)

sources = {i for i,r in enumerate(graph) if r[2]==917}
assert sources and all(graph[i][0]==48 and 96<=graph[i][1]<=183 for i in sources)
assert all(min(r[:2])>=48 for r in graph if r[2] in sources)


def parents(vertices, orders):
    assert not any(r[2] in vertices for r in graph)
    result = {i for i,r in enumerate(graph) if vertices.intersection(r[3:])}
    assert result and all(graph[i][0] in orders for i in result)
    return result


tied = {i for i in sources if graph[i][1]==96}
front = parents(tied,{24,32})
small = {i for i in front if graph[i][0]==24}
assert all(graph[i][1]>=72 and set(graph[i][3:])<=tied for i in small)
assert all(not small.intersection(r[3:]) for r in graph)
before = {i for i,r in enumerate(graph) if r[2] in small}
assert all(graph[i][0]==24 and (graph[i][1]==36 or graph[i][1]>=48) for i in before)
assert all(min(r[:2])>=24 for r in graph if r[2] in before)
band = front-small
assert all(graph[i][:2]==(32,48) and set(graph[i][3:])<=tied for i in band)
sixteen = parents(band,{16})
assert all(graph[i][1]==32 for i in sixteen)
eight = parents(sixteen,{8})
assert all(graph[i][1]>=24 for i in eight)
assert all(not eight.intersection(r[3:]) for r in graph)
starts = {i for i,r in enumerate(graph) if graph[r[2]][0]==8 and graph[r[2]][1]>=24}
assert all(graph[i][0]==8 and graph[i][1]>=12 for i in starts)
assert all(r[1]>=8 for r in graph if r[2] in starts)


def replay(source,k,targets):
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "rows.hpp").write_text(tools["header"](str(k)))
        exe = root / "safety"
        stack = ["-Wl,-stack_size,0x4000000"] if sys.platform == "darwin" else []
        run(["c++","-std=c++17","-O3","-DEX=5","-DSCALE=0","-I",root,"-I",depth,
             *stack,here/source,"-o",exe],check=True)
        for p in targets:
            with tools["TABLE"].open() as table:
                run([exe,str(p)],stdin=table,check=True)


replay("safety.cpp",485,[100,104,108])
replay("vertex.cpp",431,[96])
replay("ladder.cpp",431,[96])
replay("early.cpp",431,[96])

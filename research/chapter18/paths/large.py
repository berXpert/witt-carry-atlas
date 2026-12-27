from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
depth = run_path(str(here.parent / "depth/check.py"))
graph = [tuple(map(int,r.split())) for r in depth["TABLE"].read_text().splitlines()]
assert [i for i,r in enumerate(graph) if r[:2]==(162,244)] == [1095]
parents = {i for i,r in enumerate(graph) if 1095 in r[3:]}
assert {graph[i][:2] for i in parents} == {
    (d,162) for d in (84,90,108,126,132,135,137,141,145)}
assert [i for i in parents if graph[i][0]==108] == [709]
assert graph[709][3:] == (1095,1095)
assert not any(r[2] in parents for r in graph)
with TemporaryDirectory() as scratch:
    root = Path(scratch)
    (root / "rows.hpp").write_text(depth["header"]("243"))
    exe = root / "large"
    run(["c++","-std=c++17","-O3","-DEX=5","-DSCALE=27",
         "-I",root,here/"large.cpp","-o",exe],check=True)
    with depth["TABLE"].open() as graph:
        run([exe],stdin=graph,check=True)

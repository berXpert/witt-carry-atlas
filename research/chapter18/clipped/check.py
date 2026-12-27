from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

here = Path(__file__).resolve().parent
depth = run_path(str(here.parent / "depth/check.py"))
graph = [tuple(map(int,r.split())) for r in depth["TABLE"].read_text().splitlines()]
if not __debug__:
    raise RuntimeError("Enable assertions")
for D in map(int,sys.argv[1:]):
    assert 21<=D<=32
    targets = {i for i,r in enumerate(graph) if r[:2]==(6*D,244)}
    parents = {i for i,r in enumerate(graph) if targets.intersection(r[3:]) and r[0] in (3*D,4*D)}
    if not parents:
        print("no parents",D,flush=True)
        continue
    with TemporaryDirectory() as scratch:
        root = Path(scratch)
        (root / "rows.hpp").write_text(depth["header"](str(15*D-1)))
        exe = root / "sweep"
        run(["c++","-std=c++17","-O3","-DEX=5",f"-DSCALE={D}",
             "-I",root,here/"sweep.cpp","-o",exe],check=True)
        with depth["TABLE"].open() as graphfile:
            run([exe],stdin=graphfile,check=True)

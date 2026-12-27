"""Recompute final unit pairs. Request one of the supported scales."""
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
depth = run_path(str(HERE.parent / "depth/check.py"))
s = int(sys.argv[1])
if s not in (6,8,9,10):
    sys.exit("expected 6, 8, 9 or 10")
with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "rows.hpp").write_text(depth["header"](str(max(243,39*s+4*s//3))))
    exe = root / "six"
    for mode in ((1,0) if s%3 == 0 else (0,)):
        run(["c++", "-std=c++17", "-O3", "-DEX=5", f"-DSCALE={s}",
             f"-DBOUNDARY={mode}", "-I", root, HERE / "six.cpp", "-o", exe],
            check=True)
        with depth["TABLE"].open() as graph:
            run([exe], stdin=graph, check=True)

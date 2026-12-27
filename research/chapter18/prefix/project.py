"""Run the shared backward precision traversal on double-zero precursors."""
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
depth = run_path(str(HERE.parent / "depth/check.py"))
with TemporaryDirectory() as scratch:
    root = Path(scratch)
    (root / "rows.hpp").write_text(depth["header"]("243"))
    for s in (3, 6, 9, 12, 15, 18):
        exe = root / "project"
        run(["c++", "-std=c++17", "-O3", "-DEX=5", f"-DSCALE={s}",
             "-I", root, HERE / "project.cpp", "-o", exe], check=True)
        with depth["TABLE"].open() as graph:
            run([exe], stdin=graph, check=True)

"""Recompute safety at p=96 and the rise test."""
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

HERE = Path(__file__).resolve().parent
depth = run_path(str(HERE.parent / "depth/check.py"))
with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "rows.hpp").write_text(depth["header"]("431"))
    exe = root / "six"
    s = 12
    run(["c++", "-std=c++17", "-O3", "-DEX=5", f"-DSCALE={s}",
         "-I", root, HERE / "calc.cpp", "-o", exe],
        check=True)
    with depth["TABLE"].open() as graph:
        run([exe], stdin=graph, check=True)

from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
depth = run_path(str(here.parent / "depth/check.py"))
with TemporaryDirectory() as folder:
    root = Path(folder)
    (root / "rows.hpp").write_text(depth["header"]("262"))
    exe = root / "rise"
    run(["c++", "-std=c++17", "-O3", "-DEX=5", "-DSCALE=8",
         "-I", root, here / "rise.cpp", "-o", exe], check=True)
    with depth["TABLE"].open() as graph:
        run([exe], stdin=graph, check=True)

"""Overflow projection. Reuse the preceding chapter checker at two larger cutoffs."""
from pathlib import Path
from runpy import run_path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
DEPTH = HERE.parent / "depth"
tools = run_path(str(DEPTH / "check.py"))


def main(s):
    assert s in (6, 7)
    h = 4*s//3
    cutoff = 63*s+h
    source = (DEPTH / "depth.cpp").read_text()
    substitutions = [
        ("SCALE==4 || SCALE==5", "SCALE==6 || SCALE==7", 1),
        ("SCALE+1", "LIMIT+1", 1),
        ("<=SCALE", "<=LIMIT", 4),
        (">SCALE", ">LIMIT", 1),
        ("48*SCALE", "244", 1),
        ("q[0] = max(q[0],K-d);",
         "int cap = x == 63*SCALE ? K : min(x,63*SCALE);\n    q[0] = max(q[0],cap-d);", 1),
        ("q[1] = K;", "q[1] = cap;", 1),
    ]
    if s == 7:
        substitutions.append(("assert(!contacts.empty());", "assert(contacts.empty());", 1))
    for old, new, count in substitutions:
        assert source.count(old) == count, old
        source = source.replace(old, new)
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "rows.hpp").write_text(tools["header"](str(cutoff)))
        (root / "depth.cpp").write_text(source)
        exe = root / "depth"
        run(["c++", "-std=c++17", "-O3", "-DEX=5", f"-DSCALE={s}", f"-DLIMIT={h}",
             "-I", root, "-I", DEPTH, root / "depth.cpp", "-o", exe], check=True)
        with tools["TABLE"].open() as graph:
            run([exe], stdin=graph, check=True)


if __name__ == "__main__":
    if not __debug__:
        sys.exit("enable assertions")
    main(int(sys.argv[1]))

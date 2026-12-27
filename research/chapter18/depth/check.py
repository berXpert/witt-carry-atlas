"""All lengths below multiplier 54. Python 3.9+, C++17 and a 64 MiB stack."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory
import sys

HERE = Path(__file__).resolve().parent
PAIRS = HERE.parents[2] / "ternary/pairs"
TABLE = PAIRS / "pairs243.txt"


def screen():
    graph = [tuple(map(int, row.split())) for row in TABLE.read_text().splitlines()]
    assert len(graph) == 1954
    for d, e, z, x, y in graph:
        assert 1 <= d <= 244 and 1 <= e <= 244
        assert all(0 <= i < len(graph) for i in (z, x, y))
    margins = []
    for p, _, _, x, y in graph:
        if p % 2 or 9*p > 8*53:
            continue
        for j in (x, y):
            if graph[j][:2] == (3*p, 3*p):
                after_zero = graph[graph[j][2]][0]
                margins.append(9*p-2*after_zero)
    assert min(margins) > 0
    print("exception tests", len(margins), "least margin", min(margins))
    for s in (4, 5):
        depths = {graph[z][0] for _, e, z, _, _ in graph if e == 24*s}
        assert all(2*d != 63*s for d in depths)
        print("zero before unit", s, "possible doubled depths",
              *sorted(2*d for d in depths))
    print(flush=True)


def header(cutoff="64*SCALE"):
    # Reuse the audited scalar tables, shifts, error rows, cache keys
    # and backward precision rule. Keep the modulus at 3*243.
    source = (PAIRS / "shadow.cpp").read_text()
    head, marker, _ = source.partition("array<bool,K+2> active")
    assert marker and "K=p3(m),S=K,M=K*3" in head
    head = head.replace("K=p3(m),S=K,M=K*3", f"K={cutoff},S=p3(m),M=S*3")
    includes = "algorithm array cassert fstream iostream map unordered_map vector string"
    return head.replace("#include <bits/stdc++.h>",
                        "\n".join(f"#include <{name}>" for name in includes.split()))


def main():
    if not __debug__:
        sys.exit("enable assertions")
    screen()
    with TemporaryDirectory() as folder:
        root = Path(folder)
        (root / "rows.hpp").write_text(header())
        for s in (4, 5):
            exe = root / "depth"
            run(["c++", "-std=c++17", "-O3", "-DEX=5", f"-DSCALE={s}",
                 "-I", root, HERE / "depth.cpp", "-o", exe], check=True)
            with TABLE.open() as graph:
                run([exe], stdin=graph, check=True)


if __name__ == "__main__":
    main()

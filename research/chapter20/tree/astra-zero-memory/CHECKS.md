# Reproduction and scope

Work from this folder with assertions enabled. The checked inputs for this investigation are based at ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb. Python 3.9.6 and NumPy 2.0.2 were used here. Only the optional arithmetic census and control use GMP and a 64-bit C++17 compiler.

## Certificates

```sh
python3 jets.py
python3 certificate.py
python3 fibers.py
python3 frontier.py
```

* [jets.py](jets.py) checks the low scalar coefficients and the finite identities used in [the local proof](arithmetic.md). The all-index carry estimates and the interpretation of the identities require the mathematical argument.
* [certificate.py](certificate.py) regenerates the graph, checks prefix codes and live states, counts masks of length 15, verifies the spacing claims by finite closure and proves the row and logarithm inequalities. Use `python3 certificate.py --export /tmp/zero-memory.json` to save every block label, an example history, block destinations and the unminimized and minimized digit tables and minimized mask table. Entry is 0, sink is −1. The labels are nested arrays in the order used by [returns.py](returns.py). The first field selects the matching section of the proof.
* [fibers.py](fibers.py) verifies the two potential inequalities in [the overview](README.md) for every digit state and window. The all-mask table has 1,027,503 positive cells and the typical-mask table 1,028,416. A cell of weight zero need not be visited. The proof of the almost sure statement is separate from the integer checks.
* [frontier.py](frontier.py) reads the pinned graph only as a comparison. It checks the Git blob 4e7e2eb5ccf4d382018fd1a48ff948411ac02075, generates the shortest preimages of its states 470 and 472 and compares with the representatives in the supplied Chapter 20 external research note. All 56 shortest completions and 16 listed representatives (70 distinct), plus 1011111111, are in the new graph.

The product search follows all old paths, allowing the new component to enter an absorbing forbidden state. It visits 382,996 pairs. The first word certified by the old graph and omitted here is 1210012221112. Among common prefixes leading to 470 or 472, the two unresolved product pairs on the missing digits have witnesses 110210211022 and 110210122011. Thus a blanket substitution for those old states would exceed the scope of the short tests. The comparison uses neither the alleged missing probability mass nor hypothetical redirections as a proof.

## Optional integral ghost cross-checks

The chapter's [long.cpp](../replay/long.cpp) works by successive precision doubling, starting at 128 and requiring a nonzero coefficient by 65,536. At 1 it stores the square of the centered variable and doubles the printed order. For the formal comparison, [formal_source.py](formal_source.py) changes just the initial ghosts and the number of output places. Its input is $[x]$ and its pending suffix is the sum of its Verschiebung shifts. Both censuses share the same arithmetic engine. They are independent of the graph construction.

```sh
out=$(mktemp -d)
python3 formal_source.py > "$out/formal.cpp"
c++ -std=c++17 -O3 "$out/formal.cpp" -lgmpxx -lgmp -o "$out/formal"
c++ -std=c++17 -O3 ../replay/long.cpp -lgmpxx -lgmp -o "$out/long"
c++ -std=c++17 -O3 control.cpp -lgmpxx -lgmp -o "$out/control"
"$out/formal" 13 0 0 > "$out/formal13"
"$out/long" 12 7 35 > "$out/real12"
python3 audit.py "$out/formal13" "$out/real12"
python3 frontier.py --actual "$out/real12"
"$out/control" 220001 22212121111
"$out/control" 2201000 1101010110101
```

On Apple Silicon with Homebrew GMP add `-I/opt/homebrew/include -L/opt/homebrew/lib` to the compiler commands. OpenMP is optional for the breadth-first census. To compare against the external bundle as data, add `--archive /path/to/Chapter20-Dimension-One-Research-Replay.zip` to the frontier command. No external attachment is needed to regenerate the certificates or verify the terminal multiplicities.

[audit.py](audit.py) checks BFS labels, positivity, raw orders against $(10f,8f)$, and visible label predictions at all reached complete block boundaries with children. The formal table through depth 13 has 2,391,484 rows and 476,469 tested boundaries from 1,291 distinct states. Through depth 12 the two-place check covers 797,161 rows and 162,930 tested boundaries from 1,284 states. All comparisons passed, including every prefix in the supplied 70-word JSON. The 56 completions have terminal first orders 1000, 1120, 1140, 1340 and 1500 with multiplicities 8, 4, 4, 8 and 32.

SHA-256 of the uncompressed lines, including the root and final newline follows.

```text
87db5f76ad78e0db818377d6c5645edfae3e227eab04159bf8fe481ff756e5c2  formal13
628be3388786a7054ce3b546d9543c3a9e6418cfc7cc8e2dc0c273325792f0a4  real12
```

[control.cpp](control.cpp) uses the unshortened integral ghost update for every digit, including the final two. The fixed precision is 32,768 coefficients, with an assertion on every reported nonzero reading. For 251 at native width the first ten extension stops agree, then the raw pair is $(6192,4968)$. In contrast the 35 extension printed above passes every stop and ends at $(5360,4288)$. The first test is why the high entry inequalities alone cannot justify a universal continuation. See [Eight and zero §1](../Eight-and-zero.md).

These checks do not constitute a verification of every infinite preimage of a graph state. In particular the graph tests cover some transitions beyond the arithmetic census. No Lean theorem or independent review of the new rule set is claimed.

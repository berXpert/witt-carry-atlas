# Closing the 112 comparisons

These are the length-20 words unreadable from **every** state of new184. Run each from the tall entrance after 2201000. At stop 19 the graph gives T with label equal to the final sign. The missing test is the common order at this tie. The [route check](replay/route112.py) verifies this premise for every word. The [order check](replay/join112.py) compares the two unrooted orders at all 1,088 nonempty prefixes. The second place uses the even variable and records half the ordinary local order, so the integer comparison is twice the first column equals five times the second.

By [the T pair calculation, §2 and the contact test, §6](../astra-zero-memory/arithmetic.md), either following sign completes a pair with final order 3 and new label zero. Two zeros then yield contact state 15. Thus the repair adds 224 paths of length 23. This uses the common order only for the observed stop. It gives no general rule for untested ties.

The subset construction reaches 646,278 subsets, each with a return within five steps, and minimizes to 12,047 states. The integer comparison gives growth in [2.99991141688130, 2.99991141688131), hence **strict dimension above 0.99997312232 conditional on the arithmetic implications**. The [delay theorem](delay.md) concerns this graph and its four predecessors.

| Length | Unreadable from entrance | Unreadable everywhere |
|---|---:|---:|
|20|69,708|0|
|21|342,594|12,772|

The last column at length 21 involves 95 masks. At the entrance 1,233 masks lose some filling by then. Merge two dead siblings into their parent, recording the later death time. Among the 342,594 rejected fillings the delays from the last forced choice to detection are 0, 1, 2, 4 and 5 positions with multiplicities 324,024, 5,482, 704, 12,128 and 256. This is finite-horizon graph rejection. None of these counts measures genuine arithmetic failure.

## Replay

From this directory with Bash, Python 3, NumPy, a C++17 compiler and GMP development headers, use a fresh directory. The public replay checks the new graph as supplied and the public new192 control. For the three intermediate graphs, earlier orders, route derivation and full rebuild, first unpack the separate private Returns-35 replay into the same directory. No private archive is included here.

```bash
set -e
out=$(mktemp -d)
python -m zipfile -e ../signed-entropy/Entropy-729-replay.zip "$out"
cp replay/* "$out/"
if [[ -f "$out/out184" ]]; then python check_profile.py "$out"; else python check_profile.py; fi
python doubling.py
python waves.py
(cd boundary && python boundary.py)
(cd jets && python guard.py && g++ -O3 -std=c++17 second.cpp -o "$out/second" && "$out/second")
(cd "$out" && bash run112.sh)
python pressure.py "$out"
```

For the expensive regeneration run `(cd "$out" && DEEP=1 bash run112.sh)`. Default checks consume stored order tables and graphs and regenerate the omission lists. Deep mode recomputes both order tables using quick112. With the optional inputs it also rebuilds the preceding stage and the new graph. The original direct184 handles 48 words. For the other 64, quick112 reduces each recovered ghost slot i modulo the precision needed by the destination j, namely $3^{j+1-i}$ before the first cube. Agreement modulo a positive power of three gains at least one power per cube. The destination is needed only modulo $3^{j+1}$ to read the coefficient after division by $3^j$. Orders must occur strictly below the respective truncations. The two programs share the same ghost recurrence.

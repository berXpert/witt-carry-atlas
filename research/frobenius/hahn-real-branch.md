# The real Hahn branch passes degree 15

The [prior trace reduction](hahn-trace-reduction.md) concerned the 18 descendants of the six early branches over \(\mathbb F_9\). Here we check the omitted \(c=-1\) branch at the earlier degree-15 boundary. This result is conditional on the signed seed comparisons and is not a Lean theorem.

At \(c=-1\), the degree-two coefficient \(d\) solves \(d^3-d=1\). The polynomial is irreducible over \(\mathbb F_3\), so the three solutions are in \(\mathbb F_{27}\). Keep the same \(A,V\) basis, now using
\[
V^3=T^4(-1-A+A^2-TA+V).
\]
The factor \(V\) does not depend on \(d\). Use \(d^3=d+1\) as the third relation, with basis \(1,d,d^2\) of weight zero. After the earlier Newton step, write the degree-15 forcing coefficient
\[
[T^{116}]G_{15}L_{15}^3=C_0+C_1d+C_2d^2.
\]
The cube conjugates of \(d\) translate it by all constants in \(\mathbb F_3\), so the trace on \(1,d,d^2\) is \(0,0,-1\) from \(\mathbb F_{27}\). Over \(\mathbb F_{729}\) the absolute trace is \(C_2\), since the extension degree from \(\mathbb F_{27}\) is two. The actual result is stronger: **all three coefficients \(C_0,C_1,C_2\) are zero**.

The normalized constants at this boundary are therefore \(y_0=0,1,-1\) for each of the three \(d\) choices. The negative Hahn part is solved by the same telescoping sum over this perfect field. Thus the real branch contributes **nine distinct continuations through degree 15 already over \(\mathbb F_{27}\)**, or 27 total over \(\mathbb F_{729}\) together with the earlier 18. The [degree-123 calculation](real123/README.md) subsequently selected the three incoming branches with $j=1$ and found three new constants for each.

## Reproduce

Linux, Python 3.12, NumPy 2.3.5 and libgmp.so.10 were used. Run with assertions:
~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B research/frobenius/hahn_real_degree15.py --grid 321 401
~~~
This command regenerates both centered inputs. The optional seed cache can be reproduced by running `python3 -B research/frobenius/hahn_trace.py --dump-seeds > /tmp/witt-seeds-123.json` and passing `--seed-json /tmp/witt-seeds-123.json`. Official C++ centered audit and independent Python centered ghosts agreed on all 1,706 \(W\) and 474 \(Y\) nonzero coefficients. Diagnostics from the input generator go to standard error.

Both grids gave forcing \((0,0,0)\), with residual lower bounds \(321/2\) and 164. Vela also replayed with a separate zero-weight cubic reduction and the official centered C++ driver's degree-15 seeds at half-grid lengths 353 and 401. Both gave the same full coefficient, not just the same trace.

[The degree-123 runner](hahn_trace.py) replays the old residues \(1,1,-1\), then implements the cubic-quotient calculation described in the earlier reduction. A residual short of 3032 is not a degree-123 result. The three original traces and the new real branches at 123 are tracked separately.

# Recovering contact when the second order is clipped

Base `a6d738959f616d3bbec24ae5c1f994fda1218dee` · [Prediction](prediction.md)
at `814a055` · [All terminal readings](expected.txt) · [Short checks](verified.txt)

**Research argument with finite calculations.** Take all ties T with
$(d,e)=(6D,12D)$ and append `0211022` for positive leading sign of B
or `0122011` for negative, then 0011 or 0022. For either ending the
following sets of matching J include every length of T. The final
depth is $1134D$. The restriction to this continuation matters.

| D | Matching J | Stored records |
|---:|---|---:|
| 21 | 504 | 1,145 |
| 22 | 528 | 10,227 |
| 23 | 552 | 872 |
| 24 | 450, 468, 480, 504, 522, 540, 549, 576, 624 | 4,072,193 |
| 25 | 522, 600, 650 | 9,703 |
| 26 | 504, 624, 648, 676 | 81,271 |
| 27 | 648, 702, 720, 726 | 6,760 |
| 28 | 648, 672, 728 | 151,630 |
| 29 | 648, 696, 754 | 1,492 |
| 30 | 585, 600, 720, 780 | 447,944 |
| 31 | no starting tie | 0 |

At D = 27 this recovers [the previous result](../paths/README.md)
by requesting both child rows directly instead of substituting the
parent cube. Both calculations share the graph and traversal.

## Which incoming edges suffice?

The [archive](../spectra/README.md) records 244 whenever an order
exceeds 243. All second orders here overflow. By [safety](../minimum/README.md)
every desired T is safe, because $12D<864$. A safe zero ends
strictly above twice the first order, so T ends in a unit. Consider
its parent of orders $(p,q)$. The empty parent has insufficient depth.

* If the parent ends in zero then $q>2p$. The next first order is
  exactly $2p$, so $p=3D$.
* For a unit-ending parent, if $p<3D$ then cancellation forces
  $q=2p$. If $p\ge3D$ then $q\ge6D$. In either case applying
  [Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
  through $\min(3p,12D)$ shows that the second order equals $12D$
  exactly when $p=4D$. Indeed $P=\min(3p,2q)$ and all three bounds
  of that lemma hold with $n=\min(3p,12D)+1$.

Thus [check.py](check.py) retains every incoming unit from parent
depth $3D$ or $4D$ to label $(6D,244)$. At D = 31 none exists.
The [traversal](sweep.cpp) tests the actual child second order
through $12D$, requesting only up to the first nonzero term if it
occurs earlier. On a tie, it requests child A through $9D-1$ and
B through $15D-1$. The unit branch of `require` ignores the
parent second order. Reverse propagation and reuse follow the
[precision proof](../depth/README.md#why-the-search-covers-all-lengths).
The largest cutoff $15\cdot32-1=479$ lies below $H(11)=486$
for the common row modulus. A failed guard aborts the calculation.

## Why those readings decide contact

Orient by the trigger as in [18.12](../next/README.md).
Use $g=A+B$ and $E=B-A^2$ in these signs.
The two requests give g through $9D-1$ and E through $15D-1$.
This determines $H=E^3+g^7+g^5E$ below $45D$.
Strip $t^{36D}$ and compute the first nonzero term. A silent
comparison prints $27D$ with coefficient zero. All tests resolved.

For $o(E)\ge14D$ the [prior transfer](../paths/README.md) gives
$J=o(H)-18D$. For $12D<o(E)<14D$ only the first term is needed.
In the notation of 18.12 the term $g^4E$ leads in N since
$24D+o(E)<3o(E)$ and $24D+o(E)<39D$. Hence $r=N/g^5$ starts
like $E/g$. The comparison begins with $-r^3$ strictly below
$24D$. This is also the first term of $-H/g^3$, giving the
same rule. In both cases the normalized coefficient is
$-\operatorname{lc}(H)\operatorname{lc}(g)$. The matching signed
residual multiplies it by the final leading sign of B.

## Replay

Use Python 3.9+, C++17, GMP and assertions enabled. In this directory
run the following with a 64 MiB stack. The largest runs can take
several minutes.

~~~sh
set -eo pipefail
ulimit -s 65520
python3 -B check.py {21..31} | diff -u expected.txt -
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/atlas-clipped
python3 -B verify.py /tmp/atlas-clipped | diff -u verified.txt -
~~~

After each scale summary the columns are trigger digit, J, normalized
coefficient and T. To obtain shorter examples, [verify.py](verify.py)
tries deleting initial zeros and clipping internal zero runs at
lengths 1 through 8. It recomputes the orders, trigger and H directly
from integer ghosts at the same inclusive cutoff $15D-1$. Every
output row has a verified short example. No general rule about
deleting zeros is needed. This checks the inputs and comparison,
not the full final words. See also the [measurement comparison](windows.md).

### Limit of this sweep

The prediction included D = 32. That run terminated with SIGABRT
before producing a table. The inherited path and storage guards
abort silently, and no diagnostic identified the exact cause.
The spectrum at 32 is **open here**. No row above depends on it.
To retry only that scale use `python3 -B check.py 32` with the
stack setting above. The earlier [nontripled-scale argument](../next/README.md)
is a separate restriction on improvements for safe directed ties.

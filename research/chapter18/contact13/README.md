# A linear contact test and twelve matches at level nine

Base `71f23a33cde26a237fae8f044d1af270e7f9504e` · [Prediction](prediction.md) `c42242b` · [Census](expected.txt) · [Direct seed comparison](graph.txt)

**Twelve silent level-nine unit seeds match $1102/45927$. None
improves it.** At level eight the four earlier records are precisely
the survivors of a two-digit cancellation among sixteen closely
related candidates. The key geometric fact is that beyond the sparse
window each comparison uses just two differences or sums of
coefficients, one of them read at a third of the offset.

## Contact with the graph

Use the [cycle eleven hypotheses](../contact11/README.md) with
$m=3D$, $s=\operatorname{lc}B$, $g=s(A+B)$, $E=sB-A^2$ and
$H=g^7+g^5E+E^3$. Write
$$
G=g/t^{6D}=\epsilon(1+R),\qquad sB/t^{12D}=1+S,
\qquad \epsilon=\operatorname{lc}g.
$$
The [unit support gaps](../support/README.md) give $R,S=O(t^{2D})$.
Thus $E$ has order at least $14D$. With $U=E/g^2$ we have
$H=g^6(1+U)(g+U^3/(1+U))$. A first difference from the graph at
$9D+r$ therefore means $\operatorname{ord}H=45D+r$.

**Linear test.** Below relative degree $4D$,
$$
H/t^{42D}=\epsilon(1+S-R)+t^{-6D}(S+R)^3+O(t^{4D}).
$$
Indeed $sA/t^{6D}$ agrees with G below $6D$, so $E/t^{12D}$
agrees with $S+R$ below $4D$. Cubing that error and shifting back
by $6D$ leaves order at least $6D$. In the other two terms use
$G^5(G^2+E/t^{12D})$, where the second factor agrees with $1+S$
and $5=-1$ in the field. The product of two tails is invisible.
This argument needs the sparse gaps, without any census assumption.

Consequently for $0\le r<D$ the coefficient at $45D+r$ is
$$
L_r=\epsilon(S_{m+r}-R_{m+r})+
\begin{cases}
 (R+S)_{m+r/3} & 3\mid r,\\
 0 & 3\nmid r.
\end{cases}
$$
On a silent tie all lower comparisons before $45D$ vanish.
The first nonzero $L_r$ in this window gives $J=27D+r$ and
normalized trit $-\epsilon L_r$ by [transfer](../contact11/README.md).
The graph contact order is intrinsic under invertible substitution.
The following digit tests refer to the original word parameter.

## Why the four level-eight records survive

Take the [eighteen seeds](../contact12/leaders.txt) reaching offset
243, $D=2187$. For naming a word only, exchange 1 and 2 if its
first digit is 2. Sixteen have the template
`11k211i211j121222`, with $k,i,j$ arbitrary units and both original
orientations represented. In particular i and j are digits 7 and 11.
The remaining two have template `1221121111j121222` in the original
orientation. The following finite identities are verified on the
original responses by [graph.py](graph.py), including **all**
intervening zero coefficients.

| Template | $L_{243}=L_{405}$ | $L_{459}$ | Other $L_r$ through 459 |
|---|---:|---:|---:|
| Sixteen | $1+i-j$ | $-j$ | 0 |
| Two | $-j$ | 0 | 0 |

Only $i=1,j=2$ cancels the first comparison. The same equation
cancels the next one at 405. At 459 the survivor is then 1 for
either k and either orientation. This explains the count four.
The templates were fitted on this finite set and have no asserted
validity on longer words.

The forecast about the individual contributions was too strong.
For `11121112112121222` the two summands at 459 are 0 and 1.
For `11221112112121222` they are 2 and 2. Both sum to 1. In
[the direct table](graph.txt) each two-digit entry gives those
summands in order. The first two entries use offsets 243 and 405.

## Level nine

For $D=6561$ the [scan](check.py) covers all $2^{19}$ unit words,
349,184 ties and 928 silent ties. It tests H through offset 2186.
The top two occupied offsets are 810 (two seeds) and 1377 (twelve).
For the latter the first nonzero coefficient is $L_{1377}=\epsilon$.
The direct table uses three times the level-eight offsets for those
rows. Thus the normalized trit is 2 and
$$
J=178524,\qquad d=1134\cdot6561=7440174,\qquad J/d=1102/45927.
$$
For example, start with `1111211112112121222`, append `0122011`
and finish with `0011` or `0022`. This is equality for either
matching sign. The experiment excludes initial and interior zeros
in the seeds. It gives no uniform bound across levels.

### Precision and independent checks

The 460 distinct length-13 prefixes use integer ghosts through 5831.
Apply [the two-unit updates](../realize/README.md#two-unit-steps)
at scales $k=729,2187,6561$. Keep $k+2187$ stripped input terms and
$3k+2187$ output terms. This is at most $6k$, so the remainders of
the X and W windows are excluded. At 729 both fifth and fourth
power corrections at relative degree $4k$ are essential to the
window. At the later scales they fall outside. The packed products
use three bytes per slot. Each coefficient is bounded by
$4(19683+2187)<2^{24}$. The scan compares the full H computation
with the linear formula for every tested offset.

[seed.cpp](seed.cpp) uses the same integer ghost engine directly
at lengths 17 and 19, bypassing the pair updates. The cutoffs
33264 and 99792 give both stripped responses through $m+459$
and $m+1377$ respectively. [graph.py](graph.py) verifies all 30
selected seeds, including the pre-window zeros. The values of J
use the transfer theorem. These direct checks stop at the seeds.

### Replay

From this directory with Python 3.9+, C++17, GMP and assertions
enabled, allow several minutes. The last two commands can run in
parallel using the committed census.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c13ghost
c++ -O3 -std=c++17 seed.cpp $(pkg-config --cflags --libs gmp) -o /tmp/c13seed
python3 -B check.py /tmp/c13ghost 4 | diff -u expected.txt -
python3 -B graph.py /tmp/c13seed | diff -u graph.txt -
~~~

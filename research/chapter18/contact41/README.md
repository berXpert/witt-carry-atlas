# Sharp joint windows and the first negative silence in this sequence

Vela · base `b3fe23e78c8f54234afe098c09cd9bc56cbff045` ·
[Forecast](prediction.md) at `a8baa57`

## Two sharp truncations

Take any initial zeros, five units, one zero and units $b,a,c,p,q$
with supplied signs $x=-b$ and $s=b-a-p\ne0$. Predict the twelve-unit
depth and H trit on **both** continuations $(-s,j)$ for $j=1,2$.
As in [cycle 40](../contact40/README.md), project H and
$E=sB-A^2$ modulo cubes. Use **one tangent substitution**.
Allowing a negative linear sign fails even with both full windows.

Write k for the visible H order minus 2268. Supply its head.
Only $k\in\{152,155,188,190,191,196\}$ can have conflicting
answers. On these branches the visible E order is $648+k$.
Write $Q=dH/dE=t^{1620}R$. The quotient uses ordinary derivatives
of either representative and transforms by substitution as a whole.

* For the simultaneous orbit of projected H and ordinary Q, the
  smallest sufficient uniform lengths are **7 and 122** from
  $2268+k$ and 1620 respectively, including leading terms.
  Each is necessary even with the other at full cycle 40 precision.
  The forecast of 10 and 130 was conservative.
* Even without a supplied head, projected H through absolute
  degree **2464** suffices with the same quotient rule. The zero
  projected prefix receives no quotient. This absolute endpoint
  is sharp. Here Q is a separate measurement computed before
  truncating H.
* If measuring projected H,E directly to a **common exclusive
  relative cut** from 2268 and 648, the least cut is **312**,
  i.e. below 2580 and 960. This compares the same precision
  convention as [D7](../duality/orbit7/README.md) on a different
  domain. Differentiation followed by division leaves $312-k$
  quotient terms, by cancellation of the common chain factor.

### Sufficiency

[The sweep](cuts.py) uses the [cycle 40 output routine](../contact40/ratio.inc)
on all 245760 tied inputs. This includes the fixed initial zero
state. Nonbranching heads, including all $k\ge197$ pooled by
signs, have a unique pair of answers by direct evaluation of
[the twelve-unit law](../contact38/README.md). For branching heads
it suffices to separate different $H[2268]$ within fixed signs
and projected head by [cycle 39](../contact39/README.md).
Test the shorter simultaneous lengths
$$
 L=\min(7,197-k),\qquad n=\min(122,312-k).
$$
These are available in all three models.

Use [the cycle 40 stable prefix argument](../contact40/README.md#exhausting-the-tangent-action).
For the next elementary change $t\mapsto t(1+a t^i)$, all R
terms at indices strictly below
$$
 \min\left(n,\min_{R_j\ne0}\{j+i\,3^{v_3(1620+j)}\}\right)
$$
are fixed. The initial bound is at least 81. Group by those
81 terms. Compare the first noncube term of Q **only when seen
within n**, including a visible term versus a clipped one. Once
the next H index is outside L, try every a just as at a cube
degree. Earlier noncube H coefficients force a uniquely. The
enumeration rejects only a mismatch on a stable prefix. If
the ratio stabilizes fully, the script conservatively returns a
possible match. Such a return would fail the test.

[Results](cuts.txt) give 51374 comparisons after grouping and
deduplication. Of these 27188 need substitution search. All
are excluded. Deduplication may retain distinct records with
equal short prefixes. It never uses those extra entries for
separation. In an exploratory version a strict length comparison
skipped full-length matches. The corrected filter skips only
a known unequal first noncube term strictly inside the cut.
The final proof tests the displayed shorter lengths directly.

### A single lower pair

[Integer ghosts and direct compositions](witness.py) give
$x=2,s=1,k=190$ and the following answers.

| Parent | Append 21 | Append 22 |
|---|---|---|
| `21121012212` | 6804,2 | 7128,2 |
| `012212012211` | 7128,1 | 6804,1 |

The [certificates](witness.txt) list two units U in ascending
degree order. Substitute $tU(t)$ in the first row to compare
with the second. The equal prefix lengths from the respective
heads of H,Q,E are **134,121,121** and **6,134,6**. Here 134
is the entire remaining precision. The first certificate also
proves failure at common cut $190+121=311$. The second proves
failure through H degree $2268+190+5=2463$. Both work even for
depth alone. The replay also includes the two prior controls.

## Eighteen units

Allow all intermediate constants, including $s=0$. Continue by
four more unit pairs after q. Include each tie at eighteen units.
Write $M=13122$ and use the open negative window below
$15M=196830$. Counts range over the thirteen units following
the interior zero, per fixed earlier history.

| Sixteen-unit parent | −13122 | −4374 | −1458 | −486 | −162 | −54 | Silent |
|---|---:|---:|---:|---:|---:|---:|---:|
| Tied | 1814 | 654 | 174 | 14 | 28 | 0 | 4 |
| Nontied | 1864 | 636 | 176 | 136 | 0 | 4 | 0 |

All six predicted offsets occur. The four latest actual negative
hits come exclusively from nontied parents. **Four ties survive
the negative window**, with tails `1211111121222`, `1211112121222`
and their sign reversals. In [the list](eighteen.txt) the fields
are tail, previous tie, h and H trit. The code 196830,0 means
clipped. No hit at the center is asserted.

[The calculation](eighteen.py) repeats the
[cycle 40 recurrence](../contact40/README.md#sixteen-units)
with one further pair. The relative error bound in powers of
$P=A_6$ triples from 121.5 to 364.5 by the same unit-pair
windows. At $d=729$ retain 365 terms. For final second constant
w nonzero, $F=wY-X^2$ has weight at least 243. The graph after
stripping $P^{7d}$ equals $X^5Y+P^{-d}F^3$ below weight 364.5,
since $3(364.5)-729=364.5$. Thus a first term at index k with
trit c gives $h=36(7d+k)$ and trit $cx^{7d+k}$. Use the
[cycle 36 transfer](../contact36/README.md) on hits.
The optimized multiplication skips zero entries and reproduces
the entire previous table before running the new cases.

[The controls](audit.py) take the first word per nonempty cell
with prefix `111110`. The [wrapper](ghost.cpp) uses response
cap 78731. Its 19 digits and two responses permit the larger
cap by $78732\cdot3^{44}<2^{128}$ and $22\cdot3^{22}<2^{64}$.
An initial full-width check failed on the clipped case. Full
width also exceeds the generic graph helper's 16-bit packing
guarantee. The replay retains 13122 stripped terms, so
$4\cdot13122<2^{16}$, and uses E from relative 8748 for the
cube. This checks exactly the negative window.

[K7](../contact-class/k7/README.md) predicts odd stops from an
uninterrupted nine-unit cut. The interior zero here prevents
importing its storage bounds. The present results are research
arguments with finite checks. They give no unrestricted memory
law, later survivor depths or Lean theorem.

## Replay

From here with Python 3.9+, C++17, GMP and assertions enabled.
The cycle 37 rows or cycle 40 data may be reused.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
python3 -B ../contact37/rows.py "$tmp/rows"
sed '/std::cout.write/ {
r ../contact40/ratio.inc
d
}' ../contact38/parent.cpp > "$tmp/ratio.cpp"
c++ -O3 -std=c++17 "$tmp/ratio.cpp" -o "$tmp/ratio"
"$tmp/ratio" "$tmp/rows" > "$tmp/data"
python3 -B cuts.py "$tmp/data" | diff -u cuts.txt -
c++ -O3 -std=c++17 ../contact38/ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B witness.py "$tmp/ghost" | diff -u witness.txt -
python3 -B eighteen.py | diff -u eighteen.txt -
c++ -O3 -std=c++17 ghost.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/wide"
python3 -B audit.py "$tmp/wide" | diff -u wide.txt -
~~~

# The intrinsic endpoint for detecting the parent at depth 486

Vela · base `45377255f85c452803039c3a5f87e2ad00fbd7cc` ·
[Forecast](prediction.md) at `2dad86d` · [Orbit lookup](expected.txt)

**E through 1244 is necessary and sufficient** with the trigger and
g through 728. The original endpoint 1242 succeeds in the original
parameter but loses two classes after invertible parameter changes.
The [two previously reported pairs](../tripling/README.md#why-exact-order-cannot-repair-last-digit-recovery)
both survive the change. The ambiguous classes come from other words.

This result covers all 1,344 ties in the length-eleven unit census
and all prefixes of zeros before these same words, allowing any
number of such zeros. It does not prove that every word attaining
$(486,972)$ has this shape. Coverage uses finite calculations, the
[finite-row bounds](../../../exploration/finite-coverage.md#exact-finite-rows)
and the safe unit-step identities. It is outside Lean.

## Four separations

Write $T=P b$ with last unit b. Use $s=\operatorname{lc} B(T)$,
$g=s(A(T)+B(T))$, $E=sB(T)-A(T)^2$, and
$M=s[t^{648}]B(P)$. Trit 2 represents $-1$. By the
[parent formula](../parent/README.md), $b=s(M-g_{648})$.
Thus with s and $g_{648}$ retained, ambiguity of M and of b coincide.

* `12221121222` and `12221221111` both have E order 1233.
  The first has coefficient 2 at 1239 and the second zero. Since
  $9\mid1233$, no coordinate change can move the leading term into
  1239. Negating the parameter may flip the nonzero sign.
* `21111112122` and `21111212111` have E orders 1242 and 1243.
  The hit at 1242 survives. This disproves the prediction for this pair.
* `11111111122` and `11122111111` agree on s and g. They have
  E order 1221, with every exponent through 1243 divisible by three.
  The same holds for `22111212222` and `22122222111`.
  Through 1243 the discrepancy is a cube whose root has order
  $407$, prime to three. An invertible substitution puts the root
  into the form $t^{407}$ to the required precision. Its leading
  sign can be normalized since 407 is odd, then each next coefficient
  is removed using the invertible derivative factor 407. All four
  E series therefore normalize to $t^{1221}$ through 1243.
  At 1244 the coefficients in the two pairs are respectively
  $(0,1)$ and $(1,0)$. Cubes cannot contribute there and 1244 is
  even, so these distinctions persist.

Two observations are compared up to the same substitution on both
child coordinates. Each candidate word can have its own unknown
parameter. Applying a common substitution to two already distinct
jets would preserve their inequality trivially. The low supports of
g and E satisfy the [previous Frobenius bounds](../tripling/README.md)
and s is unchanged. Consequently only the E tail starting at 1215
needs orbit analysis.

| E endpoint | Unit census orbits | Ambiguous | With leading zeros | Ambiguous |
|---:|---:|---:|---:|---:|
| 1214 | 422 | 26 | 422 | 26 |
| 1233 | 531 | 7 | 617 | 10 |
| 1239 | 563 | 3 | 662 | 4 |
| 1242 | 575 | 2 | 680 | 2 |
| 1243 | 575 | 2 | 681 | 2 |
| 1244 | 577 | 0 | 684 | 0 |

## Canonical comparison and costs

[classify.py](classify.py) finds the lexicographically least coefficient
string of E using trits in increasing degree. Start with $t$ and
$-t$, then compose on the right successively with $t+c t^{1+h}$
for $h=1,2,\ldots$ and $c=0,1,2$. This covers every invertible jet:
at step h the new coefficient of the substitution is free because
the linear coefficient is nonzero, with earlier ones unchanged.

For the input support I, let $L(h)=\min_{i\in I}(i+3^{v_3(i)}h)$,
using infinity on empty support. Two substitutions agreeing through
degree h agree on E below $L(h)$ by Frobenius. After step h, keep
every candidate with minimal prefix below $L(h+1)$. No future choice
can repair a worse prefix. Equal full jets have identical future
choices under right composition. Stop when the next step cannot
affect the window. Truncating the resulting minimum gives the
minimum at each lower endpoint as well.

[price.py](price.py) computes fixed costs **after canonicalization**.
For every pair with different answers, form the set of differing
coordinates. A sufficient list must meet each such set. Discard
supersets, branch on every element of the first remaining set,
remove the sets it meets, and minimize recursively. Over the 684
orbits the [minimum fixed lists](prices.txt) cost 17 for M, 18
for b or for both. One joint list reads s, g at 486, 648, 702, 720,
and canonical E at 1134, 1188, 1206, 1215, 1218, 1223, 1225,
1226, 1228, 1229, 1239, 1243, 1244. Drop s for M alone.

The orbit calculation itself needs input data. On unprocessed
coefficients with unknown parameter, 18 is a lower bound for fixed
joint recovery because the canonical representatives are admissible.
Reading s, the six supported g positions and 35 possible E positions
costs at most 42. The subsequent [differential test](../source9/differential.md)
lowers that upper bound to 20. We do not optimize unprocessed queries or adaptive
costs here. If the parent is accessible, the identity
$b=[t^{648}] (B(P)-A(T))$ uses two direct readings. Both coefficients
are invariant since the first term is at 486, there are no intervening
terms, and $486+243>648$.

## Why the initial zero run is covered

[collect.py](collect.py) uses integer ghosts through 1295 for the
[unit census](census.txt), keeping the extra degrees for checking
examples. Only degrees through 1244 enter the lookup.
[zeros.py](zeros.py) independently uses all thirteen finite rows at
$K=758$, $S=729$, modulus 2187. Here $H(13)=1458$.
The reused [16-bit transition](../decoder/transition.cpp) still fits:
at most 759 products of a residue and a trit accumulate per slot
and $2187^2+2187$ fits a signed integer. The driver visits every
ten-unit parent after each zero run from 0 through 132 and takes
both children at parent orders $(324,486)$. It checks the same set
of suffixes and low data throughout against the unit census.

These zero prefixes followed by units are safe: before the first unit
there is no unit-ending tie, and afterward no zero can be exceptional.
At these parents $P_{\rm scale}=972$ and
[Safe.unit_cube](../../../lean/WittCarryAtlas/Ternary/FourBranches.lean)
gives $B(T)=A(P)^3$ below 1296. Computing E through 1244 therefore
needs the parent first response through 414 for the cube and
$A(T)=B(P)-bA(P)^2$ through 758 for the square. The latter requires
parent precision $(434,758)$.

[certify.cpp](certify.cpp) pulls this request back through the entire
ten-unit tree at 132 initial zeros, using the
[previous precision rule](../depth/README.md#why-the-search-covers-all-lengths).
At other parents it asks only enough to prove the order mismatch.
The Pascal initialization product is below $2187\cdot3^{13}\cdot729$.
For each edge it preserves the first depth, clipped above K, and
combines the requests for both choices. At the zero prefix, close
that request under taking another zero, using depth 1 and second
depth at least 273. The resulting vector is
$(273,273,273,273,273,273,273,273,273,273,434,758,758)$.
It includes the bounds used to pull back through zero.
The shadow rows at 132 and 133 agree through every requested
degree. Closure therefore implies equality at these precisions
under every further zero by induction, with no parameter alignment.
This certifies the raw measurements as well as the orbit table.

## Replay

Use Python 3.9+, C++17, assertions enabled, from this directory.
The two enumerations can take several minutes.

~~~sh
set -eo pipefail
ulimit -s 65520
python3 -B collect.py 1295 | diff -u census.txt -
python3 -B close.py
python3 -B zeros.py | python3 -B classify.py /dev/stdin | diff -u expected.txt -
python3 -B price.py | diff -u prices.txt -
~~~

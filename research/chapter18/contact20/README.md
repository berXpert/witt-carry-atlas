# One seed at a time and the remaining derivative cancellation

Base `c03f0a53a48cd9db9d742a0dd8f3ce05bebee562` · [Forecast](prediction.md) `81babfb` · [Scan](scan.py) · [Histogram](expected.txt)

The [two-seed theorem](../blocks/README.md) requires a common
block. Testing each seed separately with the fixed suffix through
**ten inserted pairs** gives only powers of `2211` at equality and
no improvement. The last four rows extend the earlier aligned test.

| Pairs inserted | Silent blocks per seed | Matches per seed | Largest failing offset / target on seed 1 | Seed 2 |
|---:|---:|---:|---:|---:|
| 7 | 258 | 0 | 6/17 | 82/153 |
| 8 | 695 | 1 | 6/17 | 82/153 |
| 9 | 2188 | 0 | 6/17 | 82/153 |
| 10 | 6941 | 1 | 6/17 | 82/153 |

These fractions compare offsets, not normalized contacts. The result
is finite and uses the chapter's word windows. Single-seed rigidity
at arbitrary lengths remains open.

## How the delay resolves a short projection

Insert t before S = `112112121222` after `122211211`. On
`211112122` exchange digits in t and S. Orient the second seed
by negating its two responses. The sparse lists agree exactly,
so one enumeration suffices to filter both. For k pairs the target
is $51\cdot81\cdot3^k$. All 20,378 silent trials for k from 1 to
10 are evaluated separately.

Use the [centered row and error formulas](../blocks/README.md#the-row-and-its-valuation).
Pull back the graph row to the seed and let d be its common T-adic
order, with T denoting Frobenius. The seed jets through degree 459
give both centered series through 54. Their centered constants are
zero, and remain zero because the pair errors have positive order.
The negative slots are tested by sparse silence. For the nonnegative
part through $54\cdot3^d$, include all transported quadratic errors
as in the [endpoint calculation](../blocks/README.md#endpoint-check-for-the-errors).
A square of a tail through the required bound uses its first slot
twice or the first slot against one later slot. The cross factor
is $2=-1$. This gives 11,860 earlier hits and ten matches.

**Silence at this cutoff is inconclusive.** The remaining 8,508
tests all use the second seed. Its physical prefix is the first
alternating extension of `2111121`. After i further alternating
pairs at scale $h=81\cdot3^i$, the first departure uses the
first two digits of the delayed triple. Cut immediately after
these two digits. At the new scale $m=3h$ write the oriented
stripped responses as $x+t^mp,z+t^mq$. The last digit of the
triple is z, the new second sign. Hence
$$
 q+zx p=z t^m p^2+t^{-5m}u
$$
where u is the oriented raw first response after that last digit.
Indeed the first response subtracts z times the square of the first
row from the second. The [delay theorem](../delay15/README.md)
puts u at $16h+1$, so the last term starts at $h+1$ with nonzero
coefficient. The square starts no earlier than h. Its only possible
term through $h+1$ comes from the first sparse slot squared, since
the next slot is at $-m/9$ or later.

Let $(U,V)$ be the remaining graph row at this cut and j its
common T-adic order. The scan verifies $i+j=d$, $V_j\ne0$ and
$U_\ell=zxV_\ell$ from j through $j+i+4$. Higher powers send
even offset one beyond $(h+1)3^j$. Thus only the j term of
$V(q+zx p)$ matters in this positive window. There are no
nonnegative injections. For every later step at scale l, an
exponent k in its first output row satisfies $l3^k\ge3h3^j$,
and in its second output row $l3^k\ge h3^j$. These are checked
for every contributing monomial. The errors start at $l/3,l$
respectively, and the next possible offsets are at least
$5l/9,5l/3$ by the sparse square formula. They can therefore
contribute only at $h3^j$ through the cutoff. Adding their leading
trits to the square gives 482 hits there. In the remaining 8,026
the delayed term survives at $(h+1)3^j$. Both are strictly early.
This uses the special delayed word rather than extending the
original seed projection beyond its certified precision.

## A direct reduction of the strict derivative estimate

Here is a separate induction step for the [contact descent](../contact19/README.md).
Use stripped responses A,B at scale r, signs $x,\beta$ and
$D=t\,d/dt$, $d(P)=\operatorname{ord}DP$. Assume the two
preceding bounds at r and $r/3$ hold, namely
$\alpha=d(A)<5r/3-1$ and $\delta=d(A_{\rm prev})<5r/9-1$.
Take $r\ge729$. Write e,f for the previous pair, a,b for the
new pair, $U=B-aA^2$, $z=\beta-a$. For the new first row X,
the [pair formula](../cost19/README.md#the-inherited-comparisons)
gives below $5r-1$
$$
 DX=t^{2r}\{aA(A^2+bU)DA+bU DB\}.
$$
The omitted fifth power derivative starts at $4r+\alpha\ge5r-1$.
If $1+bz\ne0$, then $d(X)=2r+\alpha<5r-1$ since
$d(B)\ge5r/3-1$. Suppose $bz=-1$.

* For $\beta=0$, $b=a$ and $A^2+bU=aB$. Put
  $w=\operatorname{ord}B$. The preceding intermediate first row
  has derivative order $\delta$ by the strict gap at $r/3$.
  Thus $w\le3\delta$ and $\alpha=2r/3+\delta$.
  The [extended derivative estimate](../cost16/README.md#the-extra-derivative-precision-at-row-12)
  gives $d(B)\ge\min(4r/3+w+\delta,3r)$.
  To scale that calculation use its preceding order bounds
  $2r/3,4r/9,2r/9$, with the same scalar powers through
  10,16,32 and cutoff $3r<2311r/729$. The mixed derivative
  there starts at least at $8r/3+2r/9+\delta$, since
  $w\ge2r/3$. Hence the first product wins at
  $w+\alpha\le2r/3+4\delta<3r-1$ inside the braces.
* For $\beta\ne0$, necessarily $a=z=-\beta$, $b=\beta$.
  Set $F=\beta B-A^2=A^2+bU$. Then $\operatorname{ord}F\ge2r/3$.
  The preceding pair gives $d(B)=4r/3+\delta$ and
  $\alpha\ge2r/3+\delta$, strict if $f=-\beta$.
  Thus the second product wins unless $f=\beta$ and F starts
  at $2r/3$. In that tie, relative to the leading coefficient
  of $DA_{\rm prev}$, the leading factors for $DA,DB$ are
  $-ex,ex$. Substitution gives the combined coefficient
  $e(\beta [t^{2r/3}]F-x)$.

Thus only the branch $f=\beta$, $a=-\beta$, $b=\beta$,
$[t^{2r/3}]F=\beta x$ still needs a higher comparison to close
this induction. This reduction uses no new matching endpoint.
It does not prove the strict inequality at every scale.

## Replay

Run here with Python 3.9+, assertions and C++17.

~~~sh
set -eo pipefail
python3 -B scan.py | diff -u expected.txt -
~~~

The histogram records the reduced fraction and count separately
for the initial projection, boundary, delay and equality.

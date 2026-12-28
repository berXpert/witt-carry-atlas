# C14.92 · Minimum conductor at weight one

Vela · `codex/vela-14-cycle4` · base `9d9c92b8d38f5128412706124c38d364ac037da8`

The unique minimum for positive parameters in the weight-one search is
$$
 (\ell,p,n,q,r)=(13,227,1423,45127,710027),\qquad
 M=8\,533\,889\,103\,720\,620\,666.
$$
This is an original prime triple in the sense of the [archived local
tests](../../signed/fixedrank/family.gp). Its exact rank is two and
each signed degree is at least four by C14.52 and C14.74.
**The two degree-four trits are unknown.**

## Domain and completeness

Use the [triple equations and descent conditions](../../signed/fixedrank/README.md#an-infinite-rank-two-family).
Take distinct primes $\ell,p,q,r>5$ with $\ell\equiv5\pmod8$,
$(5/\ell)=-1$, $v_3(\ell^2-1)=1$, and positive $n$ prime to $6\ell$.
Write $m=\ell^3p\equiv7\pmod8$, $729q=m+16n^2$ and $72r=m+25n^2$.
Weight one replaces the large-mark congruence for $k≥1$, which would
exclude weight one. Both nonresidues modulo 5 are allowed, as in the
archive. The minimum is outside the narrower choice $\ell\equiv2\pmod5$.
This is no claim about the unrestricted Zywina family.

The discriminant before minimalization is $2^{14}q^3r^2m$.
The [dyadic change](../../signed/excessone/dyadic.gp) gives nonsplit
multiplicative reduction with discriminant valuation two. At $q$ the
valuation is three with additive reduction (the integral cubic reduces
to $x^3$), hence conductor exponent two since $q>5$. At $r$ there is
a double root at zero and a separate simple root. At $\ell,p$ the
nonzero double root is $45q/2$. All three primes are multiplicative.
All odd valuations here are below 12, so the models are minimal there.
This gives $M=2\ell p q^2r$ for the entire search.

The [GP enumeration](search.gp) uses the first archived conductor
$C=442007406363909630128846$ as an inclusive cutoff. Put $D=729^2·72C$.
The condition is exactly
$$
 2\ell p(m+16n^2)^2(m+25n^2)≤D.
$$
Its left side increases in each positive variable and exceeds
$2\ell^{10}p^4$. Bound $\ell$ using $p≥7$ and stop increasing $n$
when even $p=7$ fails. For each allowed $n$, solve
$\ell^3p\equiv-16n^2\pmod{729}$ and $\ell^3p\equiv7\pmod8$.
These give one progression modulo 5832. They imply the division by 72
since $25-16=9$ and $n^2\equiv1\pmod8$. Stop increasing $p$ at the
same cost bound.

The seven possible marks were 13, 157, 173, 277, 293, 317 and 373.
Of 4,287 candidates with admissible prime $p$, 89 passed all tests,
88 at 13 and one at 157. GP checked the actual conductor of every hit.
The archived triple was the last, leaving 88 strictly smaller.
The [reverse check](minimum.py) uses only Python integer arithmetic,
enumerating $\ell≤191$ and $p≤5866$ through the proposed minimum
(the same inequality with $\ell≥13$). It tabulates all square roots
for $n$ modulo 729, tests primes by trial division and recovers only
the displayed tuple. Thus a smaller or tied conductor cannot be hidden
by the original cutoff.

## Local certificate

For $m=498719$ the model has $A=-2030715$, $B=1025324429728$ in
$y^2=x^3+Ax^2+Bx$. The [replay](replay.txt) checks the global sign
$+1$, minimalizing scale two and the following data.

| Prime | Type | Trace | Rational Tamagawa number |
|---:|---|---:|---:|
| 2 | nonsplit I₂ | −1 | 2 |
| 3 | good | 0 | 1 |
| 13 | split I₃ | 1 | 3 |
| 227 | split I₁ | 1 | 1 |
| 45127 | III | 0 | 2 |
| 710027 | nonsplit I₂ | −1 | 2 |

Only 13 contributes to either weight. The split tangent and nonsquare
2 at 13 provide the first descent condition. The odd classes on the
isogenous curve must be 1 modulo 8 by the dyadic obstruction. The two
independent classes on each model in the [rank proof](../../signed/fixedrank/README.md#exact-rank-by-descent)
apply, and the I₁ prime supplies the image input with irreducibility at 3.
The two sections are smooth at 13 and pass the independent tests at 2
and 3. Thus the analytic lower bounds use the same comparison and
parity inputs as [C14.74](../../signed/excessone/README.md).

## Decision on both moments

For the [C14.88 projection](../family3/README.md), the nonsquares $B$
and $A^2-4B$ exclude cyclic 4-isogenies and extra rational 2-torsion.
Traces $0,-4,-4,0$ at $3,5,11,17$ provide an irreducible Frobenius
polynomial away from each candidate odd isogeny degree. The [period
argument](../family2/README.md#first-original-triple) still uses
Chi–Liu–Nie v2. The pre-minimal period lies between 0.00465233 and
0.00465234, so the earlier conservative lower bound still holds.

| Sign | Layer | Raw target | Signed precision | Updates |
|---|---:|---:|---:|---:|
| Minus | 2 | 6 | 6 | 262,915,388,946 |
| Plus | 3 | 10 | 20 | 788,746,166,838 |

At $J=14606410497$ the [budget](budget.py) checks the same error bound
below 0.02. The total drops from 239,341,095,227,664 to 1,051,661,555,784
updates. A dense array of eight-byte coefficients through $81J$ would
still exceed 9 TB. This count excludes generating those coefficients.
The replay stops at the bound for both signs. Neither a zero nor a unit
can be inferred from this cost. A smaller weight-one conductor in this
domain cannot improve the cutoff further.

## Replay

From the root with PARI/GP 2.19.1, Python 3.13.9 and python-flint 0.9.0 run

```sh
FLINT_PYTHON=python3 sh research/chapter14/family4/check.sh "$(command -v gp)"
```

The shell driver runs the original family and dyadic tests on the
minimum. The older family script reports a raw layer-three lower
bound of seven. The dyadic script strengthens the signed lower bound
to four. C14.88 reads saved Fourier accumulators for the two larger-family
controls and returns trits 1, 1, 2, 0. No Fourier inputs for the new
triple are assumed.

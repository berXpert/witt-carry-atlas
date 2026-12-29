# RR2 · Two planes obstruct cubic recovery at nine units

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Ghost census](ghost/README.md) ·
[Degree certificates](degree/README.md) · [Lean scope](formal/README.md) ·
[Moment replay](moments.py) · [Plane check](planes.py)

Base `dbd662114ccef16004c62f1a8eca14bbc39dd2f0`. The forecast was
committed at `3d0d5c2` before enumeration. Throughout, signs are supplied
and coordinates are those of the word. No change of parameter is allowed.

**Two pairs no longer suffice.** At opposite signs two histories can
agree through two pairs and have different contact. Three pairs always
decide it, but even four pairs leave two indicators requiring degree
four. Two disjoint affine planes describe the **entire** obstruction
to cubic interpolation in those sectors.

## 1. From words to measurements

All 512 nine-unit words have first slot $x=A_{162}$. The 352 ties
have $s=B_{324}$ nonzero. Read prefixes of the ordered pairs
$$
(A_{216},B_{378}), (A_{234},B_{396}), (A_{240},B_{402}), (A_{242},B_{404}).
$$
The [integer ghosts](ghost/rows.txt) agree with the sparse calculation
through its slot windows. The raw graph calculation uses parents through
485 and H below 1296. All depths are below 1215. At the prescribed
[Paper III entrance](../../chapter18/papers/III.md#2-transfer-to-the-final-word),
$J/d=(h-486)/30618$. This last step invokes the transfer result. We
did not expand the much longer final words.

| h | Tied words | Transferred J/d |
|---:|---:|---:|
| 1134 | 238 | 4/189 |
| 1188 | 78 | 13/567 |
| 1206 | 20 | 40/1701 |
| 1212 | 16 | 121/5103 |

For each fixed sign pair, k pairs give a formal space of size $9^k$.
Membership is checked there. Polynomial degrees below require correct
answers only at reachable points. A dash means histories disagree on
that indicator, so even an arbitrary function fails.

| Signs | k | Reachable | 1134 | 1188 | 1206 | 1212 |
|---|---:|---:|---:|---:|---:|---:|
| equal | 1 | 9 | 2 | — | — | — |
| equal | 2 | 30 | 2 | 3 | 3 | 3 |
| equal | 3 | 30 | 2 | 3 | 3 | 2 |
| equal | 4 | 30 | 2 | 2 | 2 | 2 |
| opposite | 1 | 9 | 2 | — | — | — |
| opposite | 2 | 39 | 2 | 4 | — | — |
| opposite | 3 | 44 | 2 | 4 | 4 | 3 |
| opposite | 4 | 44 | 2 | 4 | 4 | 2 |

For $(x,s)=(1,2)$ the words `212112222` and `221211112` both report
`0221` yet have depths 1206 and 1212. For $(1,1)$ even the first
sufficient prefix, k = 2, requires cubics. The [certificates](degree/expected.txt)
give the first conflict or an interpolant and matching lower bound for
each indicator. Under equal signs the third pair is determined by the
first two, with both coordinates of degree three. Under either sign
type the fourth pair is determined by the first three. Its A slot costs
degree three, refuting the forecast of two, and its B slot vanishes.

## 2. Exactly two tests for a cubic

Fix opposite signs. Multiply all coordinates by x to normalize to
$(1,2)$. At k = 4 take the following two planes, with $i,j$ free trits.
At k = 3 drop their last pair.

$$
P=(i,1-i,j,1+i-j,2-i+j,0,0,0),
$$
$$
Q=(i,2-i,j,2-j,0,0,0,0).
$$

**Finite criterion.** A function on the 44 reachable points has a
representative of total degree at most three if and only if its sum
on P and its sum on Q both vanish in the ternary field.

The first pair sums to 1 on P and 2 on Q, so the planes are disjoint.
[Direct checks](planes.py) find both planes inside the image. Restrict
a cubic to either plane. Each monomial then has at least one exponent
zero or one, so summation in that variable gives zero. The two constraints
are independent by disjointness. The rank of cubic evaluation is 42,
both by direct elimination and by the recurrence below. This proves
sufficiency as well as necessity. Each plane has six points at 1134,
two at 1188 and one at 1206. The two middle indicators therefore fail
the cubic test. Quartics span every function on the image.

## 3. Predicting the supported dual without listing histories

Here is the recurrence behind [moments.py](moments.py). Fix x. Group
intermediate states by the leading B coefficient $\beta$, including
zero. In each state retain the span of evaluation rows of reduced
monomials through degree five on the tail slots. Start at $\beta=-x$
with the single row (1) and no variables. Each unit pair $(a,b)$ maps
to $z=\beta-a$. Its tail map L is affine on this sector. With missing
slots zero and $Y_i=B_i+axA_i$ for positive i, it reads
$$
A'_1=A_1+a-bz^2,\qquad
A'_i=A_i+axA_{i-1}+bzY_{i-1}\quad(i>1),\qquad B'_i=Y_i .
$$

Pull target monomials back along L, reducing $X_i^3=X_i$. The degree
cannot increase. Apply each input row to those polynomials and span
the resulting rows over all incoming pairs at z. This works by induction
because evaluation after L is evaluation of the pullback, and linear
span commutes with taking the union of the images followed by span.
Only a row basis passes to the next step. No word list or multiplicities
enter. At the fourth step discard z = 0. Project columns to each
prefix, keeping increasing total degree. The pivot monomials through
degree d restrict to a basis in that degree.

**Why the cutoff suffices.** At every output the ranks at four and
five coincide. The degree-four image contains 1 and is closed under
multiplication by each coordinate, so already spans all functions on
the finite image. For a formal point outside it, take a degree-four
interpolant for the delta function of each image point. Their sum is
1 on the image. Either this equation fails at the candidate, or some
delta is nonzero there. Multiply that delta by a coordinate difference
separating the two points to obtain a vanishing equation of degree at
most five that fails at the candidate. Thus membership is exactly the
test that its degree-five evaluation row belongs to the predicted span.
Only extensions of accepted shorter prefixes need testing.

**Dual comparison.** For each d the kernel of the pivot-monomial sums
on these predicted points gives weights annihilating every allowed
reading. By [RR1](../README.md) these are the supported polynomials
of degree at most $2n-d-1$ on n coordinates, expressed by their values.
Separately, use the ghost points and expand the zero extension as a sum
of point masses. In each coordinate the coefficients of powers 2, 1, 0
are $-1,2p,1-p^2$ for a mass at p. Eliminate all terms of degree at
least $2n-d$. The replay checks equality of the two constraint row
spaces for degrees 0–5 at all 16 cuts. Above saturation the dual is
zero. See [ranks and dual dimensions](expected.txt).

This proves a recurrence for the stated sparse model. It provides no
uniform degree-five cutoff at later levels, and it cannot detect a
conflict inside a fiber without additional history data.

## Replay

Run [the RR2 checks](../../../CHECKS.md#chapter-19-rr2) from the
repository root. The general arguments use the Chapter 18 sparse
update. Finite comparisons and the Lean model have separate scopes.

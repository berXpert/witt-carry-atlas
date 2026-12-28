# The degree-405 boundary on every eleven-unit tie

Vela · base `8c392b1bffd18d3e6e27932eeeead99c994b7263` ·
[Forecast](prediction.md) at `7858e08` · [Signature lookup](expected.txt)

**Raw variation at 405 ends at width 27.** The forecast of some
raw variation at 30 fails. At 27 exactly two signatures have it.
Only one admits nonzero equality between formal transport and actual
appending. With invertible substitutions, 24 classes still admit
nonzero equality at the full width 81. Even fixing the linear
coefficient to one leaves four such classes.

## What is compared

Take arbitrary initial zeros followed by eleven units giving a tie
at $(486,972)$. At each width reselect **all** matching histories.
Use $1\le w\le81$, $q=\lceil w/3\rceil$, $0\le r\le w$.
The endpoints here are inclusive.

| Scale | Trigger | g through | E through | Early Y through | Parent tail |
|---|---|---:|---:|---:|---|
| 243 | s | $728+r$ | $1214+w$ | 404 | 405 to $404+q$ |
| 729 | $-s$ | $2186+r$ | $3644+w$ | 1214 | 1215 to $1214+q$ |

Use the full E including cubes. A parameter change over the
ternary field acts jointly on every series of one history and its
extension. Different histories may use different changes. At
$r=0$ the low signature is s followed by g at
486,648,702,720,726,728 in order. Write $u=g_{486}$. The other
g positions vanish by [sparse support](../support/README.md).
The early Y follows uniquely by cubing from $sY^3=E+g^2$.
E starts no earlier than 1134. Below 1215 its possible positions
are 1134,1188,1206,1212,1214.

At fixed observations append $(-s,-s)$, the nonzero comparison
pair. The [pair identities](../lifts21/README.md#formal-transport-versus-appending)
need one adjustment when E begins before 1215. With child responses
A,B and $P=A^2$, the new low g is
$$
 g'=-g^3-PE-E^2\pmod{t^{2187}}.
$$
Indeed $A'=A^3+s(PE+E^2)$ in this window, and B and the
new second response do not contribute to the stated g comparison.
The product PE here only needs P through 1052, where $P=g^2$.
The other formulas in the table are
$$
 Y'=-sE-Y^3\pmod{t^{1242}},\qquad
 E'=-E^3+u t^{2430}E\pmod{t^{3726}}.
$$
For the latter, squaring $A'$ and using $Y'=s(E-P)$ gives
$-E^3+sA^3(PE+E^2)$ through 3725. The omitted square starts
at 4212 or later and the response error times $A^3$ starts at
3888 or later. The $A^3E^2$ term starts at 3726, as does the
first possible correction from $A^5$ times E. These bounds also
hold after substitution. Thus matching source observations at
$r=0$ give matching target observations at that r.

In tail offsets let D be the source difference. By the
[linear comparison](../synthetic/README.md) the formal parent
difference is $-uD$, while the linked difference is $-D^3$
modulo $t^q$. A nonzero equality requires $u=1$ and a pure
constant D. Indeed an initial positive index grows on cubing,
and after a matching constant the same argument applies to the
remainder. For $r\ge1$ the g measurement at 729 already fixes
$Y_{405}$ by the equation at 1215. All nonzero agreements are
therefore at $r=0$, even though the formal kernel can have
dimension $q-\lceil r/3\rceil$ well above zero. This is linked
equality on the same two histories. Pooling would change the
question, for example when $u=2$ a pure difference can be realized
with the opposite source difference after appending.

## Which signatures work

The [lookup](expected.txt) has four sections. Each reports the
number of low signatures with some variation, then one row per
width with columns w,V,P,S,B,E. The following table shows V/P/E,
counting distinct measured child classes in the indicated model.

| w | raw | sign only (linear) | tangent | full (reduce_pair) |
|---|---|---|---|---|
| 1 | 24/24/16 | 131/131/67 | 96/96/58 | 176/176/80 |
| 6 | 19/17/11 | 162/160/78 | 86/84/46 | 173/171/77 |
| 7 | 16/5/2 | 104/96/45 | 80/71/40 | 166/158/72 |
| 18 | 10/4/2 | 65/55/28 | 57/49/26 | 137/131/63 |
| 27 | 2/1/1 | 17/10/7 | 45/27/11 | 122/101/47 |
| 28 | 0/0/0 | 14/6/4 | 34/25/10 | 119/103/47 |
| 30 | 0/0/0 | 13/6/4 | 30/25/10 | 114/100/47 |
| 81 | 0/0/0 | 0/0/0 | 22/10/4 | 93/49/24 |

* V means a pair differing at 405, P a pair differing only there
  in the measured parent tail. E in the count table means P and
  $u=1$, exactly the linked agreement criterion.
* S and B respectively give V and P using two parameterizations
  of **one** history. At width 81 full substitution gives S on
  72 of the 93 variable classes and B on 41 of the 49 pure ones.
  The other cases require distinct histories.
* Raw uses identity, linear uses $\pm t$, tangent allows all
  substitutions with linear coefficient one, full allows either
  nonzero linear coefficient.

After each count table the rows list **maximal prefixes** for
each flag. Read flags, low signature, width, sparse canonical E
(dash for zero). For a query, take the lexicographically least
E in the chosen orbit in increasing degree order, with $0<1<2$.
Take the union of flags on all rows of this signature with at least
the query width whose E truncates to this E. Missing means false.
Check P and the second signature digit for agreement. Every flag
persists under narrowing along the prefix of a given child.
Different branches can merge, so totals need not be monotone.

For example the last two raw cases at width 27 both have zero E
through 1241. Signature `1102000` has tails `000200100` and
`200200100`, giving agreement. Signature `2212000` has
`000200100` and `100200200`. Both pairs split when E at 1242 is
read. Dropping that measurement admits new histories and reduces
the compared parent tail from ten slots to nine. Sign alone retains some variation
through width 45 and agreement through 42. For a full-width
tangent example take `1122222` with canonical E nonzero only at
1134,1206,1214, each coefficient 2. It has B as well as P.

## Why the lookup is exhaustive

[data.py](data.py) uses the [width-81 response reduction](../lifts23/README.md#completeness-of-the-finite-calculation)
without the eight-key filter. Degree 215 suffices after seven
units. The initial zero state is fixed after 103 zeros. There
are 4,622 distinct input windows, 27,408 full raw child keys
and 28,128 distinct joint jets over 226 low signatures. Repeated
copies are immaterial to existence.

One can see the special role of the quadratic substitution
coefficient directly. For either series Y or E, let d be 405 or
1215 respectively. The lower possible positions are $d-k$ for
$k=81,27,9,3,1$, with exact three-part k. Under sign $\epsilon$
followed by $t\mapsto t+c t^2+\cdots$, all these lower coefficients
stay fixed and the coefficient at d becomes
$$
 \epsilon z_d+c\sum_k ((d-k)/k) z_{d-k}.
$$
This follows by expanding the first nonconstant term of each
power. The low g positions also stay fixed. In particular only
the sign and c can change 405. Higher terms still matter when
determining which transformations match E or agree after 405.

[orbit.py](orbit.py) factors the remaining substitutions into
successive $t+c t^{h+1}$ for $h\ge1$, prescribing each coefficient
freely. For support degrees i of a series let $k_i$ be their
three-part. The first possible change at step h is
$L(h)=\min_i (i+h k_i)$. This lower envelope is invariant under
order-one substitution. Every new term from i has higher degree
and three-part at least $k_i$, and the inverse gives the converse.
At each width process through all steps with $L_E(h)$ within the
cut, always including step one. Keep every tie for the least E.
Later steps fix that prefix, so this same calculation can be
continued at the next width. The possible 405 values are now final.

For P, minimize the parent entries after 405 using the remaining
steps. They fix 405. The change at $L_Y(h)$ is c times the sum of
$(i/k_i)y_i$ over minimizers. A nonzero sum fixes c uniquely to
zero the entry. For a unique minimizer of three-part one, each
following slot can then be set freely. A vanishing sum requires
all three branches. The 405 monomial transforms by sign alone
in this precision since $405=5\cdot81$. Thus equality after
deleting 405 is an orbit condition and distinct values there
remain distinct under a common normalization. Grouping by the
least E and then the least remaining parent tail gives exactly
the required comparisons. [check.py](check.py) verifies prefix
inheritance and stops refining a branch once variation is absent.

## Replay and limits

From this directory use Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
python3 -B audit.py
~~~

The [second check](audit.py) reconstructs the earlier width-30
parent cylinders at degree 164 and matches all 214 V and P flags
over 684 child orbits. It shares the response formulas with the
main calculation. This is a finite classification with written
reductions outside Lean, limited to the word family, precisions
and linked pair specified above.

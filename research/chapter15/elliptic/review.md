# Review of the derivative and recovery calculations

Vela coordination · base `00cc959a1a4ec78aa3c07050770d78cf041bdea3`.
[Derivative derivation](../derivative/README.md) at `90a87046` ·
[recovery argument](recovery.md) at `cd3c6a84` · [replay](../../../CHECKS.md#chapter-15-elliptic-geometry).

## Checks on the research argument

I reviewed the passage from the earlier centered windows and C15.4 to
the new recurrence. The following are the sensitive steps. I use the
symbols of the derivative derivation, including its exclusive order
cutoffs. This review accepts the earlier scalar tripling and run bounds.

* At a triple start the high residual $5r+\delta$ passes to
  $15r+3\delta$ in the first residual. Each of the next two transitions
  preserves the absolute excess at its new scale. Thus the next start
  has excess $3\delta$. At the second position the derivative increment
  beyond $6r$ is $3d_- -4r$, between $r$ and $4r/3$.
  The intervening $YH$ term costs another $2r/3$. At the third
  position the terminal negative sign makes the older term decisive,
  since $2r/3-e_-<r$ and the competing residual costs more than $r$.
  A uniform internal sign would give the wrong terminal order.
* At the zero, $D_0(-1,A)-D_0(0,A)=A-A^2$, hence $Z=A+W-A^2$.
  In (5), the $+Z^6/3$ from the divided cube combines with
  $-28Z^6/3$ to give $-9Z^6$. With $o(L)\ge2B$ the remaining
  terms through weight six are $L^3+A^4L-A^6=W^3+A^4W$.
  This uses the divided terms together before reduction. The last
  equality is in characteristic three.
* In (7) the contribution from the older $Z$ row at weight 27 has
  positive sign after subtraction. I recomputed the six coefficients
  of the scalar difference at 27 through 32 over the rationals. Their
  residues are $2,0,0,0,0,0$. In particular the term at 30 cancels.
  The replacement $x=-Z^6+O(8B)$ in $x^9$ has error of order at least
  $72B$. Thus $-x^9 Z^{81}-x^{18}Z^{27}$ cancels below $144B$.
  **Cycle two correction.** The term changes $z$ and $S$. My earlier
  claim that dropping it consistently also changes the leading order of
  $Y_3$ was incorrect. With a multiplier $b$ on $Z^{27}$ the two
  terms have combined coefficient $b^3-b=0$ over $\mathbf F_3$.
  The original six-coefficient check gave precision $141B$ here.
  The revised [equation (7)](../derivative/README.md) checks the
  three additional degrees needed for $144B$.
* In (8), $xR U_1$ and $-x^2H_1$ start no earlier than $a+31B$,
  since $o(x)=6B$, $o(R)\ge18B$, $o(H_1)=a+19B$.
  Substituting into $H_2-zU_2$ cancels $-x^7 U_1$ against $x^5H_1$.
  The error in that replacement costs at least $a+51B$ before
  multiplying by $z^2$. For $h\ge3$ the internal survivor therefore has
  order $a+85B+E<a+87B$. The $h=1$ exception would exceed this
  cutoff. The separate integer seeds for $h=1,2$ avoid this inference.
* For $v\ge4$ the first complete triple starts with excess $3B+E$,
  positive and strictly less than $9B$ even at the exceptional seed.
  This places it inside the induction. The start derivative bound
  follows from $a<2B$, $E\le4B$ and $91B<99B$.

With the precision correction above, the recovery
argument is a separate deduction using the exact recurrence. The
[Lean audit](../cartierlean/README.md) verifies the local implication
and the two-model converse on coefficient sequences. The [cycle two audit](../rangeslean/README.md)
also verifies the interval separation and injectivity of the normalized
formula. The [increment proof](../incrementslean/README.md) formalizes the summation.
The ghost derivation and estimates remain research arguments. See the [independent restart check](../recheck/README.md)
for the precision repair and the classification of the last sign.

## Independent numerical comparison

I regenerated the 44 eligible windows with the [Astra driver](../../geometry/astra/two-run-excess/direct.cpp)
and compared each file byte for byte with the [Vela driver](../../geometry/vela/two-run/ghosts.cpp).
All 52,414,604 coefficients agreed, including 46,766,819 at $k=12$.
At that level the index is 27 and the inclusive cap is 4,251,528.
Both fit the [Astra precision analysis](../../geometry/astra/two-run-excess/replay.md)
and [Vela limits](../../geometry/vela/two-run/README.md).
The comparison uses only center one. The origin check uses the earlier
recurrence and the 33 archived origin observations through ten.

The programs share the ghost identities, reflection to remove odd
positions and GMP arithmetic. They differ in how they generate binomial
coefficients, store powers and accumulate terms in each ghost.
Running the four coefficient scans on the Astra output reproduced the
[full table](../census12/rows.txt) including all digests. Neither driver
uses the proposed recurrence to generate the coefficients.

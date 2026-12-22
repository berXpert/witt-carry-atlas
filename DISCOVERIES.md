# Discoveries from formalizing Witt carries

[Research map](RESEARCH.md) · [Lean status](lean/STATUS.md) · [Open questions](OPEN-QUESTIONS.md) · [08.5 handoff](exploration/entry-sources.md) · [08.6 research](exploration/signed-cancellation.md)

The first research checkpoint covers milestones 01–04c at [5f66fa6](https://github.com/berXpert/witt-carry-atlas/commit/5f66fa6e129d6fa021df41bdae3e780f316d48cf). The most useful distinction concerns the two branches that exchange 12 and 13. Both reach a product of order 37. Only one keeps it as the first term of the next change.

## What the proof milestones established

| Stage | Finding | Source |
|---|---|---|
| 01 | Polynomial order is the lowest nonzero degree. A zero polynomial has infinite order. At a finite tie over the ternary field exactly one sign cancels. | [Order](lean/WittCarryAtlas/Algebra/Order.lean) · [Sign](lean/WittCarryAtlas/Ternary/Sign.lean) |
| 02 | The response depends on earlier coordinates. The padded inputs of a word and its zero extension coincide, but their readout positions differ. The empty ternary word gives $-X-X^2$. | [Response](lean/WittCarryAtlas/Witt/Response.lean) · [Experiment](lean/WittCarryAtlas/Witt/Experiment.lean) · [Empty](lean/WittCarryAtlas/Ternary/Empty.lean) |
| 03 | Appending a digit reduces to one Teichmüller carry. In base three, $A(wb)=B-bA^2$ for either nonzero digit. Unequal child orders characterize a **finite** tie. | [Append](lean/WittCarryAtlas/Witt/Append.lean) · [Recurrence](lean/WittCarryAtlas/Ternary/Recurrence.lean) · [Children](lean/WittCarryAtlas/Ternary/Children.lean) |
| 04a | A finite ghost table can certify coefficients of the genuine sum. At the parent 1 the child coefficients at degrees 4 and 5 are $1-b$ and $-b$. | [check_sound](lean/WittCarryAtlas/Certificates/Ghost.lean) · [branch_coeffs](lean/WittCarryAtlas/Examples/SmallWords.lean) |
| 04b | The first difference between two repeated continuations is governed by two pure powers and a higher mixed term. At prefix 10 the first difference is at degree 12. | [Siblings](lean/WittCarryAtlas/Ternary/Siblings.lean) · [Paired branches](lean/WittCarryAtlas/Examples/PairedBranches.lean) |
| 04c | The complete separation law includes the equality case. The zero children have pairs $(13,36)$ and $(12,37)$. An exact auxiliary-coordinate criterion characterizes the proposed order **and sign** rule for $d>e$. | [Zero continuations](lean/WittCarryAtlas/Examples/ZeroContinuations.lean) · [Difference row](lean/WittCarryAtlas/Ternary/Difference.lean) · [Criterion](lean/WittCarryAtlas/Ternary/ZeroPrediction.lean) |
| 04d | Both nonzero children of `10110` have $(26,36)$ and both of `10220` have $(24,36)$. The two sibling pairs first differ in their $B$ coefficients at degrees 52 and 48 respectively. | [Next pairs](lean/WittCarryAtlas/Examples/NextPairs.lean) · [Sharp separation](lean/WittCarryAtlas/Ternary/Siblings.lean) |
| 04e | The unit update determines whether either repeated sign raises the first order past $6m$. Two comparisons one step earlier imply a simpler sign rule. Their general reachability remains open. | [Unit response](lean/WittCarryAtlas/Ternary/UnitResponse.lean) · [Predictor](lean/WittCarryAtlas/Ternary/RepeatPredictor.lean) · [Zero extension](lean/WittCarryAtlas/Ternary/ZeroSymmetry.lean) |
| 04f | For every prime and word, $A,B$ are nonzero and have finite positive orders. Both highest coefficients are $-1$. | [Nonvanishing](lean/WittCarryAtlas/Witt/Nonvanishing.lean) · [Sibling corollaries](lean/WittCarryAtlas/Ternary/FiniteSiblings.lean) |
| 05.1 | The normalized residuals are suffix ghosts on actual lifts. Every difference coordinate and two-step discrepancy has finite positive order. | [Residuals](exploration/residuals.md) · [Proof map](lean/STATUS.md#milestone-051-results) |
| 05.2 | Both ternary scalar cutoffs and the exact second surviving exponents hold for either sign, including the exception at $r=2$. | [Boundary](lean/WittCarryAtlas/Ternary/ScalarCoefficients.lean) · [Sharp bounds](lean/WittCarryAtlas/Ternary/ScalarBounds.lean) |
| 05.3 | The signed run coefficient and both cancellation equivalences hold for every normalized ternary word. The induction controls every normalized difference ghost. | [Run law](lean/WittCarryAtlas/Ternary/RunLaw.lean) · [Internal powers](lean/WittCarryAtlas/Ternary/InternalPower.lean) |
| 05.4 | Strict rise implies $8d\ge9W$. The exact signed digit test classifies equality. Positive powers of three require at most $2k-2$ nonzero digits for exponent $k$. | [Gap](lean/WittCarryAtlas/Ternary/RunBlocks.lean) · [Powers](lean/WittCarryAtlas/Ternary/RunPowers.lean) · [Boundary](lean/WittCarryAtlas/Ternary/BoundaryDigits.lean) |
| 05.5 | The narrow interval consists exactly of long opposed words. Both ratio families occur at every positive index. All orders there are even. | [Comparison](lean/WittCarryAtlas/Ternary/OpposedOrders.lean) · [Classification](lean/WittCarryAtlas/Ternary/OpposedRatio.lean) · [Construction](lean/WittCarryAtlas/Ternary/OpposedIndices.lean) |
| 06.1 | Exact first scalar tripling discrepancies, lift transport and unconditional carry states for every prefix. | [Scalars](lean/WittCarryAtlas/Ternary/ScalarTripling.lean) · [Rows](lean/WittCarryAtlas/Ternary/RowAgreement.lean) · [Induction](lean/WittCarryAtlas/Ternary/CarryZeros.lean) |
| 06.2 | No adjacent cancellations at any tie. Exact signed returns, repeating blocks and counts inside unit runs. | [Transitions](lean/WittCarryAtlas/Ternary/RunTransitions.lean) · [Separation](lean/WittCarryAtlas/Ternary/NoConsecutive.lean) · [Returns](lean/WittCarryAtlas/Ternary/TieReturns.lean) · [Pairs](lean/WittCarryAtlas/Ternary/RunPairs.lean) · [Counts](lean/WittCarryAtlas/Ternary/TieCounts.lean) |
| 06.3 | Exact signed trapped returns, two-zero detectors and suffix counts from arbitrary prefixes. | [Rows](lean/WittCarryAtlas/Ternary/TrapRows.lean) · [Returns](lean/WittCarryAtlas/Ternary/GapReturns.lean) · [Test](lean/WittCarryAtlas/Ternary/TwoZeros.lean) · [Counts](lean/WittCarryAtlas/Ternary/GapCounts.lean) |
| 07 | Exact safe tie spectrum, divisibility before a first exceptional edge and persistent bounds after it. | [Scales](lean/WittCarryAtlas/Ternary/DivisibilityScales.lean) · [Windows](lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) · [Divisibility](lean/WittCarryAtlas/Ternary/SixDivides.lean) · [First exception](lean/WittCarryAtlas/Ternary/FirstException.lean) · [Witnesses](lean/WittCarryAtlas/Ternary/TieSpectrum.lean) |
| 08.1 | First exceptional depth at least 24. For all words with $e<2d$, six divides e through 72. | [Cutoff](lean/WittCarryAtlas/Ternary/FiniteCutoff.lean) · [Simulation](lean/WittCarryAtlas/Ternary/FiniteRows.lean) · [Checker](lean/WittCarryAtlas/Ternary/RowChecker.lean) · [Largest certificate](lean/WittCarryAtlas/Ternary/Coverage15.lean) |
| 08.2 | The first scale of 8/7 is 9. The safe strict band has a multiplier law and an exact three-source spectrum for $3\nmid m$. | [Witnesses](lean/WittCarryAtlas/Examples/ScalePairs.lean) · [Minimum](lean/WittCarryAtlas/Examples/MinimumScale.lean) · [Spectrum](lean/WittCarryAtlas/Ternary/ScaleSpectrum.lean) |
| 08.3 | Exact second-order spectrum, signed zero runs, and sharp continuation criterion after two zeros. | [Spectrum](lean/WittCarryAtlas/Examples/SecondSpectrum.lean) · [Zero tails](lean/WittCarryAtlas/Ternary/ZeroTail.lean) · [Crossing](lean/WittCarryAtlas/Ternary/ZeroCrossing.lean) |
| 08.4 | Exact sign balance, sharp two-zero windows, four signed choices and unit-pair populations. | [Balance](lean/WittCarryAtlas/Ternary/SignBalance.lean) · [Four branches](lean/WittCarryAtlas/Ternary/FourBranches.lean) · [Counts](lean/WittCarryAtlas/Ternary/RiseCounts.lean) |
| 08.5 | Exact opposite-sign entries, eight halving returns and signed counts at every length in the construction. | [Sources](lean/WittCarryAtlas/Ternary/EntrySource.lean) · [Returns](lean/WittCarryAtlas/Ternary/ReturnLaw.lean) · [Counts](lean/WittCarryAtlas/Ternary/HalvingCounts.lean) |
| 08.6 | The signed tie is reachable. Mixed returns approach weight four from above. | [Reduction](lean/WittCarryAtlas/Ternary/Reduction17.lean) · [Witnesses](lean/WittCarryAtlas/Ternary/Witness17.lean) · [Counts](lean/WittCarryAtlas/Ternary/Counts17.lean) |
| 08.7 | A high residual at 17/9 is isolated on an uninterrupted safe unit run. Finite coefficient tests control all future pairs. | [Isolation](lean/WittCarryAtlas/Ternary/Compare17.lean) · [Pivots](lean/WittCarryAtlas/Ternary/Pivots17.lean) · [Long test](lean/WittCarryAtlas/Ternary/FineTest17.lean) |
| 09.1 | The valuation estimate includes exponent $2^{r+1}$ even at denominators divisible by p. | [Bounds](lean/WittCarryAtlas/Witt/DoublingBounds.lean) · [Substitution](lean/WittCarryAtlas/Witt/PrimeScalar.lean) |
| 09.2 | For $p\ge5$ the first order doubles at each unit. Every first coefficient occurs equally often at a fixed order above one among the nonzero field elements. | [Doubling](lean/WittCarryAtlas/Witt/DoublingLaw.lean) · [Counts](lean/WittCarryAtlas/Witt/Population.lean) |
| 09.3 | Binary order three occurs only at the singleton interior. Order two has one free bit after the first one. | [Branches](lean/WittCarryAtlas/Binary/Branches.lean) · [Table](lean/WittCarryAtlas/Binary/CubicRows.lean) · [Counts](lean/WittCarryAtlas/Binary/Counts.lean) |
| 10.1 | Four rational blocks restore the open domain. The seed needs a separate endpoint check. The zero-tail law has an exact signed exception. | [Blocks](lean/WittCarryAtlas/Ratios/Blocks.lean) · [Families](lean/WittCarryAtlas/Ratios/Families.lean) · [Tails](lean/WittCarryAtlas/Ratios/Tails.lean) |
| 10.2 | Every central rational has a finite legal block program. A well-founded path proof gives a stronger odd-base budget. | [Reachability](lean/WittCarryAtlas/Ratios/Reachability.lean) · [Termination](lean/WittCarryAtlas/Ratios/Termination.lean) |
| 10.3 | All rational ratios at least one occur. The fixed ratios of single blocks admit a complete classification on the legal domain. | [Realization](lean/WittCarryAtlas/Ratios/Realization.lean) · [Arithmetic](lean/WittCarryAtlas/Ratios/Arithmetic.lean) · [Fixed families](lean/WittCarryAtlas/Ratios/FixedFamily.lean) |
| 11.1 | Reflection preserves every positive output and every difference coordinate at odd primes. The two local expansions agree in even degrees and have opposite signs in odd degrees. | [Reflection](lean/WittCarryAtlas/Geometry/Reflection.lean) · [Boundaries](lean/WittCarryAtlas/Examples/Reflection.lean) |
| 12.1 | Common exponent factors multiply the matched excess by their three-part. Equal signed order pairs can give different excesses. | [Precision](lean/WittCarryAtlas/Binomial/Precision.lean), [Examples](lean/WittCarryAtlas/Binomial/Examples.lean) |

The [recorded build and audit](lean/STATUS.md#verification) cover all public theorems, definitions and abbreviations. A zero prefix below the degree bound still supplies only a lower bound for the order.

## Two siblings, two mechanisms

[How 12 and 13 trade places](exploration/siblings.md) follows both branches through degree 13, then compares the sources of 36 and 37. It includes the exact separation law, the coefficient table and the role of the Witt difference row.

## Where the second responses separate

The [04d checkpoint](lean/STATUS.md#milestone-04d-results) is commit
`9de50844c0dcb3552e5c8c75ea473480b8e63666`. For every ternary word with
finite $d>0$ and finite $e$, Lean proves that $B(w1)-B(w2)$ first appears in degree $\min(4d,2d+2e)$.
Its coefficient is $-1$ except at $d=e$, where it is $+1$.
This makes the earlier agreement bound exact. It also explains why checking
only the digit-1 child through degree 36 suffices for each of the two pairs.
The general proof uses the 04b sibling identity and the first-coefficient
product rule. The examples use the 04c parent witnesses and two checked
tables. No new package or descending-word hypothesis is required. All
four predictions in the handover were confirmed.

## What the next experiment found

[Descending pairs and the first discrepancy from a cube](exploration/descending.md) studies $C-A^3$ in 960 selected words with $d>e$. In this sample the discrepancy first occurs at degree $7e/2$. The note derives a **conditional** explanation using a two-digit expansion checked by symbolic arithmetic. The one-digit identity in that calculation is now verified in Lean. The weighted two-digit discrepancy calculation remains outside the audit.

The remaining question is whether the needed input restrictions and order bound follow from reachability. Arbitrary Witt vectors allow freely prescribed difference coordinates, so the word hypothesis matters.

[Measurements](exploration/descending.csv) · [Reproduction instructions](CHECKS.md#research-checkpoint-04c)

## Predicting cancellation on two equal units

[04e](lean/STATUS.md#milestone-04e-results) was verified at commit
`ebafbe76a3d52740adc4427be620a0b33cf6069f`. For a word $z$ put
$x=A(z)$, $j=B(z)$, $u=C(z)$ and $K=j-x^3$. For either sign $b$,
the exact formula
$$
 B(zb)=u+bx^4+x^5-x^7-bx^8+bx^2j^2-x^4j
$$
recovers the earlier sibling difference independently. On repeating the
digit, the quartic terms cancel. Suppose $o(x)=m>0$, $o(j)\ge3m$ and
$o(u)\ge6m$. Only $u-x^2K-bj^2$ matters through degree $6m$.

- If $o(K)<4m$, both signs have first order $2m+o(K)$.
- Otherwise $o(j)=3m$ follows already from $o(K)\ge4m$. Both orders
  are at least $6m$, and $d(zbb)>6m$ exactly when $b=u_{6m}-K_{4m}$.
  Equal boundary coefficients mean neither sign cancels.

The [verified prefix `1110`](lean/WittCarryAtlas/Examples/NeitherSign.lean)
has $m=6$ and both coefficients zero. The words `111011` and `111022`
both have first order 36. Their first coefficients are $-1$ and $+1$.
The predecessor `111` has $(6,15)$, showing that qualifying prefixes
can arise without a predecessor tie.

### A sufficient explanation of the symmetry

Lean proves an exact zero transition for the whole difference row $r$,
$$
 r(s0)=\operatorname{shift}_1(r(s))+[A(s)].
$$
Write $(a,h,g,D)$ for the first four coordinates of $r(s)$. If
$o(a)=m>0$, $o(h)\ge2m$ and $o(g)\ge3m$, then $C(s0)$ agrees with
$D$ below degree $10m$. For $z=s0$, two predecessor estimates suffice
under the first two order conditions
$$
 o(g-a^3)>4m,\qquad o(D-h^3)>6m.
$$
They imply the order hypotheses for $z$ and the identities
$$
 C(z)_{6m}=h_{2m},\qquad K(z)_{4m}=-h_{2m}.
$$
Thus the repeated digit that raises the order must be the opposite
of the predecessor's cancelling sign when $e(s)=2m$. If $e(s)>2m$,
neither sign works.

**Finite evidence.** [The independent search](exploration/symmetry.py)
confirmed the symmetry and the predicted digit on all 960 selected inputs.
Among all 29,524 ternary prefixes through length nine, 3,504 qualified,
including 648 with both boundary coefficients zero. Accounting for overlap
gives 3,510 distinct qualifying prefixes. Every one had the predecessor
form above and satisfied both comparisons. [Reproduce the search](CHECKS.md#coefficient-symmetry-after-04e).

**Open.** Whether all qualifying words satisfy the symmetry is unresolved.
The new proof supplies sufficient conditions. Extending it needs a proof
of the predecessor form and the two comparisons, or another argument
for the uncovered cases. The [dependency notes](lean/STATUS.md#milestone-04e-results)
identify the required normalized row precision and the restriction on
using draft bounds before an exceptional step.

## The highest terms survive every cancellation

**Verified in [04f](lean/STATUS.md#milestone-04f-results).** Let $p$ be any
prime, $w$ any list of digits in $\mathbb F_p$ and $n=\operatorname{length}(w)+1$.
The highest terms and order bounds are

| Response | Highest term | Order at zero |
|---|---|---|
| $A(w)$ | $-X^{p^n-1}$ | $1\le d\le p^n-1$ |
| $B(w)$ | $-X^{p^{n+1}-1}$ | $1\le e\le p^{n+1}-1$ |

The [integral argument](exploration/nonvanishing.md) works at every
positive index of any constant digit sequence starting with 1. The
intermediate ghost terms have degree too small to affect the highest
surviving coefficient. It is $-1$ before reduction and remains nonzero,
including in characteristic two. Evaluation at zero removes the
perturbation even when the input coordinates are polynomials.

Consequently a strict rise for a normalized child is always finite.
Both ternary sibling separation formulas now take just the parent word.
Infinite order remains possible for general polynomials and 05.1 extends nonvanishing
to the higher difference coordinates of normalized words.

## Second zero and fourth coordinate

**Conditional on paper, separate from 04f.** Write $o$ for order at zero
and $(A,B,C,D,\ldots)$ for the ternary difference row. Assume $d>e$
and $o(C)>e$. The [04e identities](lean/WittCarryAtlas/Ternary/ZeroSymmetry.lean)
give $d_2=e$ and agreement of $B_2$ with $D$ through degree $3e$.
Thus $o(D-B^3)>3e$ is equivalent to **both** $e_2=3e$ and
$[X^{3e}]B_2=B_e$. Specifying the order alone loses the sign.

Under the [six input bounds](exploration/fourth-coordinate.md) for
$w=zbb$, $e=6m$. They give $o(C)\ge3e$ on a descending branch, enough
to transfer the discrepancy through $27m=9e/2$ to $B_2$ without the sharp
first-zero hypothesis. The boundary coefficient is
$x_m+[X^{27m}](H-v^3)$. Its predicted value $x_m$ needs the additional
comparison $o(H-v^3)>27m$.

**Why the comparison matters.** In the weighted formulas take $m=1$,
$b=1$ and formal input coordinates
$(x,j,u,v,L,H)=(X,X^3,X^6,0,X^{18},cX^{27})$.
Substitution in the repeated-digit formula gives $W=X^7$, while $G$
starts at $-X^6$. The weight-21 expression gives $C-W^3\equiv 2X^{21}$
through degree 21, so even $o(C)>d+2e=19$ holds. The degree-27
coefficient of $D-G^3$ is $1+c$. Taking $c=-1$ cancels it, $c=0$
gives the predicted sign, and $c=1$ reverses the sign at the same order.
An independent integer-ghost calculation through degree 27 also gives
$C=X^{23}-X^{25}$ to that precision in all three cases. To reproduce
it, start with the indicated row $r$ and reconstruct the suffix ghosts
by $g_0(y)=x$ and $g_i(y)=g_i(r)+3g_{i-1}(y)$. Recover coordinates
by triangular division, twice add $[1]$ and drop coordinate zero after
each addition. Then take the difference row and reduce modulo three.
These are unrestricted suffixes. Whether normalized words can realize
the exceptional inputs remains open.

**Finite evidence.** The [research checks](CHECKS.md#fourth-coordinate-and-consecutive-zeros)
reproduced all 960 selected rows. The predicted discrepancy coefficient
was positive in 478 cases and negative in 482. Four appended zeros gave
18 distinct first-step ratios and then ratios 3, 5 and 7. The
[silver-ratio matrix](exploration/silver-ratio.md) describes the proposed
first step only. Iterating it would contradict $d_2=e$. Further gaps
need the higher-coordinate estimates in that note. The all-word
estimates and the comparison at $27m$ remain open.

## Higher coordinates · Finite evidence

**Finite evidence.** The [fifth-coordinate study](exploration/fifth-coordinate.md) found $o(E-C^3)=9e$ in 1,040 descending words, including 80 additional words from the overflow portion of the length-ten graph. The two proposed earlier degrees $11e/2$ and $13e/2$ vanished throughout this sample. A symbolic calculation explains the result under explicit conditions on seven input coordinates. The sixth-coordinate observation uses a smaller sample of 214 words.

## 05.1 · Residuals and the entire difference row

**Proved for every prime.** For a word with readout index $n$ and
difference coordinates $r_j$, the [highest-term proof](lean/WittCarryAtlas/Witt/RowNonvanishing.lean)
gives
$$
 \operatorname{top}(r_j)=-X^{p^{n+j}-1},\qquad
 \operatorname{top}(r_{j+2}-r_j^p)=-X^{p^{n+j+2}-1}.
$$
Both polynomials have zero constant term. Thus even the discrepancies
$C-A^3,D-B^3,E-C^3,F-D^3$ have finite positive orders on every
normalized ternary word. A search that sees only zeros through a smaller
degree has a lower bound and a finite ceiling. It still needs more
coefficients to locate the first surviving term. The observations above
about $9e$ and $18e+3o(C)$ are independent of this theorem.

**Exact identities and a correction term.** For every appended digit,
[the vector proof](lean/WittCarryAtlas/Witt/Residual.lean) uses
Verschiebung to account for carries when shifting. On actual integral
lifts the normalized ghosts obey $a'_j=a_{j+1}-F_{j+1}(b,A)+F_j(b,A)$.
The [residual identification](exploration/residuals.md#exact-versus-independently-chosen-lifts)
also handles inputs with nonzero digits beyond the cut by subtracting
the input suffix ghost. With the same arrays at both cuts, the only
possible error in this recurrence is $R_0-u_n$ at row zero. This error
can be nonzero for independently chosen representatives. It is an
integral multiple of $p$ for compatible lifts. Higher rational rows may
have denominators divisible by $p$, so comparisons remain additive.

The spacing argument and reachability estimates remain open in Lean.

## From verified residuals to scalar estimates

**Finite evidence and conditional derivations.** The [sixth and seventh discrepancies](exploration/six-seven.md) were checked on 1,040 descending words. With $e=o(B)$ and $c=o(C)$ the sixth starts at $18e+3c$ with coefficient $-C_c$. The seventh starts at $81e/2$ with the same initial coefficient as the fourth discrepancy. The stronger sixth-coordinate formula passed through degree $30e$. The general hypotheses on reachable prefixes remain unresolved.

**Verified in [05.2](lean/STATUS.md#milestone-052-results).** Let
$D_r=F_{r+1}-F_r$, $b=\pm1$ and $q=3^s$. The following terms are
representatives modulo $3\mathbb Z_{(3)}$. The recurrence subtracts
$D_r$ when forming the next row.

| Scalar index | First surviving term | Second surviving term |
|---|---|---|
| $2s+1$, $s\ge0$ | $-bZ^{4q}$ | $-Z^{5q}$ |
| $2s$, $s\ge2$ | $bZ^{2q}$ | $-Z^{3q}$ |
| $2$ | $bZ^6$ | $-bZ^{10}$ |

A single [boundary identity](exploration/scalar-bounds.md#one-boundary-formula-for-both-parities)
explains the exceptional cancellation. For $3^r=tq^2$ the coefficient
at $3q$ is congruent to $-t+4t^2q/3$. With $t=3$ this vanishes at every
odd index. With $t=1$ it is $-1$ modulo three for $s\ge2$. At $s=1$
the quadratic contribution instead cancels the linear one. The exact
coefficient at degree nine is $173586$, a multiple of three.

The independent test passed on 52,476 positive-degree coefficients
across both signs and indices 1–15. The theorems cover every positive
index. In particular the powers $27,81,243,\ldots$ occur as **second
scalar exponents**. Whether a given power occurs as the first order
$d(w)$ of a normalized Witt word remains a separate question. The signed run law below detects exactly when the predicted first degree is lost.

## A signed coefficient for every normalized ghost

**Proved in [05.3](lean/STATUS.md#milestone-053-results).** Read the
maximal nonzero runs in order. Start with $c=-1$ and replace $c$ by
$\mu(R)c^2$ for each run $R$. For odd length $\mu$ is minus the first
digit. For even length it is the first digit minus the sum of the
one-based even positions. All coefficients below $W$ vanish and
$[X^W]A(w)=c$. Thus $d=W$ exactly when every even run survives.
The coefficient can be zero. The run `11` cancels, `111` has one odd
run and survives, and in `1101` the zero fixes the cancelled run.

The proof obtains more information without unrolling the whole word.
Let $P$ and $c$ be the weight and signed coefficient of the runs already
closed by zeros. Let $R$ be the remaining suffix, of length $L$.
[`wordGhost_at`](lean/WittCarryAtlas/Ternary/RunLaw.lean) controls
**every** normalized difference ghost $j$ at $P H(L+j)$. Earlier
coefficients lie in $3\mathbb Z_{(3)}$. If $L>0$, the residue at the
bound is $\mu(R)c^2$ with the parity test changed to $L+j$ and the
sum still taken over the existing digits. If $L=0$, the residue is
$c$ at index zero and zero at all higher indices. These are statements
about normalized ghosts. Higher Witt coordinates require separate
control of the divided powers.

A nonzero digit ties the previous contribution only at the start of
a run or at an odd/odd split. In the latter case the earlier odd
multiplier squares to one. At a zero the previous higher ghost falls
strictly beyond the new bound. This explains why no estimate of the
size of an earlier cancellation is needed. The independent ghost test
matched all 88,573 predictions through length ten, with 31,730 zero
coefficients. The proof has no length limit.

## When a power occurs inside a carry

**Proved bounds and conditional displacement.** For $s\ge2$ and
$q=3^s$, the scalar update at an interior unit after $v$ with $2s$
digits remaining includes $+A(v)^{3q}$ after reduction of this term.
Its order $M=3q\,d(v)$ satisfies $2M\ge3W$. The analogous initial
source is $+X^{3q}$ with $4M\ge9W$. Hence $2d<3W$ suffices for both
sources to arrive strictly after the first response. This includes
every word attaining its weight. Other terms can contribute to the
same degree.

**Consequence for the proposed boundary family.** In $2(02)^j111$
the $j$ singleton runs precede `2111`, whose multiplier is $2-1-1=0$.
Thus $W=12\cdot2^j=6x$ for $x=2^{j+1}$ and the signed law forces
$d>W$. If the proposed formula $d=9x-3$ holds for every $j$, then
$2d=3W-6$. The family would approach the sufficient threshold from
below. This observation does not prove the proposed order formula
or sharpness for an individual source.

**Finite evidence and a conditional reduction.** The [internal power experiment](exploration/internal-powers.md) tested 797,161 normalized ternary words through interior length 12. All 2,657,205 tracked second terms of the even scalar rows arrived after the first response. The coefficients themselves can survive, vanish or change sign. The existing graph gives displacement for arbitrary lengths when the substituted source degree is at most 243.

Two short growth inequalities would explain the displacement for every exponent. The [three-digit boundary calculation](exploration/power-boundary.md) gives a proposed proof that the family $2(02)^j111$ has first order $9\cdot 2^{j+1}-3$, exactly three below its local bound. The inequalities and the unrestricted missing-power conjecture remain open.

## Growth over two and three digits

**Scale update verified in 07.** The [Lean proof](lean/WittCarryAtlas/Ternary/DivisibilityScales.lean) gives the unit update $(P,Q)\mapsto(3Q,P)$ before the first exceptional zero. The separate [growth argument](exploration/growth.md) connects the two-digit inequality to the strict zero-rise bound in both directions and derives both from the conjectured three-digit bound. This also explains why the ratio pairs $r,3/r$ arise. The unrestricted inequalities remain open.

**Finite extension.** The [gap check](exploration/growth-checks.md) gives $2d(wabc)\le9Q(w)-6$ for arbitrary length at $Q(w)\le108$, extending displacement of the selected internal powers through substituted degree 486. In the separate twelve-digit sweep 130 triples had a gap of exactly three. None of these growth findings has been added to the Lean theorem count.

## The exact 9/8 boundary

**Proved in [05.4](lean/STATUS.md#milestone-054-results).** For every normalized ternary word with $d>W$,
$$
8d\ge9W,\qquad 8d=9W\ \Longrightarrow\ 16\mid W\text{ and }18\mid d.
$$
If no two even runs have exactly one zero between them, $6d\ge7W$.
A pair contributes two factors of four to $W$. This arithmetic excludes
any power of three from the equality boundary. In the digit-count proof
it gives the strict inequality needed at the smallest borderline case.
For $d=3^k$ with $k\ge1$ we obtain $k\ge2$ and at most $2k-2$ nonzero
digits. The unrestricted missing-power conjecture remains open.

**Polynomial precision.** Both stronger windows in the [research calculation](exploration/run-boundary.md)
hold. The odd approximation extends strictly below $4T/3$ and the even
one strictly below $7T/6$, where $T=W(v)H(L+j)$ for the prefix $v$,
pending length $L>0$ and ghost index $j$. The even proof also works
for unfinished runs if the incoming ghost is retained. Factoring the
difference of squares in the field improves the error bound before
Frobenius multiplies the exponents. No product of arbitrary rational
ghost agreements is needed.

**Equality and opposing signs.** The [signed fold](lean/WittCarryAtlas/Ternary/Boundary.lean)
assigns zero to a nonintegral endpoint. A [second theorem](lean/WittCarryAtlas/Ternary/BoundaryDigits.lean)
characterizes equality directly by the first cancelled run and its
neighbors. With one cancellation and two eligible neighbors, the
two terms cancel exactly when the right multiplier equals the first
digit of the cancelled run. A second cancellation can give equality
only when it forms an eligible pair with the first. A third precludes it.
Every word strictly between $9W/8$ and $7W/6$ must have exactly one
cancellation and the two opposing contributions. The converse fails
for `12011021`, whose cancelled center has only two digits.

| Word | W | Endpoint residue | Lean conclusion | Computed d |
|---|---:|---:|---|---:|
| `11011` | 16 | −1 | $d=18$ | 18 |
| `11012` | 16 | −1 | $d=18$ | 18 |
| `12011012` | 64 | +1 | $d=72$ | 72 |
| `12011021` | 64 | 0 | $d=76$ | 76 |

**Independent checks.** The [regressions](lean/WittCarryAtlas/Examples/Boundary.lean)
establish the endpoint tests. [`order_12011021`](lean/WittCarryAtlas/Ternary/OpposedRatio.lean) gives the exact last order and sign +1. Integer ghost calculations give the final column.
The new twelve-digit sweep reproduced 79,772 equality cases in 797,161
words. Of 1,404 opposed cases, 224 landed strictly inside the interval.
All 9,841 polynomial windows through length eight and all 1,404 opposed
windows passed. The samples overlap. No graph or growth estimate enters
the proof.

## What survives after the two contributions cancel?

**Proved in [05.5a–c](lean/STATUS.md#milestone-055-results).** The [middle-run calculation](exploration/opposed.md) gives $19/16$ for an opposed word with a two-digit cancelled run. Opposition with a cancelled run of length at least four is equivalent to $9W/8<d<7W/6$. In this interval
$$
\frac dW=\frac{37}{32}-\frac{1}{16 f\,3^j},\qquad f\in\{1,2\},\quad j\ge1.
$$
The three even blocks supply a common even factor in the order and weight. This excludes every power of three in the open interval. The unrestricted exclusion remains open.

**What the comparison needs.** The [determinant proof](lean/WittCarryAtlas/Ternary/OpposedTransfer.lean) works even before imposing final balance zero. The word interpretation uses the cancellation and surrounding survival conditions. [`center_first`](lean/WittCarryAtlas/Ternary/OpposedOrders.lean) separates the incoming power from the first correction. The short case must retain degree $7P/2$ in the second response after the left separator, for left weight $P$. The raised input yields a [strict $59/48$ window](lean/WittCarryAtlas/Ternary/OpposedRight.lean), enough to retain the short result at $19/16$. The subsequent crossing bound is $81/64$.

**Independent checks.** All 1,404 opposed words through length twelve matched in order and initial sign. The [224 words in the open interval](exploration/opposed-224.csv) split 116, 104 and 4 across three ratios. An additional length-twenty example agreed at degree 53,944.

## Where indices four and five appear

**Proved in [05.5d](lean/WittCarryAtlas/Ternary/OpposedIndices.lean).** The [returning blocks](exploration/opposed-indices.md) and matrix commutators realize both choices of $f$ at every positive $j$. Lean proves the needed congruences by exhibiting polynomial matrix remainders. Forward powers supply inverses to finite precision. Inserting the resulting center in `12 0 C 0 21` gives an actual Witt word with first coefficient $-1$ for $f=1$ and $+1$ for $f=2$.

**Finite search.** The shortest centers reported at indices four and five have 20 and 24 digits, respectively. The general construction proves existence. It gives no minimality guarantee and does not require expanding millions of Witt coefficients.

## From 05.5 to cancellation spacing

**[Proved as a 05.5 corollary](lean/WittCarryAtlas/Ternary/PowerGap.lean).** Combining the gap, boundary and narrow-interval theorems yields $6d>7W$ for a hypothetical order $3^k$ with $k\ge1$. The [06.1 handoff](exploration/06-1.md) identifies the first extra weight excluded by the open interval.

**[Sharp scalar theorem](lean/WittCarryAtlas/Ternary/ScalarTripling.lean).** For $j=3m,3m+1,3m+2$, respectively, the [first scalar tripling discrepancies](exploration/tripling.md) occur at $9,21,27$ times $9^m$ for both unit digits. The representatives are $-1/3,-1,-1$ modulo $3\mathbb Z_{(3)}$. The first row illustrates why discarding negative valuations would change the answer. At digit zero the first degree is $3^{j+1}$ with coefficient $1/3^j$. The update subtracts these scalar terms.

**Why the middle case skips $18q$.** The [product estimate](lean/WittCarryAtlas/Ternary/TriplingProduct.lean) works directly with the factors at B and 2B, where $3^j=DB$, $3\mid D$ and B is a power of three. The other factors admit a uniform linear expansion with a controlled remainder. At $k=2B$, pairing $i$ with $2B-i$ gives an extra factor of three in their linear sum. In the middle class $B=3q$, so the term at degree $3k=18q$ disappears. This proof avoids enumerating triples of denominators. The two smallest indices use direct kernel checks at the multiples of three.

**[Unconditional row induction](lean/STATUS.md#milestone-061-results).** All four states propagate under zero and either unit. The normalized bounds include the first odd comparison at index zero in the special O case. If $2x=3h$, reading a unit aligns odd rows at $6h$. The new first order may exceed $4h$. In that case the even rows all vanish through normalized degree $4h$. No ceiling on an exceptional rise is assumed.

On entering O from E, `stateE.zero_windows` also gives the even comparison from index one through normalized degree $8h/3$ there. The [zero-gap argument](ternary/transitions/zero-gaps.md#lemma-for-the-higher-row-agreement) needs this earlier starting index. The spacing conclusions follow in 06.2. The zero-gap laws are verified in 06.3. The analytic reduction in 07 uses five comparisons instead of the full family induction.

**Independent computations.** [Tripling checks](exploration/tripling.py) passed for 841,434 signed coefficients through lower index 14. [Spacing checks](ternary/cancellation/verify.py) covered 1,456 nonzero extensions. Neither calculation supplies proof assumptions.

## Two cancellations across digit positions

**Paper derivation and finite checks, outside Lean.** At a single digit the second even-row power comes from the tripling discrepancy at index two. The [overlap calculation](exploration/power-overlap.md) isolates distinct contributions from the initial digit and the first interior unit that cancel at $M$ and $5M/3$, leaving $+1$ at $2M$. For the first example these degrees are 243, 405 and 486.

**Full prefix check.** For ten-digit words beginning with `01`, the complete prefix contributes zero at 729. All three final coefficients occur among the 6,561 completions. The [reproduction script](exploration/power_overlap.py) checks the signed prefix contributions independently of the full ghost calculation. The general missing-power question remains open.

**[Third contribution](exploration/third-term.md), outside Lean.** For prefixes 11 and 12, a third discrepancy removes the selected pair's term at $2M$ and leaves $20M/9$ for $M=3^k$, $k\ge7$. The longer prefix 110012 followed by either unit allows a fourth term to remove that degree for $k\ge11$. The control prefix 110021 reverses the sign. Including another pair of contributions shows why the choice of partial sum matters.

## Counting returns within a run

**[Proved in 06.2](lean/STATUS.md#milestone-062-results).** At every tie the two unit children share their second order. In R this order is $3d$. C cannot be tied. In E a tie forces $h<d$ and the child second order is $3h$. In O a tie forces $2d=3h$ and the child second order is $4d$. In particular $e'\le4d<2d'$ after cancellation. These implications leave the reachability of exceptional zero-ending ties open.

**Signed first returns.** R holds after any unit. In R throughout $3d\le2e$, either unit gives $e'=3d$ with the old leading sign of A. At a tie with trigger $t$, declining returns after exactly two units with trigger $-t$. Cancelling returns after exactly four with trigger minus the third unit. The block $[t,1,-t,1]$ therefore restores the trigger. Repeating it $n$ times gives exactly $n$ cancellations and depth $9^n d$.

**Counting distinct strings.** In R with $e\ge2d$, every pair of units triples the depth and ends tied exactly when the first unit did not cancel. All $4^s$ extensions by $2s$ units have depth $3^s d$. With $T_s$ tied endpoints this gives $T_{s+1}+2T_s=4^{s+1}$. The general solution distinguishes the two possible starting categories.
$$
3T_s=2\cdot4^s+
\begin{cases}
(-2)^s & e=2d,\\
(-2)^{s+1} & e>2d.
\end{cases}
$$
Every tied predecessor has exactly one cancelling digit. For a tied R start the fraction cancelling on the last digit of a length $2s+1$ unit extension is $1/3+(-1/2)^s/6$. Lean also verifies convergence for every positive rational tolerance. At positive even lengths the fraction is zero. Allowing zeros or mixing lengths gives a different sampling question.

**Independent checks.** The [direct ghost computation](exploration/tie_counts.py) passed all 1,897 cases across five stems. The overlap and third-term investigations supply no proof assumptions.

## After one and two zeros

**[Proved in 06.3](lean/STATUS.md#milestone-063-results).** Let $w$ end in a unit and set $d=d(w)$, $e=e(w)$ and $t=d(w0)$. A trap has $3d<2e<4d$. Each unit swaps the leading signs and takes the pair to $(e,3d)$. Each pair of units restores the signs and triples both orders.

**Exact escape and return.** From a trap every positive gap followed by a unit $b$ yields $(2d,4d)$ with trigger $b$. Repeating $b$ gives $(3e,6d)$ after one zero and $(5d,6d)$ after two or more. The leading signs of A come from the original B and A respectively. At $3e=5d$ the two responses agree through $5d$ exactly when those signs match, even for different choices of the repeated unit. Appending another zero and any unit gives the trapped pairs $(6e,18d)$ and $(10d,18d)$ respectively. Two short returns multiply both orders by 108.

The [coefficient proof](lean/WittCarryAtlas/Ternary/GapCoefficients.lean) uses the exact auxiliary-coordinate identity and the repeat formula from 04e. The comparison through $3e-2d$ can stop before $3d$, so a separate aligned mark proves the first term of $B(w0)$. A useful stronger bound holds for **any C state**. One further zero gives second order above $4d$ and auxiliary order above $8d$.

**Detecting the 07 threshold.** Write $v=w00$, $x=d(v)$, $y=e(v)$ and $m=\min(d(v11),d(v22))$. The [two-zero theorem](lean/WittCarryAtlas/Ternary/TwoZeros.lean) and [counts](lean/WittCarryAtlas/Ternary/GapCounts.lean) give the following complete comparison. Here $J_n$ counts length-$n$ unit extensions cancelling on the last digit.

| Condition | At v | Repeats | $(J_2(v),J_4(v))$ | $J_{2s+2}(v)$ | Limiting fraction |
|---|---|---|---|---|---|
| $2t<3d$ | $y>2x$ | $m>4t$ | (2,4) | $2T_s$ | $1/3$ |
| $2t=3d$ | $y=2x$ | Trigger gives $4t$, other repeat exceeds it | (1,2) | $T_s$ | $1/6$ |
| $2t>3d$ | $y<2x$ | Both give $6d<4t$ | (0,8) | $2H_s$ | $1/3$ |

The sequences $T_s,H_s$ are the tied and strictly high counts from 06.2. A rise forces $d=e$. Thus a failure of either repeat to cancel is equivalent to the exact exceptional-step predicate, also equivalent to $J_2(v)<2$. A finite family can recover the strict count S and boundary count Q from the probe totals A and B via $B=2A+8S$ and $2N=A+2S+Q$. The occurrence of exceptional steps remains open.

**Arbitrary prefixes.** For any positive split length $a$, count tied endpoints $t_a$ and strictly high endpoints $h_a$ after $a$ units. Then $J_{2s+1+a}=t_aT_s+h_aH_s$. In particular $J_{n+4}=2J_{n+2}+8J_n$ for all $n\ge2$.

**A local formula for the defect.** For any prefix $z$, let $L$ count its unit children with ratio below $3/2$. The [general defect theorem](lean/WittCarryAtlas/Ternary/FirstDefect.lean) gives
$$
J_5(z)-2J_3(z)-8J_1(z)=8(L-\mathbf 1_{\text{tie at }z}).
$$
At $z=w0$ the defect is zero without a rise. On a rise it is $16-8J_1(z)$ and the whole odd tail satisfies $J_{2s+3}(z)=4H_s$. The sign detects any rise. For 10110 the counts are $(0,0,16)$ at lengths 1, 3, 5. The depth rose from 12 to 13, below the exceptional threshold 18. This is a kernel-checked counterexample to starting the recurrence at one.

**Independent finite evidence.** The depth-12 scan reproduced all 29,040 trapped repeat checks. The [count script](exploration/gap_counts.py) passed 1,636 recurrence checks from length two, with 14 failures among 3,280 tests at length one. All 14 matched the first-zero rise law. All 6,560 two-zero probes were ordinary despite 118 first-zero rises. The boundary and strict formulas are implications proved without a witness.

## The safe tie spectrum

**[Verified in 07](lean/STATUS.md#milestone-07-results).** A word is safe when none of its prefixes has already crossed an exceptional zero. In particular, the first exceptional stem is safe. A unit-ending tie is a word ending in a nonzero digit with $e=2d$. Lean proves
$$
\{e(w)\mid w\text{ safe},\ e(w)<2d(w)\}
=\{3d(z)\mid z\text{ a safe unit-ending tie}\}.
$$
Every value on the left is divisible by six. Removing safety requires an additional argument. The global corollaries explicitly assume no exceptional steps, or equivalently the universal repeat or counting tests from 06.3.

**Why five comparisons work.** The [two scales](exploration/tie-spectrum.md#1-propagate-two-integers-first) are even. A unit sends $(P,Q)$ to $(3Q,P)$, and even an exceptional zero gives at most those values. The existing row-5 comparison is available through degree $48Q$ inclusive. This closes the induction for indices 0 to 4. At a safe unit-ending stem the comparison at index 0 gives
$$
e(w0)\ge3\min(d(w),e(w)).
$$
This estimate includes the first exceptional zero. At a newly risen E state the scale argument only requires $e>2h$. The stronger conclusion $e>2d$ for safe zero endings follows later from the comparison at the preceding stem.

**An explicit witness.** For safe $w=uab$ with $e<2d$, $e(w)=3Q(u)$. When $a=0$, u itself is unit-ending with $e(u)<2d(u)$ and the new second order is exactly $3e(u)$. The [construction](lean/WittCarryAtlas/Ternary/TieSpectrum.lean) realizes $Q(u)$ at a safe tie of length at most $|u|+2=|w|$. The allowance of two is sharp for general scale witnesses. For $u=1$, the scale is 4 and a shortest tie has length three. Conversely, declining at a tie of depth p gives $(2p,3p)$ in one more digit. For example the independent script takes 101101 with pair (26,36) to the tie 100121 with pair (12,24), then to 1001211 with pair (24,36).

**First exceptions and the cutoff.** Even $e'\le d'$ at a safe unit extension forces cancellation from a unit-ending tie of even depth p. At a first exceptional stem $h=d=e=3p$. The zero child has every positive row vanishing below absolute degree $3h$, with row 2 attaining this bound with the old B sign. Every suffix preserves $2d\ge3h$ and $e\ge3h$. A divisibility failure must therefore satisfy $e>3h$ strictly. If all first exceptional depths are at least H, the cutoff $e\le3H$ is inclusive for **any** H. The numerical choice 252 and its cutoff 756 await separate certification.

**Independent checks.** The [window scan](exploration/five_windows.cpp) covered 29,524 words with clipping at degree 729. All 19,682 unit-ending index-zero comparisons fit. Disagreements at the excluded endpoints at indices 0, 1 and 2 show why the inequalities are strict. The [witness script](exploration/tie_spectrum.py) counted 76,496 low cases through length 11, constructed 29,524 witnesses and checked 10,742 distinct declining continuations directly. The finite graph has 29 such second orders through 243. Replacing three times a tie depth by six times an attainable first order would miss 18, 54 and 162 in that graph. These finite calculations do not decide the unrestricted missing-power question.

## 08.1 · Testing the first exception with first orders alone

**[Verified for arbitrary lengths](lean/STATUS.md#milestone-081-results).** At every first exceptional stem $vb$, the three first orders at $v,vb,vb0$ have the form $p,3p,t$ with p positive even and $2t\ge9p$. A graph can exclude this pattern using just first labels. A clipped middle value is still a candidate. If the last value also overflows, the comparison remains unresolved. The [degree-five](lean/WittCarryAtlas/Ternary/SmallCoverage.lean), [degree-13](lean/WittCarryAtlas/Ternary/Coverage13.lean) and [degree-15](lean/WittCarryAtlas/Ternary/Coverage15.lean) proofs certify lower bounds 12, 18 and 24 on first exceptional depths. By 07, $e<2d$ implies $6\mid e$ through 36, 54 and 72 respectively, including equality at each cutoff. This leaves existence of exceptions and unrestricted divisibility open.

**How much must be stored?** [Run weight](lean/WittCarryAtlas/Ternary/RunLaw.lean) makes every row from L onward negligible through K when $H_{\rm run}(L)>K$. The implementation uses the larger scale $3^L$ to clear all remaining denominators directly. In a separate radix, a power's value at 1 bounds every nonnegative coefficient. This allows exact [digit extraction](lean/WittCarryAtlas/Ternary/PackedRows.lean) with modular reduction after each cube. Full-array comparisons catch a redirected edge between equal-label siblings. The degree-12 regression checks the return from overflow at `1022 → 10220`. A first-label overflow cannot justify dropping the rest of the array.

**Independent observations.** In the degree-15 [pilot](exploration/finite-coverage.md), six unit edges from depth 4 reached 12 and every one continued to 13 on zero. From depth 6 the observed unit-child depths were 12, 14 and 15. These counts describe the table. The proof needs only the edge inequalities. The projected graph at 240 leaves three unresolved stem cases for 756. Its coverage and the required block bounds still need certification.

**Exploration.** For an empty or zero-ending Z, write $m=d(Z)$ and $t=d(Zbb0)$ for a unit b. The [insertion conjecture](exploration/insertion.md) predicts $d(Zb0bb0)=\min(3t,8m+t)$. The sign should reverse only at $t=4m$. All 6,562 signed examples through prefix length eight agreed, including 104 ties. The unrestricted prefix version fails at Z = 12, b = 2. Neither observation enters the Lean proof count.

## 08.2 · The minimum scale of 8/7

**[Global minimum](lean/WittCarryAtlas/Examples/MinimumScale.lean).** For every genuine ternary word, $7e=8d$ implies $(d,e)=(7k,8k)$ with $k\ge9$. Two words attain equality. In the strict range $2e<3d<3e$ through $e=72$, the [only order pair](lean/WittCarryAtlas/Examples/ScaleClassification.lean) with both reduced entries prime to three is $(63,72)$. The smaller scales all have $e<72$, so persistence and the degree-15 certificate force safety there. At $e=72$ the factor of nine follows from arithmetic alone.

**[Signed witnesses](lean/WittCarryAtlas/Examples/ScalePairs.lean).** For safe $v0$, put $D=d(v)$ and $m=d(v0)$. If $3D<4m$, repeating either unit c after two zeros gives first order $2m+3D$ with the old A sign and second order $6m$ with sign $-c$. Exchanging 12 and 13 in D and m changes the first order by one and the second by six.

| Words in order | Pair | A sign | B signs in order |
|---|---|---:|---|
| 10220011, 10220022 | (63,72) | −1 | −1, +1 |
| 10110011, 10110022 | (62,78) | +1 | −1, +1 |

**[Safe-word theorem](lean/WittCarryAtlas/Ternary/ScaleNine.lean).** In the strict band, $3\mid d$ forces $18\mid d$ or $18\mid e$. Thus $9\mid k$ whenever $(d,e)=k(x,y)$ and both factors are prime to three. This works even if x and y share factors. The [source proof](lean/WittCarryAtlas/Ternary/ScaleSource.lean) uses the two scale updates to force a parent tie directly. It does not require a new graph. Divisibility of every multiplier by nine beyond the verified band cutoff remains conditional on safety.

**[Exact safe spectrum](lean/WittCarryAtlas/Ternary/ScaleSpectrum.lean).** For $e=6m$, $3\nmid m$ and $4m<d<6m$, the three sources in the [classification](exploration/scale-nine.md#5-exact-description-of-this-range) are disjoint and exhaustive. A one-zero source gives a multiple of 18. An unchanged depth followed by two zeros gives $5m$. A strict rise gives $d<5m$ and $d\equiv2m\pmod{18}$. Every construction permits both second signs even without the restriction on m.

**Independent experiment.** [Integral ghosts and graph checks](exploration/scale_nine.py) reproduced all four signed witnesses. The experimental graph through degree 243 gave 730 one-zero comparisons, 2,224 double-zero comparisons and 33 eligible pairs, split 11, 17 and 5. These counts do not establish coverage of that graph.

**Separate insertion research.** The [boundary calculation](exploration/insertion-boundary.md) studies the coefficient at degree $16m$ and a period-three Laurent coefficient. All 59,050 signed insertions through prefix length ten agreed with the original first-term prediction. Neither the insertion conjecture nor the large minimized graph is required by the 08.2 proofs.

## Insertion research · Two consecutive units

**Paper argument pending formal review.** For a safe unit-ending p of orders $(2s,3s)$, put $m=3s$ and let b be the first sign of $A(p)$. The [two-unit calculation](exploration/two-units.md) predicts the first difference of $A(p10bb0)$ and $A(p20bb0)$ at exactly $19s$, with sign b times the first sign of $B(p)$. At most one sibling can reach $8m$. In one class the barrier reduces to $d(pab)<4m$. At openings a term of degree $27s/2$ can interfere, with a further test at $13m/2$. The [signed scan](exploration/two_units.py) checked 13,790 parents and found 80 opening branches above this latter threshold. None reached $8m$. The general bound remains open.

## 08.3 · All second orders and the signed crossing

**[Exact spectrum](lean/WittCarryAtlas/Examples/SecondSpectrum.lean).** The missing positive second orders are exactly $1,2,3,5,7,9,11,13$. The exclusions use only the second labels of the verified degree-15 table. Neither safety nor the full paired classification is required.

**Two explicit families.** The [all-zero words](lean/WittCarryAtlas/Ternary/OddSeconds.lean) of lengths 0, 1 and 2 give signed second orders $(4,-1),(10,-1),(15,1)$. From length two each extra zero adds two and flips the sign. Every $3^j$ from 27 occurs as a second order at first depth one. The missing-power question about first orders remains open. Starting instead with a unit b and repeating 0b gives ties of depths $2,4,8,\ldots$. Positive zero runs realize odd multiples of those depths, and varying b gives **both signs at every even second order from four**.

**[The crossing](lean/WittCarryAtlas/Ternary/ZeroCrossing.lean).** In state R, including every unit ending, suppose $3d\le2e$. Write $\alpha,\beta$ for the lowest A and B coefficients. At two zeros the second order is $\min(3e,5d)$ except when $3e=5d$ and $\alpha=\beta$. At equality the coefficient at $5d$ is $\beta-\alpha$. Opposite signs give $\alpha$, while equal signs force a strict rise of undetermined size.

**A sharp continuation threshold.** Let $e_2,\beta_2$ denote the new second order and sign. The [higher rows](lean/WittCarryAtlas/Ternary/ZeroBounds.lean) vanish below $(2j+5)d$ for $j\ge2$, with coefficient $\alpha$ at $9d$ in row two. The next zero adds $2d$ and reverses the sign **if and only if** $e_2<7d$. Under this bound the same progression persists indefinitely. At $e_2=7d$ the coefficient at $9d$ is $\alpha-\beta_2$, ruling out the predicted sign even if the degree survives.

**Independent experiments.** The [signed checks](exploration/08-3.md#checks) verified 112 explicit constructions and 7,400 continuations. Among 64 stems through length seven on $3e=5d$, the 32 opposite-sign stems correspond to the 64 observed insertion survivors in this family. The 32 equal-sign rises had $e_2/d$ between $46/9$ and $49/9$, all below seven. These finite observations imply neither a universal frequency nor a bound on every rise. The insertion argument remains separate.

## Opposite signs at 5/3 · A sharp limit for nonzero continuations

**[Paper proof and finite seed checks](exploration/opposite-stems.md), pending review.** The 32 opposite-sign stems through length seven give 64 insertion branches, all below $8m$. The largest observed ratio is $355/54$ at `2111011`. Append any positive number of unit pairs to one of the stems before the tested suffix. The proposed bound then improves to $39k<t<118k/3$, with $m=6k$. A rational coefficient update prevents every low term from disappearing at once. At `11022` followed by `11` repeated $3^j$ times, the ratios approach $59/9$ from below. These results concern the specified stems and extensions. The universal barrier remains open.

## 08.4 · Which rises can persist?

**[Exact sign balance](lean/WittCarryAtlas/Ternary/SignBalance.lean).** At fixed length and fixed orders in the open band, switching the first digit of the last unit run exchanges the two sign classes of safe unit-ending words. It preserves the positions of the zeros. In particular, at $3e=5d$ exactly half have a strict rise after two zeros.

**[Two sharp errors](lean/WittCarryAtlas/Ternary/CrossingWindow.lean).** Fix a safe unit-ending crossing, set $k=d(v)$ and write $a=A(v),h=B(v),R=B(v00)$. For $2j<13k$ the coefficients of $R$ agree with
$$h^3-a^5-a^4h+2a^3h^2.$$
The first two corrections begin at $17k/3$ and $19k/3$ with signs $-\beta$ and $-\alpha$. This locates the next nonzero error beyond the proposed comparison for both sign classes.

**[Four choices](lean/WittCarryAtlas/Ternary/CrossingCut.lean).** For units $i,c$, the difference $B(vic00)-R^3$ agrees below $16k$ with
$$-ca^{12}h^2-ic a^{14}h-a^9h^4.$$
Dropping the quadratic contribution $-a^9h^4$ gives a wrong coefficient at $47k/3$ for every such parent. It cancels in the difference of the two choices of $i$ at fixed $c$, where the first coefficient is $c\beta$ in the order positive minus negative. Only one choice of the pair can give a ratio $\lambda=e(vic00)/d(vic)$ above $47/9$. Above $46/9$ every next unit pair resets the ratio to $46/9$. Below $46/9$ every pair preserves the ratio and sign.

**[Populations](lean/WittCarryAtlas/Ternary/RiseCounts.lean).** Count choices of $n$ unit pairs before the two zeros. Starting at or above $46/9$, the fraction $p_n$ strictly above it is $1/3+(p_0-1/3)(-1/2)^n$. At most $(1-p_n)/4$ of the next generation exceed $47/9$. At every safe unit-ending crossing, at least three quarters of each positive generation follow the signed progression and the lower limiting fraction is at least $5/6$. The progression can also hold above $47/9$, since its exact cutoff is seven.

**[Finite checks](exploration/crossing_pairs.py).** Through length eleven there were 1,680 crossings of each sign type. The alternative matching that negates run positions 1, 2, 4, 6, … fails at length nine. The words `111112012` and `111112021` both have $k=162$, but the respective orders of $h^3-a^5$ and $h^3+a^5$ are 828 and 830. The mismatches number 9, 10 and 71 at lengths 9, 10 and 11. Of 228 equal-sign parents with all four continuations tested, 52 had one branch above $47/9$ and 176 had none. The maximum observed ratio was $49/9$. For positive unit-pair extensions of the original 32 equal-sign stems the [series calculation](exploration/equal-stems.md) gives a proposed sharp upper limit of $16/3$. A universal bound below seven remains open.

## Opposite-sign stems · The original two series fail at length nine

**[Counterexample and repair](exploration/stem-rays.md).** At `110101102` the orders are $(108,180)$ and $h^3+a^5$ starts at 544, giving weight $1/3$ below the smallest allowed weight. Both suffixes stop at 4216 below 5184. Among 1,680 opposite-sign stems through length eleven, 1,266 admit the two rational series and 414 need extra rows. A finite principal-part calculation detects membership exactly. On paper the first unexpected weight persists under any unit pair at safe crossings, so failure of the representation gives a bound of its own.

**Correction to the series update.** The previous parameter substitution omitted higher terms of U. The corrected opposite-sign rule uses $P'=P/(1+iZP)-c$. It preserves both proposed sharp limits and changes the predicted orders after nine repeated pairs to 13,934,592 for the opposite-sign example and 1,888,596 for the equal-sign example. [Independent principal parts](exploration/stem_rays.py) agree with all 776 rational updates and all 136 obstruction transitions on each sign class. The 08.4 polynomial milestones are independent. Reachable entries with both series zero and the unrestricted insertion barrier still need further analysis.

## 08.5 · Short entries at 5/3 and eight weight-halving returns

**[Exact classification](lean/WittCarryAtlas/Ternary/EntrySource.lean).** For a safe unit-ending opposite-sign crossing, a final run of one or two units must follow exactly one zero. The source before it is unit-ending. Write $m,n$ for its orders and $\beta$ for the second sign. One unit requires $n/m=10/9$, gives $(2m,3n)$ and signs $(-\beta,\beta)$. Two require $n/m=6/5$, give $(3n,6m)$ and signs $(\beta,-\beta)$. Conversely both constructions work from every eligible safe source. The first digit is forced to be $\beta$ and either second digit works. Removing two final units preserves the opposite crossing whenever a unit-ending prefix remains.

**[The repeated branch](lean/WittCarryAtlas/Ternary/EntryDiscrepancy.lean).** Set $x=A(v)$, $y=B(v)$, $z=x+y$ and $F=y^5-bz^6$ at a two-unit source. For either unit b the discrepancy $D=B^3+A^5$ at `v0bb` agrees with $F^3-y^{12}z^3xy$ below $99m/5$. This needs no assumption on the two series. If $F$ starts at $6m+j$ with coefficient a, the candidate excesses are $3j$ and $8m/5$, with coefficients a and $-\beta$. At equality the coefficient is $a-\beta$. The later signed-cancellation investigation tests equality at longer sources. The highest degrees give $D\ne0$ for every word and $F\ne0$ for every unit b.

**[Eight returns](lean/WittCarryAtlas/Ternary/ReturnLaw.lean).** Put $k=d(w), J=o(D)-5k$ and $\rho=9J/k$. The blocks `101102`, `102201`, `201102`, `202201`, `011021`, `011022`, `022011` and `022012` all preserve safe opposite crossings. Both families also produce an opposite crossing if started at a safe equal-sign crossing. From opposite signs with $\rho<2/3$, every choice gives $k'=18k$, $J'=9J$. In the first family the coefficient at the boundary $\rho=2/3$ is $c(1-\alpha\lambda)$, where $\alpha,\lambda$ lead A and D. Above it the new weight is $1/3$. The second family allows $\rho<6$ for a repeated final pair and $\rho<2$ otherwise.

**[A degree-six starting certificate](lean/WittCarryAtlas/Ternary/HalvingSeed.lean).** The existing `11` witness suffices for `110101102`. At the pivot `1101` write $F=A,H=B$ and $y=B(11)$. We have $H=y^3+O(X^{20})$, and $y^{10}$ and $F^6$ match through degree 60. Frobenius gives $H^{30}-F^{54}=O(X^{546})$. The surviving correction $H^{28}F^4$ begins at 544 with sign one. The resulting pair is $(108,180)$ and $J=4$. The same argument works for all four choices of the two free signs at any eligible depth-five source.

**[Exact family and counts](lean/WittCarryAtlas/Ternary/HalvingCounts.lean).** From `110101102`, n blocks give $8^n$ distinct words of length $9+6n$ with
$$k_n=108\cdot18^n,\qquad J_n=4\cdot9^n,\qquad \rho_n=\frac1{3\cdot2^n}.$$
The weight tends to zero while the absolute excess grows. For positive n the terminal run lengths one and two are equally frequent. Within each class both first signs are equally frequent, and $\alpha_n\lambda_n=(-1)^n$. Thus the discrepancy sign is determined once the first sign and parity are known.

**Scope.** The polynomial theorems use the formal variable X and integer degrees. Membership in the two series, the corrected rational updates, the insertion comparison for the specified suffixes and the universal insertion barrier remain separate. No unrestricted safety hypothesis enters the construction.

**[Expanded check](exploration/entry_sources.py).** Predecessors through length eleven generated 440 one-unit entries and 17,104 two-unit entries. The latter split into 3,622 outside the lists, 6,741 with constant nonzero P and 6,741 with both series zero. All 64 return-window comparisons passed. Direct ghosts verified two iterations of `101102` through depth 34,992. The driver's guard rejects the cancelling sign at the source tie. An additional scan checked both signs at all 6,364 sources where $8m/15$ is integral and found no tie. This is finite evidence only.

## 08.6 · The signed tie at 8m/15 occurs

**[Integer ghost witnesses](exploration/signed-cancellation.md).** The words `10202111011` and `10202111021` both have ratio $17/9$. Appending `001222` gives sources of depth 3,240 with the same excess 1,728 and opposite signs of the comparison polynomial. After `022` the discrepancy begins at 63,504 and 63,585 respectively. For the latter crossing both complete insertion suffixes give first degree 460,161 with sign $-1$, below the barrier 559,872.

**[Signed reduction](lean/WittCarryAtlas/Ternary/Reduction17.lean).** For safe unit-ending inputs of ratio $17/9$ and depth $\ell$, the source comparison starts at $98\ell$ with coefficient $b\alpha\eta$. The two contributions at $294\ell$ cancel exactly for equal input signs. Set $z=A(u00)$ and $R=B(u)^9-A(u)^{17}$. The highest degrees imply $R\ne0$ for every word, even outside this construction. Below $297\ell$ the discrepancy agrees with $b(z^{243}R^3+z^{279}R)$. If $r=o(R)-17\ell<\ell$, the first term wins and $J=24\ell+3r$. The endpoint $r\ge\ell$ gives only a lower bound.

**[Why the delay is 81](lean/WittCarryAtlas/Ternary/SeedWindows.lean).** The kernel computes the difference row only through degree 45 at **102021**. At **10202111** it gives $A=X^{68}+X^{69}$ below 70 and $B=X^{72}-X^{81}$ below 82. Both powers $A^{18}$ and $B^{17}$ start with $X^{1224}$. Their coefficients nine degrees later are $-1$ and $+1$, so the difference starts at 1233 with coefficient $+1$ in the ternary field. The next pivot cubes that difference and gives $o(R)=3699$, or $r=27$. The final reduction cubes the excess again, giving $3r=81$. The control has $r=0$. The [fourth-depth comparison](lean/WittCarryAtlas/Ternary/Pivot17.lean) works for every safe unit-ending prefix with $d<e$, including $18/17$ where the earlier $10/9$ hypothesis fails.

**[Mixed returns](lean/WittCarryAtlas/Ternary/Family17.lean).** For m operations including n six-digit blocks, the completed word has length $20+2m+4n$, weight $4+1/(16\cdot2^n)$ and discrepancy sign $b(-1)^n$. The first digit of a block determines its length, giving [exactly](lean/WittCarryAtlas/Ternary/Counts17.lean) $\binom{m}{n}4^m$ different words per final sign. This counts the constructed family. Exhaustion of signed ties, the universal strict residual bound and the insertion barrier remain open.

## 08.7 · An isolated high residual at 17/9

**[Universal theorem on safe inputs](lean/WittCarryAtlas/Ternary/Compare17.lean).** Write $d=9k$, $e=17k$ and $R=B^9-A^{17}$. If $9o(R)\ge157d$, then after any positive number n of unit pairs,
$$9o(R')+5d\le157d',\qquad d'=3^n d.$$
The ratio can return only after an even number of units. Thus even two violations of the weaker bound $o(R)<18d$ on one uninterrupted run are impossible. This leaves the initial position open.

**[Derivative obstruction](lean/WittCarryAtlas/Ternary/Model17.lean).** Any model inputs of orders 9 and 17 give first-coordinate derivative order 33 after the first pair. The term $ch\,\partial h$ starts there. The other terms enter later. Thereafter the derivative of the second coordinate vanishes, and each new multiplier has order $26\cdot3^n$. This gives orders $13\cdot3^n-6$ and $157\cdot3^n-6$ for the first and residual derivatives. The residual therefore has a nonzero coefficient at $157\cdot3^n-5$. Earlier terms at multiples of three can survive too.

**[Polynomial parameter](lean/WittCarryAtlas/Ternary/Parameter17.lean).** A Bézout inverse of the unit part of $A^{15}$ gives a polynomial t of order k with $tA^{15}=B^8$ below $141k$. At high discrepancy $A=t^9$ below $13k$ and $B=t^{17}$ below $22k$. The precisions triple with each pair. A polynomial with a surviving coefficient at degree j has order at most jk after substitution.

**[Three pivots](lean/WittCarryAtlas/Ternary/Pivots17.lean).** The numerator update holds for all triples, even without a residual lower bound. The three pivot positions determine a unique triple, which updates by $(p-c,q-ip,s+i+p+iq)$. The four permutations give a directed graph of diameter four. For instance $(0,2,0)$ cannot reach zero in three moves. A sufficiently early surviving numerator term proves $\lambda<31/81$ for all future pairs.

**[Long test](lean/WittCarryAtlas/Ternary/FineTest17.lean).** Work with the cubes of both genuine responses. The model starts at $X^{27}+pX^{34}+sX^{36},X^{51}$. The change removes the fractional exponents. Below weight 498 the last correction in the numerator is $sB^{18}A^{21}$, distinct from the short correction $sB^{27}A^4$. For the nontriadic case the proof needs only $k\nmid 3^n j$ at every n. Every model order after substitution is divisible by k, so it cannot cancel that first error. In the exhausted case, nonzero p starts the derivative obstruction immediately. For zero p the model is the cube of a model of orders 9 and 17.

**[Computational scope](exploration/ratio-seventeen.md).** The search recovered 4,160 entries. Of these, 3,744 are already below $7/27$, 408 higher entries have a nontriadic first error and eight exhaust the comparison. In particular, the words **10201020101222011** and **10201020101222012** have depth 1,728 and excesses 576 and 448. The respective pairs $(p,s)$ are $(0,-1)$ and $(-1,-1)$. Direct ghost coefficients and truncated division confirmed both cubed coordinate windows for all eight. The search and the individual coefficients have no role in the Lean proof of isolation.

## 09.1–09.2 · The last unit controls the first coefficient

For primes $p\ge5$ the earlier carries vanish modulo $p$ through the degree needed for each new step. Tracking every positive row $r$ through degree $2^r d$ closes the induction for an arbitrary number of digits. Only the newest correction contributes through degree $2d$. A zero preserves the first term and a unit $b$ sends $aX^d$ to $a^2 X^{2d}/(2b)$.

The starting coefficient is $-1$ for every nonzero initial digit. Fix everything before the last interior unit and any number of trailing zeros. For each target $z\ne0$, the unique choice is $b=a^2/(2z)$. Thus uniformity holds even with the positions of all interior units fixed. With $n$ interior positions and $k>0$ units, exactly $p\binom nk(p-1)^k$ full inputs have order $2^k$ and any specified nonzero coefficient. At order one only $-1$ occurs. A zero initial digit gives silence at every positive index.

The [formal results](lean/STATUS.md#milestone-09-results) include both normalized and full inputs. The [integer ghost implementation](foundations/doubling_check.py) independently checked primes 5, 7, 11 and 13 at short lengths. The ternary witness `11` at order five still rules out extending the doubling theorem to all odd primes.

## 09.3 · Binary low orders and a persistent lower bound

The two binary responses sum to their parent. If the second order is smaller than the first, both children drop to it. Otherwise one child stays and the other rises. The [balance theorem](lean/WittCarryAtlas/Binary/Counts.lean) works on any finite selection of parents, even one defined by earlier digits or orders.

A [seven-state calculation](foundations/binary-witt-notes.md#formal-verification-and-further-consequences) suffices to determine the response through degree three for every word. Only `110` and `111` in coordinate order give order three. For $n$ interior digits, exactly $4\max(n-1,0)$ full inputs have order two. The interior is $0^a1b0^c$ with $b$ free.

The two states above order three have different futures. A word ending at its first interior one after a nonempty zero prefix drops to order two on both branches. From every other state above three, no extension ever returns to orders one, two or three. This says nothing about monotonicity among the higher orders.

The [independent regression](foundations/binary_regression.py) reproduced the full active histograms and comparisons through length 12 and checked the predicted low-order counts in the CSV through length 20. The finite maximum of 4,224 at length 20 remains experimental.

## 10.1 · A factored prefix recurrence and two different ties

For unit-ending words with $4m<3n$ and $n<2m$, the regular carry invariants already supply the required residual bounds. The [admissibility proof](lean/WittCarryAtlas/Ratios/Admissible.lean) uses additional data only at $n=2m$. At 121 the two comparisons hold through degrees 24 and 60 and the second leading sign is negative. The proof of the first repetition uses the signed cancellation after 011. It needs no expansion of 121010110 through degree 84.

Write $V=A(w01)$ and $H(w)=A(w0110)$. The [transport lemma](lean/WittCarryAtlas/Ratios/Repetition.lean) keeps the factor $V^4(1-V)$ intact. Under its explicit comparison hypotheses,
$$
H(w01)\equiv V^4(1-V)H(w)\pmod{X^{r+4m}}.
$$
Here $r$ is the third-coordinate precision after 01. At the first step we use $r=4m+3n+1$. At later steps we use $r=4m+o(H(w))+1$. Since $V$ has order $2m$, the increment is $8m$ each time. At the resulting stable word $t=w(01)^k$ with $M=2^km$ and $x=A(t0)$, the [second branch](lean/WittCarryAtlas/Ratios/Right.lean) satisfies
$$
A(t01222)\equiv(x^{10}+x^{11})H(t)\pmod{X^{18M}}.
$$
The strict bound $6M<\tau<8M$ makes both leading terms visible. This proves the four [order transformations](lean/WittCarryAtlas/Ratios/Blocks.lean) for positive k, including the strict G restriction.

**A ratio-two counterexample.** The single digit 1 has orders (2,4). The [existing witness](lean/WittCarryAtlas/Examples/ZeroContinuations.lean) gives $d(10110)=13$ while $3n=12$. The [endpoint calculation](lean/WittCarryAtlas/Ratios/Tails.lean) propagates this to 29 instead of 28 after the first repetition. Consequently $F_1(1)$ has (216,348) and $E_1(1)$ has (216,414). Extending the seed formulas by ratio alone would give (216,336) and (216,408). This does not contradict the qualified manuscript statement.

For 121, the [single blocks](lean/WittCarryAtlas/Ratios/Families.lean) have common depth $324\cdot2^k$ and second orders $576\cdot2^k-144$ for F and $648\cdot2^k-72$ for E. Iterating $F_1$ instead gives $(6\cdot108^n,8\cdot108^n+4\cdot36^n)$ and ratio $4/3+2/3^{n+1}$ tending to $4/3$.

**Stronger endings.** The 011 rule holds for every unit ending with $m<n<2m$. On the central interior either unit after 011 gives $(6m,9n)$ with the original second sign. The [tail theorem](lean/WittCarryAtlas/Ratios/Tails.lean) works for every unit ending with $n>m$, with no upper bound. The law
$$
(d,e)(w0^{2+g})=(m,\min(3n,5m)+2gm)
$$
holds for every $g\ge0$ exactly when $3n=5m$ implies unequal signs. In the excluded equal-sign case it already fails at two zeros. The [direct checks](lean/tools/ratio_cases.py) are independent of these proofs.

The common-series claims below require further comparisons beyond these unreduced orders.

## 10.2 · Four maxima and a bounded descent

The [arithmetic theorem](lean/WittCarryAtlas/Ratios/Reachability.lean) applies to every predicate on the rationals containing 6, closed under the legal affine blocks, and closed under the switch $x\mapsto27/x$ on $(9/2,6)$. It holds throughout $(4,6]$. The [finite program specialization](lean/WittCarryAtlas/Ratios/Programs.lean) stores the last block at the head of a list. A switch toggles the reciprocal bit and preserves length.

**Why the shorter proof works.** Keep the supplied denominator $b2^i$, including common factors. At a fixed denominator an inverse with exponent zero increases the numerator and preserves each divisibility class 1, 2, 4 and 8. A maximal failure must therefore take a positive-exponent step. This removes a dyadic factor when one is available. For odd b at exponent zero the [four maxima](lean/WittCarryAtlas/Ratios/Maxima.lean) exclude class 8 and force class 4 if any failure exists. Only $3x-8$ and $6x-28$ remain. The maximum in class 4 admits the latter, so all class 4 failures satisfy $x\le28/5$. This eliminates the orbit and coprimality arguments from the proof.

**The finite computation.** For a pattern start $x=a/b$ the route between switches has value $A/x+B$. The [verifier](lean/WittCarryAtlas/Ratios/Routes.lean) checks centrality of each successor at both endpoints. Inversion then supplies the branch and gap inequalities. On the final interval $A+Bx$ is affine, so the endpoint inequalities give $0<Ab+Ba<Db$. For odd b and $a\equiv4\pmod8$ the full modular test is equivalent to $D\mid A+4B$ and $D\mid8B$. The 104 tests replace 4,096 residue instances. The final switch has denominator $(Ab+Ba)/D$ times a power of two, with a strictly smaller base.

The [tree proof](lean/WittCarryAtlas/Ratios/PrefixTree.lean) checks 108 leaves and 215 nodes. It supplies an actual pattern occurrence for every length-16 E-start word. The [walk proof](lean/WittCarryAtlas/Ratios/Itinerary.lean) uses the numerator at the start of that occurrence, even when it comes after the maximum. The length-15 word `EFFFFEFEEFFEFFF` escapes this table. Sharpness is for unrestricted itineraries.

**A second proof with local budgets.** Each strictly increasing phase takes at most $2b$ moves. The [odd-base bound](lean/WittCarryAtlas/Ratios/LocalBound.lean) is $10b+34$, improving $12b+64$ for the length of a successful path. Five phases account for $10b$, and the fixed allowance covers two divisibility gains, 16 itinerary letters and at most 16 exit moves. The high and class 8 phases, with their additional exit moves, fit inside the alternative bounds used during the itinerary. [Lexicographic descent](lean/WittCarryAtlas/Ratios/Termination.lean) handles larger dyadic exponents after a decrease in b. This does not measure the running time of the Python search.

The independent [segment experiment](ratios/rational/descent.py) also passed on 65,792 inputs. The next step interprets these programs at $x=3e/d$.

## 10.3 · Universal rational realization

**[Every rational at least one is attained](lean/WittCarryAtlas/Ratios/Realization.lean).** For $a\ge b>0$, a finite ternary word has $b\,e(w)=a\,d(w)$ with both orders positive and finite. For coprime inputs this proves that the [scale set](OPEN-QUESTIONS.md#what-fixes-the-minimum-scale-of-a-rational-ratio) is nonempty. Determining its least member remains a separate problem.

The [interpreter](lean/WittCarryAtlas/Ratios/Interpret.lean) starts with 121 and interprets the tail first. A final F or G uses index $h+1$ and E or D uses index $h$. The strict reciprocal condition $9/2<3r(F_k(w))$ gives exactly $27M<4\tau$, which licenses G. Each nonempty program gives an interior word.

| Target ratio | Verified construction |
|---|---|
| $1$ or $4/3$ | 1011 or 12011 |
| $1<r<4/3$ | Take ratio $2/r$ and append 011 |
| $4/3<r\le2$ | Interpret a legal program at coordinate $3r$ |
| $2<r<3$ | Take ratio $2r/3$ and append 0111 |
| $r=s+2g$ with $3\le s<5$ | For $s=3,4$ use the odd and even families. Otherwise take a unit ending at $s/3$ and append $2+g$ zeros. |

The last row uses the lower construction at $s/3$ when $3<s<4$, hence starts at $6/s$. The ratio before the zeros stays strictly below $5/3$. The proof therefore avoids the exceptional equal-sign crossing. See [unit endings](lean/WittCarryAtlas/Ratios/UnitRange.lean) and [tails](lean/WittCarryAtlas/Ratios/UpperRange.lean).

**Arithmetic consequences.** [Existence of sum, product and eligible quotient representatives](lean/WittCarryAtlas/Ratios/Arithmetic.lean) follows from realization. There is also an explicit rule for admissible inputs. Appending `010110101100` adds $8/3$ to the ratio. This follows by applying the first F block and then the two-zero law. General correctness of the [experimental word algorithms](ratios/rational/word-ops.md) is separate.

### Fixed ratios of the four blocks

Let $s=2^k$ for $k\ge1$. The [affine equations](lean/WittCarryAtlas/Ratios/FixedRatios.lean) give the following classification for admissible inputs and legal blocks.

| Block | Fixed ratio | Domain |
|---|---|---|
| F | $16(s-1)/(9s-6)$ | $k\ge2$. The root at $k=1$ is the excluded endpoint $4/3$. |
| E | $(18s-8)/(9s-3)$ | Every $k\ge1$ |
| G and D | None | G requires its strict guard |

Every listed interior root is attained. Iterating the associated long block multiplies **both** orders by $(54s)^n$ after $n$ iterations. Positivity forces distinct first orders, hence infinitely many distinct words. In particular $r(E_1(w))=14/9+r(w)/6$. Its fixed point $28/15$ has central coordinate $28/5$, the upper bound in the arithmetic descent. The [fixed family](lean/WittCarryAtlas/Ratios/FixedFamily.lean) has scale factor $108^n$.

**Why the reciprocal arms have no fixed ratio.** A fixed point would satisfy $r\,r(F_k(w))=3$ or $r\,r(E_k(w))=3$. Completing the square gives
$$
(6r+8(s-1))^2=64s^2+34s+64,\qquad
(3r+9s-4)^2=81s^2+9s+16
$$
respectively. The first integer lies strictly between $(8s+2)^2$ and $(8s+3)^2$ for $s\ge4$. At $s=2$ it is 388, between $19^2$ and $20^2$. The second is strictly between $(9s)^2$ and $(9s+1)^2$ throughout. A rational square that is a natural number is a natural square, ruling out both possibilities. This [proof](lean/WittCarryAtlas/Ratios/ReciprocalFixed.lean) concerns individual legal blocks. It does not classify compositions.

## Signed binomial cancellation

**[Verified in 12.1](lean/STATUS.md#milestone-121-results).** Write $A=\alpha X^d U$ and $B=\beta X^e V$ with $U(0)=V(0)=1$. For nonzero $\lambda$, the order of $B^b-\lambda A^a$ is $\min(be,ad)$ unless $be=ad$ and $\lambda\alpha^a=\beta^b$. At a match it is $ad+J$, where $J=o(V^b-U^a)$ may be infinite. Exact excess $j$ requires agreement strictly below $j$ and disagreement at $j$. This also works for natural exponents equal to zero.

[Multiplying both exponents](lean/WittCarryAtlas/Binomial/Precision.lean) by $g>0$ and raising the matching sign to $g$ multiplies $J$ by $3^{v_3(g)}$. The prime-to-three part contributes a geometric sum with nonzero constant. Frobenius accounts for the remaining power. For $g=18$ this gives $9J$. If the new inputs agree with $U^{18},V^{18}$ below $L$, the new excess is at least $\min(9J,L)$, with equality when $9J<L$. The strictness is necessary for general polynomial inputs. With $a=b=1$, $U=1$, $V=1+X$ and $L=9$, both powered inputs can be replaced by 1 within the window. The excess then becomes infinite. This example makes no reachability claim.

[Certified Witt examples](lean/WittCarryAtlas/Binomial/Examples.lean) give $B=-A^4$ at the empty word. At `121` and `122` the signed data are $(6,12,-1,-1)$ in both cases, yet $B+A^2$ first has coefficient $+1$ at degrees 14 and 15 respectively. Thus the signed data alone cannot determine the excess.

**[Verified in 12.2](lean/STATUS.md#milestone-122-results).** For safe unit-ending words with $d<e<2d$, [appending `0ii0cc`](lean/WittCarryAtlas/Binomial/Return.lean) for nonzero digits $i,c$ preserves the band, multiplies both orders by 18 and sets the leading signs to $(-i,-c)$. The normalized units agree with $U^{18},V^{18}$ below $L=\min(9(e-d),6(2d-e))$. The new cutoff is $18L$.

For [any sequence](lean/WittCarryAtlas/Binomial/Iterate.lean) of $n\ge1$ returns, $J_n\ge9^{n-1}\min(9J,L)$, with $J_n=9^nJ$ if $9J<L$. The matching sign is read anew at each stage. The lower bound also propagates an individual gap shared by both units. Thus one can prescribe both final signs and make the depth and both gaps arbitrarily large at the original ratio.

At [`10220011`](lean/WittCarryAtlas/Binomial/Seed.lean) the data are $(63,72,-1,-1)$, the relative linear coefficients are $1,0$, and $J_{8,7}=1$. Following this seed by $n$ copies of `011011` gives [order $504\cdot18^n+9^n$ for $B^7+A^8$](lean/WittCarryAtlas/Binomial/Families.lean). For $n\ge1$ replace the last `011` by `022` to get the same order for $B^7-A^8$. The formulas give $J_n/d_n=1/(63\cdot2^n)$, so the excess grows while this fraction tends to zero.

**[D7 verified in 12.3](lean/STATUS.md#milestone-123-results).** For coprime $a\ge b>0$, any nonzero prescribed sign $\lambda$ and positive integer $H$, a nonempty word with finite positive orders satisfies
$$
be=ad,\qquad ad+H\le o(B^b-\lambda A^a)<\infty .
$$
The [construction](lean/WittCarryAtlas/Binomial/SignedGap.lean) also permits an arbitrary lower bound on $d$. The individual unit windows persist through the endpoint operations and [every subsequent zero](lean/WittCarryAtlas/Binomial/TailGap.lean). To ensure [finite order](lean/WittCarryAtlas/Binomial/Prescribed.lean), take $d>2b$. Writing $M=\deg A$, an identity would imply $b(3M+2)=aM$, hence $M\mid 2b$, impossible since $M\ge d$. Exact attainment of an arbitrary excess and control at a fixed scale remain separate questions.

[Integer ghost checks](research/arithmetic/astra/binomial/checks.txt) reproduce the first three values, 505, 9,081 and 163,377. The [Astra Lean handoff](LEAN-PLAN.md#assignment-for-astra-lean) separates the algebra, the return law, the universal construction and the [exclusion of identities on nonempty words](lean/WittCarryAtlas/Binomial/Identity.lean). The Atlas calculation concerns a single local substitution at prime three. The global height and pole conditions in the ABC argument remain separate.

## 10 research · The first difference at period 18

**Proposed computer-assisted proof, pending review and Lean verification.** For the E and F blocks from 121, the [common series](ratios/common-series/common-series.md) explains a cancellation excess of 54 with the original unreduced powers. Dividing out that series gives an error unit whose first nonconstant degree $D$ is 324 or 378 from level two onward. The first coefficient changes sign after three levels.

The [period calculation](ratios/common-series/period.md) gives an exact starting level for every shift $2\cdot3^j$ with $j\ge1$. At shift 18 the first difference has order $27D$ from level seven in E and level six in F. At shift six, level four in F is the unique tie. The degree-2916 terms cancel and degree 2970 survives. The [signed comparisons](ratios/common-series/period-results.csv) use full integer ghosts at levels 4–7 and reconstruct the later series from a level-nine prefix. These calculations concern the two specific families and leave the general rational construction independent.

## 10 research · Recovering the level from a limiting series

**[Proposed derivation](ratios/common-series/adic.md), pending review and Lean verification.** Separating parity gives a continuous 3-adic limiting profile for each of the two families. The sharp period law excludes continuous interpolation through the finite values. Adding one coordinate $3^k$ keeps the original points isolated and makes their accumulation set explicit.

Two coefficients identify one of three base series and the first trit of its exponent. One additional coefficient per trit recovers the rest. The scaled ratio $q=9e/d$ covers all of $\mathbb Z_3$ in the limit. The two ranges overlap precisely at $q\equiv2\pmod3$. At $q=17$ the two limits satisfy $\Phi_F\Phi_E^4=1$. The [finite checks](ratios/common-series/adic-results.txt) invert 108 samples at precision 81 and compare the two limiting profiles to genuine words through level seven.

## 10 research · Arithmetic on the limiting profiles

**[Proposed derivation](ratios/common-series/arithmetic.md), pending review and Lean verification.** Expansion in powers of the input minus one sends both routes for the scaled number $q=9e/d$ to $(1+X)^q$. In this coordinate addition is unit multiplication and multiplication is composition after subtracting the constant term. A reversion returns to either allowed family. Distinct profiles representing the same number must be identified for a group law. An explicit loss from degree 1,134 to 324 rules out an ordinary precision-preserving formula on the raw inputs.

The finite example $q(F_6)+q(F_7)-q(E_7)=81\cdot11/64$ leads to an exact limiting addition identity. For gap $j\ge1$ there is exactly one 3-adic level with $q(F_k)+q(F_{k+j})=q(E_{k+j})$ for odd $j$ and none for even $j$. At gaps congruent to 1 modulo six, the three principal square roots give a direct sum formula in the original variable. The [experiment](ratios/common-series/arithmetic-results.txt) checks 11,664 sums and as many products modulo 81, 54 gaps and three finite inputs at the required precision.

## 10 research · Arithmetic on finite ternary words

**[Proposed derivation](ratios/rational/word-ops.md), pending Lean verification.** Use the unscaled ratio $r=e/d$. Appending 010110101100 to any admissible input adds $8/3$. A second identity adds two varying F-block words with a common prefix. The inputs 11 and 12 give a short example with product 1101 and sum 11010111. For unrelated constructor words, backwards matrix operations test comparisons of the desired result without evaluating either input ratio.

For arbitrary words with response pairs $(A,B)$ and $(C,D)$, use the common first polynomial $A\circ C$ and the second polynomial $(B\circ C)(A\circ D)$ for addition or $B\circ D$ for multiplication. Their order ratios give the exact operations. The composed polynomial pair need not be reachable. A comparison-driven search returns a finite word for the ratio when successful. Its general completeness for targets at least one depends on arithmetic reachability. See the [reproduction record](ratios/rational/word-ops-results.txt).

## Geometry · A three-point family

**[11.1 proved in Lean](lean/STATUS.md#milestone-111-results).** At an odd prime, clearing coordinate zero from $x+[t]$ gives the symmetric expression $x+[t]+[-x_0-t]$. Adding the head back has disjoint support. This argument works for arbitrary Witt inputs over commutative rings, even with torsion. The sign of a Teichmüller lift is first checked via rational ghosts over the integers and then specialized.

For the normalized experiment, $x_0=1$. Every positive output, both readouts and the entire difference row are fixed by $X\mapsto-1-X$. For any invariant polynomial $P$ and center $a$,
$$
[s^i]P(-1-a+s)=(-1)^i[s^i]P(a+s).
$$
Thus the first nonzero degree agrees at the two points, including infinite order if $P=0$. Both exclusions are necessary. Coordinate zero changes from $1+X$ to $-X$. In binary even coordinate one fails for every word because its response is $-X$ and its input digit is constant.

**[Three-point multiplicities remain research results](geometry/three-points.md).** In characteristic three reflection exchanges zero and minus one but fixes one. The calculation at one needs separate information. For $w=1^{2k}2$ and $q=3^k$, the ternary first response has exact multiplicity $2q$ at all three rational points. At $t=1$ the second order is $6q$. For $k\ge1$ at zero its coefficient at $4q$ is $1-k$, explaining cancellation every third step. The quotient $z=(t-1)^2$ exposes the pair $(q,3q)$ at $z=0$. The original missing-power question at $t=0$ remains open.

The [checks](geometry/three-points-results.txt) cover 364 complete pairs and the family through $k=8$. The same note interprets the 11 and 12 split as contact of two graphs and shows how to read a Frobenius discrepancy as an intersection on a plane.

At the fixed point $B-A^3$ has coefficient $-(k+1)$ at $8q$ with every earlier coefficient zero. Thus its cancellation class trails the origin's by one step. For $k=2,5,8$ the measured orders are $9q+9,9q+27,9q+81$ respectively. This was the initial evidence for the deeper excess law.

**[Two-run geometry](research/geometry/two-run-excess-review.md), research level.** For $1^a2\,1^b2$ any odd length forces $d_0<d_1$. In the last case $a=6H-1$, $b=6(M-H)+3$ with $1\le H\le M$, Astra's reviewed argument gives first terms $-t^{5q+2\cdot3^M}$ and $+s^{16q/3}$ at zero and one for $q=3^{3M+1}$. With both lengths even, Vela's deduction gives equality exactly when $(a+b)/2+\mathbf1_{a>0}$ is nonzero modulo three. [Astra’s independent review](research/geometry/astra/g4-g5/README.md) confirms this criterion and the [first difference between arbitrary placements](research/geometry/two-run-excess-review.md#first-difference-for-any-two-placements). The proposed second term and [inclusive endpoint correction](research/geometry/astra/g4-g5/endpoint.md) await separate review.

## Frobenius · Two rates from a signed comparison

**[Research proof](research/frobenius/two-rates.md), awaiting independent review.** For $k=3j+2$, $q=3^k$ and $w=1^{2k}2$, the proposed first term of $B_w(1+s)-A_w(1+s)^3$ is $+s^{9q+3^{j+2}}$. Removing $s^{9q}$ gives $U_k$. For $k\ge5$ on this progression the derivation gives $U_{k+3}\equiv U_k^3-U_k^9+U_k^{27}$ modulo $s^{2q}$. The positive excess selects the cube. The minus sign matters at shift 243 in the direct comparison from 5 to 8.

The [finite checks](research/frobenius/two-rates-results.txt) include the two seeds and comparisons through 486 normalized word positions. The [forecast](research/frobenius/predicted-k11.csv) at 11 has since passed a separate direct measurement. [Rescaling the exponents](research/frobenius/profiles.md) then gives a candidate 3-adic family with exact separation under the signed comparison.

## Two legal suffixes reproduce the silver action at arbitrary ternary precision

**[Research proof](research/arithmetic/projective-blocks.md), awaiting review.** In append order take A = $G_4,F_2,F_5$ and B = $G_6,F_2,F_5$. On the column $(e,d)^t$ their unreduced matrices have the common factor $2^9 3^7$. After division they generate the full projective group modulo every $3^n$. An example is AABAB, matching $r\mapsto2+1/r$ modulo nine on all admissible inputs. The suffix can depend on the requested precision. The observed real ratios remain inside the admissible interval.

The [operator connection](research/arithmetic/operator-bridge.md) encodes exponent addition by composition and proves a second correspondence via the projective cycles. On a mod-three class, the fourth iterate advances the 3-adic index by one, as $S$ does on the limiting profiles. The [enumerations](research/arithmetic/operator-results.txt) check the full groups through modulus 27. The intrinsic coefficient question remains open.

## The Frobenius excess survives review

[Astra’s proof and the endpoint audit](research/frobenius/astra-review.md) confirm the general leading formula using a seed through degree 54. At $k=11$ separate centered ghosts reproduced the original 419 predicted nonzero coefficients and 12,703 predicted zeros. Larger values through 26 were checked with the sparse recurrence.

The [next-coefficient derivation](research/frobenius/next-coefficients.md) identifies the second and third shifts and the first nonlinear term $s^{3q}U_k^6$. It predicts the first linear mismatch at shift 20,169 on the step from 8 to 11. All 32,805 positions agreed after correction. The [single-change law](research/frobenius/single-change.md) shows that changing any one of the initial ones to 0 or 2 destroys the excess. These extensions are research proofs awaiting independent review.

## Exact signed binomial identities occur only on the empty word

**[Proved in Lean](lean/WittCarryAtlas/Binomial/Identity.lean).** For any ternary word, $a\ge0$, $b>0$ and $\lambda\ne0$, the identity $B^b=\lambda A^a$ holds exactly for the empty word with $a=4b$ and $\lambda=(-1)^b$.

Write $N=\deg A$, so $\deg B=3N+2$. Under an identity the multiplicities $m,r$ of any rational root of $A$ in $A,B$ satisfy $Nr=(3N+2)m$. Hence $N$ divides $2m$ and $r>2m$. The two roots $0,-1$ already account for the entire degree. Therefore $A(1)\ne0$. The [Witt carry at 1](lean/WittCarryAtlas/Binomial/IdentityValues.lean) survives exactly through ones.

For a nonempty word of ones, put $k=\lfloor |w|/2\rfloor$. At odd length the first order is $2\cdot3^k$. At even length appending 1 doubles the first order because $e>2d$, and the resulting odd run has order $2\cdot3^k$. Either way $2d\le4\cdot3^k<N$, contradicting the root bound at zero. This proves the [classification](research/arithmetic/astra/binomial/README.md#exact-identity-is-exceptional) independently of reflection.

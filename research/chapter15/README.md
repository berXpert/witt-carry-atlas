# Chapter 15 · The geometry of arithmetic information in Witt carries

**[Graded root counts](../knowledge/family-389/curve/README.md)** distinguish all 81 four-trit inputs.
For extension degrees 1–19, counting distinct roots separates 67 classes and weighting by multiplicity separates 80.
Keeping one count per multiplicity threshold separates 81. The last pair, 10 and 21, separates at degree 19.
Every shortest schedule uses 10, 13, 16, 18 and 19 plus one of 5, 11 or 15.
Each degree returns a vector, so this minimum does not measure trit cost.

[A limit of digit observations](../chapter20/tree/35-inside-35.md) arises at seed 737. Two responses yield a polynomial with orders (73,64) that no single ordinary continuation realizes. This is a different question from coefficient-based recovery of the input.

[Original assignments](assignments.md) · [Claim register](../CONJECTURES.md#chapter-15) · [Cycle one](../../CHECKS.md#chapter-15-cycle-one) · [Cycle two](../../CHECKS.md#chapter-15-cycle-two) · [Cycle three](../../CHECKS.md#chapter-15-cycle-three) · [Handoff](../HANDOFF.md#chapter-15)

**Which measurements of a single Witt response recover its input digits?** Start with two equal-length ternary words. The three finite multiplicities agree. A Cartier operation distinguishes the words, and a high coefficient of their difference records their first unequal digit.

| Word | Orders of $A_w$ at $0,-1,1$ | Cartier orders at $0,1$ |
|---|---|---|
| `11211112` | $(108,108,108)$ | $(47,53)$ |
| `11112112` | $(108,108,108)$ | $(46,51)$ |

The [Cartier pilot](../cyclotomic/continuation/cartier.md) measured the two individual responses. For the **difference**, in the order displayed, the [reconstruction pilot](baseline/check_reconstruction.py) finds highest term $+t^{19644}$. These readings give the first cycle a common example and three different questions.

**Cycle one integrated.** The [reviewed heads](review/README.md#reviewed-heads) share fetched `ab77e8d99a9894a47e1c21fc389733509bce8e9e`. Reconstruction is formalized. The contact and Cartier arguments are research proofs. For the displayed difference the orders at $0,-1,1,\infty$ are $(132,132,126,38)$ and the residual degree is 19254. [Chapters 13–14](../manuscript/README.md) are unchanged.

## Shared conventions

Take a prime $p$, a word $w=(w_1,\ldots,w_{n-1})$ in $\mathbb F_p$, and read the digits from low to high Witt index, retaining all zeros. Define
$$
A_w(t)=\big((1,w_1,\ldots,w_{n-1},0)+[t]\big)_n,\qquad N=p^n-1.
$$
Coordinates start at zero. The [top coefficient theorem](../../lean/WittCarryAtlas/Witt/Nonvanishing.lean) gives degree $N$ and leading coefficient $-1$. For a polynomial $P$ write $o_a(P)=\operatorname{ord}_s P(a+s)$ and $o_a(0)=\infty$. In a pair comparison use $\Delta=A_w-A_v$, not the Atlas successive-coordinate difference $B_w$. Report zero polynomials separately. A zero truncation through degree $L$ only proves order at least $L+1$.

| Symbol | Measurement |
|---|---|
| $d_a(w)$ | $o_a(A_w)$, one word |
| $r_a(w,v)$ | $o_a(\Delta)$, two words |
| $r_\infty(w,v)$ | $\operatorname{ord}_u(u^N\Delta(1/u))$, using the **common** degree $N$ |
| $c_a(w)$ | $o_a(Q_w)$ after Cartier, in the $x-a$ coordinate |

## 15.1 Reconstruction at infinity

**C15.1 · Lean theorem at `7dc5354`.** Suppose $w,v$ first differ at $1\le i<n$. Set
$$
D(n,i)=p^n-p^i-(p-1)(n-i).
$$
The top term is given by
$$
\deg\Delta=D(n,i),\qquad [t^{D(n,i)}]\Delta=(-1)^{n-i}(w_i-v_i).
$$
This gives $r_\infty=p^i-1+(p-1)(n-i)$. In the opening example $p=3,n=9,i=3$, so $N=19682$ and $r_\infty=38$. The checker uses $u^{p^n}$ internally and therefore reads degree **39**.

**[Independent proof](review/reconstruction.md).** Lift equal digits identically to integers. For integral output coordinates $X_j,Y_j$ let $\delta_j=X_j-Y_j$. Earlier differences vanish and $\delta_i$ is constant. The subtracted ghosts for $k>i$ give
$$
p^k\delta_k = b_k-\sum_{j=i}^{k-1}p^j(X_j^{p^{k-j}}-Y_j^{p^{k-j}}),
$$
where $b_k$ is constant in $t$. For $h=k-j$, compare the first binomial term in $\delta_j$ with all higher terms. Its predicted degree is
$$
(p^h-1)(p^j-1)+D(j,i)
=D(k,i)-\big(p^h-1-h(p-1)\big).
$$
Only $h=1$ has zero deficit. The integral multiplier $-(-1)^{p-1}$ becomes $-1$ in the field, including at $p=2$. Cancellation of $p^k$ takes place over the integers.

**C15.2 · Lean theorem at `7dc5354`.** At known length, sample the $n-1$ coefficients indexed by $D(n,i)$. For each $i$, form $b$ with the recovered prefix and zeros thereafter. Subtract the same coefficient of $A_b$ and multiply by $(-1)^{n-i}$. If $w_i=0$, strict decrease of $D(n,i)$ makes this reading zero as well. This attains the counting lower bound for single $\mathbb F_p$-valued queries among $p^{n-1}$ words. Query count, truncation degree and running time are separate costs.

## 15.2 Local–global contact

Work over $\mathbb F_3$ with $\Delta\ne0$. By [reflection](../../lean/WittCarryAtlas/Geometry/Reflection.lean), $r_{-1}=r_0$. Factor out the three rational roots to get
$$
\Delta=t^{r_0}(t+1)^{r_0}(t-1)^{r_1}R,\qquad
2r_0+r_1+r_\infty+\deg R=N.
$$
Here $R(0)R(-1)R(1)\ne0$. This is degree accounting. Equality in $2r_0+r_1+r_\infty\le N$ means $R$ is constant. The identity is independent of C15.1, which excludes collisions of distinct words.

**C15.3 and C15.5 · Research proofs.** [Exactly five unordered pairs](review/residual.md) have constant $R$. For $n\ge5$ the residual degree is at least 28. Symmetry alone allows a constant residual at the same degree. The [complete measurements](review/full.txt) through $n=6$ scan the differences directly. At $n=2$ the pairs `0,1` and `0,2` give residual degrees 2 and 0 at the same first disagreement.

## 15.3 Cartier separation

Use the [13.20 definition and replay](../cyclotomic/continuation/cartier.md) on $y^2=x^3-x$ over $\mathbb F_3$, with $\omega=dx/y$ and $\mathcal C(A_w\omega)=Q_w\omega$. If $p_j=[s^j]A_w(a+s)$ and $p_{-1}=0$, then
$$
c_a(w)=\min\{j\ge0:p_{3j-1}\ne p_{3j+1}\}.
$$
The curve order in uniformizer $y$ is **twice** this number. Reflection gives $c_0=c_{-1}$. For
$$
w=1^{2h}2\,1^{2(k-h)}2,\qquad 1\le h<k,\quad k\equiv0,1\pmod3,
$$
the [reviewed two-run criterion](../geometry/two-run-excess-review.md#equality-criterion) gives $d_0=d_{-1}=d_1=4\cdot3^k$.

**C15.4 · Research proof.** The [reviewed derivative argument](review/cartier.md) gives $c_0<c_1$ on this domain. Outside it, `1122` reverses the inequality and `112112` ties. At fixed eligible $k$, the pair $(c_0,c_1)$ separates placements through $k=10$. The [15.5 recovery argument](elliptic/recovery.md) now answers C15.6 at research level.

## 15.4 One known erasure

**Cycle two · [reviewed constructions](boundsreview/review.md).** At known length $m=n-1\ge1$
choose distinct ordinary coefficient degrees in advance. The erased reading's index
is given. For two ternary digits the [exact minimum](erasure/README.md#ternary-counterexample-and-replacement)
is three. Degrees 11, 14 and 20 suffice. Keeping both original degrees 16 and 20
raises the minimum to four. [Independent finite checks](minima/README.md) also show a saving at four ternary digits ($6$ versus $7$), and equality at five binary digits (both $8$).

The [construction](erasure/bounds.md) retains the original degrees and uses at
most $2m-1$ probes in binary for $m\ge3$, $2m$ in ternary and $2m+1$ for
$p\ge5$. Binary lengths one and two require repetitions. See the
[19-case search](erasure/README.md#cost-in-the-measured-range), [replay](erasure/README.md#replay)
and [open questions](../OPEN-QUESTIONS.md#chapter-15).

A [three-digit prefix calculation](minima/ternary.md) improves the ternary
bound retaining every original probe to $2m-1$ for $m\ge3$. It classifies
a periodic advantage in the leading 72 coefficients and gives a $2m-2$
whole-word construction on those levels. General strict savings for
whole words remain open. A [seven-set at five ternary digits](minima/five.md)
would need at least five degrees at or below 484 and at least three
unbalanced columns. Eight probes suffice.

**Cycle three · C15.13.** The [binary six-digit window](boundsreview/README.md)
gives $q_D(2,m)\le 2m-2$ for $m\ge4$ including two short cases, and
$2m-3$ on 19 classes of $n=m+1$ modulo 64 with early exceptions.
The prefix minimum assumes the six original pivots and a 120-coefficient
window. The [independent calculation](binaryreview/README.md) confirms the
whole-word upper bounds and the 64-step cost rule. The [original offsets](boundsreview/windows.txt)
repeat after 128 levels. Use the [alternative offsets](binaryreview/audit.txt)
for a 64-step lookup starting at level 52. Each table has its own
[lookup rule](binaryreview/README.md#auditing-the-costs-and-offsets).

**C15.14 · [Unrestricted binary erasures](sixbit/README.md).**
The six-bit minimum is nine with 21 optimal sets, versus ten retaining
all pivots. Two final-bit readings also protect the prefix through
their parity. Periodic schedules and the exceptional level 11 give
$q_*(2,m)\le2m-3$ for every $m\ge6$. The exact minimum at seven
bits remains open. See also the [location comparison](sixbit/README.md#does-redundancy-cost-wire-length).

**Wire cost follow-up.** [Chapter 16](../chapter16/capacity/README.md)
shows all five protected schedules at lengths six through ten and all
65 single-deletion vectors match the minimum pivot cost at their best
location. With pivots retained, 75 readings at six bits tolerate five
known losses at that same cost. The [minimum for five losses](../chapter16/distance/README.md)
is 22 with the pivots retained at the original wire cost and 21
with replacement within the 75 compatible degrees. See also the
[ternary endpoint census](../chapter16/alternative/README.md) for
the separate optimization of exactly n unprotected readings.

## Further directions

| Direction | Decision before committing a new cycle |
|---|---|
| 15.4 Robust reconstruction | Determine the remaining whole-word minima and classify when $m+1$ probes suffice. Keep unknown errors separate. |
| Unassigned · [Missing powers](../missing-powers/README.md) | Seek an obstruction at zero that invariant control polynomials fail to satisfy. |
| 15.6 [Normalized cancellation](../arithmetic/astra/normalized-excess/README.md) | Compare growth of excess with the scale of the original order on the same words. |
| 15.7–8 [Frobenius profiles](../frobenius/conjugacy.md) and [arithmetic](../../ratios/common-series/arithmetic.md) | Specify calibration, the generation index versus $9e/d$, and the cost of returning to genuine words. |
| 15.9 [Representation complexity](../arithmetic/projective-blocks.md) | Separate shortest legal suffix length from the cost of finding one. |
| 15.10 Generalization and certification | Extend only statements with explicit prime hypotheses. Record formal results as each lands. |

[Eto §9](https://arxiv.org/html/2612.39031v1#S9) motivates comparing several measurements of a common object. No tensor inequality is assumed here. The [two-label Witt jet problem](https://hexagonmath.org/2612.03181v1) concerns a different decoding model. Check allowed inputs, observations and cost before making priority claims.

## 15.5 Elliptic geometry

For every fixed $k\ge2$ the order at $T_1$ alone determines $h$ for
$1\le h<k$. The [derivative proof](derivative/README.md) and
[separation proof](elliptic/recovery.md) give this research result.
[Lean](incrementslean/README.md) proves numerical injectivity from the
increments and recovery given the predicted first Euler order.
[Two engines](elliptic/review.md) agree on all 44 eligible observations
through $k=12$. A [single-engine extension](census13/README.md) at
$k=13$ confirms all twelve forecasts.

The [gap and sign law](gap/README.md) determines the second noncube
exponent relative to the first. At $h=1$ the gap jumps from 4 to 16
at $k=5$. The [independent review](recheck/README.md) repairs the
precision and treats both terminal digits. The [signed contact proof](projective3/README.md)
recovers $h$ from two labeled readings even with unknown common order,
unit, level and terminal digit. At fixed level [joint recovery](terminal4/README.md)
also determines the terminal digit. The last placement uniquely sets
the required precision. [Lean](unitslean/README.md) verifies the
aligned prefix criterion. [Cycle five](unknown5/README.md) recovers level, placement
and digit together without any bound on the level. [Lean](bound5lean/README.md)
proves sharp uniform lengths for a known upper bound under explicit
contact hypotheses. The [roadmap](elliptic/ROADMAP.md#resume-here--cycle-six)
continues with unordered readings.

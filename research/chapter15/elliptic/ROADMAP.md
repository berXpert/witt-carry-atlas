# Chapter 15.5 · Elliptic geometry and one-point Cartier recovery

[Chapter 15](../README.md) · [Pilot](../one-point/README.md) · [C15.4 proof](../cartier/proof.md) · [Claim register](../../CONJECTURES.md#chapter-15)

**Does the order at one marked point determine the placement of the first 2?**
Use $w=1^{2h}2\,1^{2v}2$, $v=k-h$. This extends the range in
[15.3](../README.md#153-cartier-separation).
Fix $k$, vary $1\le h<k$, and put $s=x-1$ at $T_1=(1,0)$ on
$y^2=x^3-x$ over $\mathbf F_3$. Write $A=A_w(1+s)$ and
$p=\operatorname{ord}_s(sA')$. Orders $c_a$ are in $x-a$.
The differential has order $2c_a$ on the curve.

## Result

**At known level, two labeled readings recover both placement and
terminal digit.** [Cycle four](#cycle-four) proves the sharp prefix
bound after removing a common order and unit. At every level the
hardest pair changes only the last digit at $h=k-1$.

**Two labeled readings suffice even if the order and level are lost.**
[Cycle three](#cycle-three) gives the signed contact law and an exact
precision bound. It permits either terminal digit. The original single
reading result below assumes the level and uses the absolute order.

**One point suffices at fixed $k$.** The [derivative recurrence](../derivative/README.md)
gives $p=3c_1+1$ for every $1\le h<k$. The [six disjoint ranges](recovery.md)
then determine $v=k-h$ uniquely. These research proofs answer C15.6 and
the stronger one-point question, even for $k\equiv2\pmod3$, where the
original multiplicities can differ. See the [internal review](review.md)
and [reproduction guide](../../../CHECKS.md#chapter-15-elliptic-geometry).

At $k=12$ the [origin calculation](origin.md) puts $h=4,7,10$ together
at $c_0=906201$. The observed $c_1$ values are respectively 1068405,
1073211 and 1045509. All three surviving pairs are $(0,2)$.
This is why the order matters even when the coefficients at that order agree.

| Evidence | Coverage |
|---|---|
| [Lean](../cartierlean/README.md) | Coefficient extraction, ordinary obstruction and the exact two-model residue criterion. [Cycle two](../rangeslean/README.md) adds injectivity of the normalized formula. [Cycle three](../incrementslean/README.md) proves normalization from discrete increments. The ghost input remains external. |
| [Direct census](../census12/README.md) | Two implementations agree on 52,414,604 trits in 44 windows at one. At twelve all eleven orders differ. The closest gap is 800 at $h=1,4$. |
| [Formula checks](recovery.py) | 4,950 placements at $2\le k\le100$ including the excluded residue class. These are evaluations of the formula alone. |

## Cycle one

The pilot at `635c59d1773d51b31f044a771d4f895663c82108` suggested three
separate tests. All assignments started from fetched main
`00cc959a1a4ec78aa3c07050770d78cf041bdea3` using the integrated
Chapter 15 equations. The pilot is preserved as a pre-census record.

| Owner | Question | Evidence required |
|---|---|---|
| Astra Researcher | Does $p\equiv1\pmod3$ hold for actual words? | Track the first surviving derivative term across the zero slot and any ties. |
| Astra Lean | What follows from that residue? | Verify extraction and the first surviving coefficient for the ordinary and supersingular models with explicit hypotheses. |
| Vela | Does $c_1$ separate all eleven placements at $k=12$? | Scan every earlier pair through the first survivor. Report signs, derivative orders and exact caps. |
| Review | Where does joint recovery need $c_1$? | Classify origin ties, then compare independently computed coefficient strings. |

## Cycle two

All three assignments started at fetched `d8274db691c6d17c6173d467377c583c0135b37d`.
See the [handoff](../../HANDOFF.md#chapter-15) and [replay](../../../CHECKS.md#chapter-15-elliptic-cycle-two).

**Which nonzero residue appears next?** Write $u_i=[s^i]A$ and
$p_r=\min\{i\equiv r\bmod3:u_i\ne0\}$. The first survivor is $p_1=p$.
Astra Researcher's [gap proof](../gap/README.md) gives the following
law for all $h,v\ge1$, using C15.16 and ten finite seeds.

| Placement | $p_2-p_1$ | $u_{p_2}/u_{p_1}$ |
|---|---:|---:|
| $h=1$, $k\le4$ | 4 | $+1$ |
| $h=1$, $k\ge5$ | 16 | $-1$ |
| $h=2$ | 10 | $+1$ |
| $h=3$ | 4 | $-1$ |
| $h\ge4$ | 16 | $+1$ |

The [66 windows](../gap/windows.txt) cover every interior placement
through twelve. The switch at **five** was invisible in the eligible
sample, which jumped from four to six. Transport through offset 46
also fixes eight trits of the quotient of the two sections. They
coincide for every $h\ge4$, so separating these placements after
discarding the order requires more precision.

**Does the recurrence survive review?** Vela's [weighted expansion](../recheck/README.md)
found that (7) justified precision 141 in $Y_3$. That suffices for the
leading term. Checking three more degrees establishes 144. The old
$Z^{27}$ row changes two intermediate series, but its contributions
cancel below 144 in $Y_3$ when varied consistently. The recurrence and
the original recovery result stand. [Changing the final digit](../recheck/README.md#changing-the-last-sign)
can preserve, raise or lower the order. At $h=1$, $v=5,6$ the changes
in $p$ are $+612,-360$. The [33 comparisons](../recheck/branches.txt)
test this separate research proof.

**What is formal?** Astra Lean [proved](../rangeslean/README.md) the
ratio bounds, separation of the six ranges, decay within each long
range and injectivity at every level. The theorem `one_point` needs
`ExactOrder` for each input. Deriving the order and its normalized
formula from Witt ghosts and proving the gap law remain outside Lean.

**Level thirteen.** Coordination froze the [twelve forecasts and limits](../census13/audit.md)
at `c13d2bcb` before starting level thirteen. A separate [contact prediction](../census13/contact-forecast.md)
at `d349cca4` preceded the first comparison of those quotients.
[All twelve placements](../census13/README.md) match. The closest
orders at the marked point differ by 800 for $h=1,4$. A single
ghost driver supplied these 153,055,020 trits. Two ways of evaluating
the ratio agree on all [eleven adjacent differences](../census13/contacts.txt).
The pair $h=11,12$ first differs at $z^{28370}$ in $z=s^2$.
This is a finite result.

## Cycle three

Base `047be55ce10169cf1ab13f80f8565568ffd3112d` · [Handoff](../../HANDOFF.md#chapter-15) · [Replay](../../../CHECKS.md#chapter-15-elliptic-cycle-three)

**Can the placement survive removal of the common order and unit?**
Yes, for $1^{2h}2\,1^{2v}b$ with $h,v\ge1$ and $b=1,2$.
Use both labeled models $Q_\pm=L\pm R$ in the same coordinate $s=x-1$.
The [recovery theorem](../projective3/README.md) extracts $H=L/R$
in $z=s^2$. The level, second width and terminal digit can be unknown.
The result determines $h$ alone.

For any $4\le h<g$ the first term of $H_h-H_g$ is
$(-1)^h z^{c_h}$, independent of the widths and terminal digits.
The [signed law](../projective3/README.md#signed-contact-at-every-width)
starts at $c_h=29,38,74,656,1046,2126,17558,28370$ for $h=4,\ldots,11$.
The first three placements are recognized by their heads. At fixed
$k\ge6$ the least sufficient prefix ends at $z^{c_{k-2}}$. At five
the extremal pair is $1,4$, so adjacent comparisons alone would miss it.

| Work | Result |
|---|---|
| Astra Researcher | [Logarithmic derivatives](../contacts3/README.md) prove the adjacent prefix law for $h\ge5$ with a new seed at four. |
| Coordination | [One more restart weight](../projective3/transport.md) preserves the required trits for either sign. [25 seeds](../projective3/seeds.txt) cover short starts, including the exception at four. The [decoder](../projective3/decode.py) passed 72 inputs without the level. |
| Vela | [Independent division](../ratio3/README.md) checked 538 unequal-placement comparisons within levels and 5,185 across levels. Changing the terminal digit already changes $H$ at level two. |
| Astra Lean | [34 audited theorems](../incrementslean/README.md) include residue, normalization and injectivity from the integer increments. Conditional one-point recovery needs the first Euler order from the ghosts. |

The contact and transfer arguments are research proofs. The Lean
extension concerns the earlier absolute-order route and does not
assume the contact law.

## Cycle four

Base `dddff140bba64685f691a06e3f4489a0c937a0a3` · [Handoff](../../HANDOFF.md#chapter-15) · [Replay](../../../CHECKS.md#chapter-15-elliptic-cycle-four)

**C15.28 resolved at research level.** At fixed $k=h+v$ compare
$1^{2h}2\,1^{2v}b$ for $h,v\ge1$, $b=1,2$. For each candidate
use the same two labeled models and common parameter as in cycle
three. The [joint theorem](../terminal4/README.md) shows the two
choices at a fixed placement always differ. The [decoder](../terminal4/recover.py)
first determines $h$, then reads a single trit of the quotient at
the predicted sign contact to choose $b$.

**Why the last placement wins.** Measure the first differing degree
$n$ in $H$ by $m=6n-2$. For $k\ge5$, set $r=2\cdot3^{k-1}$.
The width-one offset exceeds $4r$. Every other candidate pair differs
by offset $5r/3$ or earlier. The short levels give the same unique
maximizer. At widths $j+2,j+3$ with $j=3,6,\ldots$ the leading
difference at a fixed $h$ repeats, including its sign.

| Level | Placement depth | Joint depth | Aligned trits per reading | Comparison |
|---|---:|---:|---:|---|
| 9 | 656 | 10901 | 21803 | [Cycle three](../ratio3/README.md) |
| 10 | 1046 | 28370 | 56741 | [153 pairs](../joint4/README.md) |
| 11 | 2126 | 89729 | 179459 | [190 pairs](../joint4/README.md) |
| 12 | 17558 | 294131 | 588263 | [Two sign tests](../terminal4/holdout.txt), $h=1,11$ |
| 13 | 28370 | 766442 | 1532885 | [Formula](../terminal4/predictions.txt), joint depth untested |

Depth is inclusive in $z=s^2$. Each aligned prefix in $s$ includes
the constant trit.

| Owner | Result |
|---|---|
| Astra Researcher | [First and second stops](../sign4/README.md) with eight finite seeds and direct checks through $h=9$. |
| Coordination | [Third stop](../terminal4/third.md), [triple recurrence](../terminal4/tail.md) and the [unique maximum](../terminal4/README.md#proof-of-the-unique-maximum). Predictions at `6e2e7a20` preceded both new level-twelve measurements. |
| Vela | [Independent division and cross products](../joint4/README.md) agree for all 343 pairs at ten and eleven. The second deepest comparison at each is width four. |
| Astra Lean | [Common-unit criterion](../unitslean/README.md) and sharp length $2n+1$ given a first quotient difference at $z^n$. The 52 audited theorems do not supply the word-specific contact values. |

## Resume here · Cycle five

**What survives if the level is unknown as well?** Cycle three
already determines $h$. The remaining comparison holds $h$ fixed
while allowing both $v$ and $b$ to vary. Cycle four treats equal
widths. Equal leading terms of two sign differences at consecutive
widths do not imply equal readings.

1. **Astra Researcher.** Compare a positive stop with the two possible
   stops one pair later. Find the first term after removal of the
   common unit and test which contacts persist to every later width.
2. **Vela.** Scan the existing two-digit windows for same-placement,
   unequal-width pairs. Treat ties at the cap as lower bounds. Include
   the repeating offsets at widths five and six.
3. **Astra Lean.** Prove the arithmetic bounds separating the last
   placement from the other contacts, conditional on the contact
   recurrence. Reuse `sharp` for the resulting prefix length.

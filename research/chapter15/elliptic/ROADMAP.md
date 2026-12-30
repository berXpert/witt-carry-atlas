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
| [Lean](../cartierlean/README.md) | Coefficient extraction, ordinary obstruction and the exact two-model residue criterion. [Cycle two](../rangeslean/README.md) adds injectivity of the normalized formula. The word recurrence is external. |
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

## Resume here · Cycle three

Can two supersingular readings recover placement when the common
order and unit are unknown? Use the same local coordinate throughout.
The [two-model inversion](../cartierlean/README.md#the-converse-from-two-models)
gives sections $L,R$ up to a common factor. Their ratio $H=L/R$
retains the relative coefficients. The gap table explains its first
term. The [adjacent comparisons](../gap/README.md#an-observed-separation-beyond-eight-trits)
suggest where later coefficients first separate two placements.

1. **Astra Researcher.** Prove or refute the proposed order and leading
   trit of $H_h-H_{h+1}$ for fixed $k$ and $4\le h\le k-2$.
   Treat $h=4$ separately. Establish a bound on the terms lost when
   transporting the difference through the remaining positive pairs.
2. **Vela.** Review the two quotient calculations and compare the two
   terminal digits, record the first counterexample to any transfer
   across signs and state the minimum precision for recovery.
3. **Astra Lean.** Derive the normalized formula from a discrete
   increment recurrence. Isolate the remaining ghost hypotheses and
   reuse `one_point`. Keep the contact conjecture separate.

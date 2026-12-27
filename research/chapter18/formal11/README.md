# Cycle 11 · Lifts at successive precisions

[Module](../../../lean/WittCarryAtlas/Binomial/Lift18.lean) · [Audit](Audit.lean) · [Local model, §2](../cohomology/README.md)

Base `6263f188bccfc48646ea890db2fa3ec03599095c`. Work over
$\mathbf F_3[t]$ with exclusive cutoffs. Assume $s\ne0$,
$\operatorname{ord}g=486$ and $729\le m\le759$.

## How the equation changes

Use $a\in I[405,415)$ and $h\in I[m,759)$. The theorem
`linearize` rewrites $E+(g+h)^2=s(A_0+a)^3$ modulo $t^{1245}$ as

$$
\delta(a,h)=s a^3+gh=E+g^2-sA_0^3.
$$

The square of $h$ vanishes at this precision. The theorem `fiber`
shows that relative to any one lift, the other solutions are exactly
its translates by the kernel. The following results classify the
freedom and the obstruction directly on polynomial representatives.

* `kernel_iff` says that $a$ extends to a kernel element precisely
  when it vanishes below $\lceil(486+m)/3\rceil$. By `unique_h`,
  its jet below 415 determines the accompanying $h$ below 759.
  The existence proof uses `fill` to solve one coefficient at a time.
* `image_iff` says that a target $p$ vanishing below 1215 lies in
  the image precisely when its coefficients at nonmultiples of three
  below $486+m$ vanish. Applying this to differences, `class_eq`
  identifies equality in the cokernel with agreement on these slots.

## Exactness on representatives

The proof uses `Van (x-y) n` for jet equality and `Image s g m (p-q)`
for equality in $H^1_m$. With $m<759$ the sequence is

$$
0\to H^0_{m+1}\to H^0_m\to\mathbf F_3
\to H^1_{m+1}\to H^1_m\to0.
$$

The outer maps are identity on representatives. The source equality
is unchanged for the injection (`inclusion`), and every target
representative lifts unchanged under the surjection (`forget`).
The middle maps read $h_m$ and send $c$ to $[gct^m]$.

| Theorem | Exactness assertion |
|---|---|
| `exact_kernel` | A kernel pair survives exactly when $h_m=0$. |
| `exact_slot` | A scalar occurs as $h_m$ exactly when its boundary vanishes. |
| `exact_image` | A target class dies on forgetting the slot exactly when it equals a boundary. |

By `transition`, every scalar occurs when $3\mid486+m$ and only
zero occurs otherwise. Thus the first step at 729 removes a freedom.
The next two add consistency conditions. Counting the free and
obstruction slots gives $10-\lceil(m-729)/3\rceil$ and
$m-729-\lceil(m-729)/3\rceil$, respectively. These counts are
consequences on paper. The Lean results give the coordinate criteria
and exactness without constructing bundled quotient spaces or
computing `finrank`. Realizability by words and probe costs remain
separate questions.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Lift18
lake env lean ../research/chapter18/formal11/Audit.lean
```

The targeted build passed. All 18 audited declarations in
`WittCarryAtlas.Binomial.Lift18` reported only
`[propext, Classical.choice, Quot.sound]`.

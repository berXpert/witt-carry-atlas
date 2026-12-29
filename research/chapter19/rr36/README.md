# RR36 · Preserving the grid leaves exactly three orbits

[Plan](plan.md) · [Grid stabilizer](review/README.md) · [Independent construction](bounds/README.md) · [Triangular maps](check.py) · [Results](expected.txt) · [Lean](formal/README.md) · [Replay](replay.sh)

**None of the three RR35 orbits splits.** Every actual offset-45
minimum admits a normalization fixing Z and preserving the full
homogeneous ideal of the 19,131,876 grid sites. The change can also
preserve the order of the paired jet cutoffs.

| Parents at zero | RR33 classes | Minima | Original maps preserving grid | After lifting | Orbits | Canonical slopes |
|---|---:|---:|---:|---:|---:|---|
| 64 | 54 | 324 | 27 | 324 | 1 | $(1,-1)$ |
| 66 | 108 | 324 | 27 | 324 | 1 | $(1,0)$ |
| 70 | 324 | 324 | 27 | 324 | 1 | $(0,1)$ |

Base a8d81707f22e288910940fcd01d8039140fcbb12. Use the same 56
histories, absolute degrees 6606 and 10980, [RR29 selections](../rr29/README.md)
and [RR32 modules](../rr32/README.md). We require the graded
intertwining of [RR35](../rr35/README.md) with the added condition
$L(I_G)=I_G$. Preservation allows a permutation of grid sites.

## Why the original maps can be repaired

Of 972 original ambient maps, 810 fail a grid linear equation and
81 more fail a sign equation. For example the RR35 scaling of
$U_0$ without scaling $V_6$ can destroy the grid sign $\Delta=U_0-V_6$.
But $V_6$ is zero at every selected site. There is freedom to
change its transformation without altering any selected reading.

The [audit](review/README.md) proves that a linear automorphism fixing
Z preserves the ideal precisely when it preserves the 26-dimensional
space of grid linears and acts modulo that space by a signed permutation
on $x=U_{-2187}$ and $\Delta$. The free trit cubics follow by Frobenius.
On the selected support the grid linears span just $x,s,w$, with
$s=V_{-2187}, w=V_0$. All RR35 maps preserve this span and scale
the remaining sign modulo it. Hence an extension exists. The
[frame construction](bounds/README.md) gives one with x unchanged
on the grid. Below is a second construction using only the current
and earlier pairs at each offset.

## An explicit triangular lift

Use the [RR35 parameters](../rr35/bounds/README.md). Let $u=A$
when $A\ne0$ and $u=C$ otherwise. Write
$$
E=-s-x,\quad o=-U_9,\quad b=U_{-729},\quad
d=(u-1)E,\quad r=(u-1)(E+b),\quad m_j=U_j+V_j .
$$
Fix Z and leave unspecified entries unchanged. All right sides use
the original coordinates.

| Offset | New U | New V |
|---|---|---|
| $-2187$ | $x+d$ | $s+d$ |
| $-729$ | $ub$ | $V_{-729}-r$ |
| $-243$ | $U_{-243}+d$ | $uV_{-243}$ |
| $-81$ | $U_{-81}$ | $V_{-81}+r$ |
| $-27$ | $U_{-27}+r$ | $V_{-27}+r$ |
| 0 and 6 | $\sigma U_j$ | $\sigma V_j$ |
| 3 | $uU_3$ | $uV_3$ |

From 9 onward use $(U_j,m_j)$, recovering V by subtraction.

| Offset | New U | New sum |
|---|---|---|
| 9 | $U_9$ | $u m_9$ |
| 18 | $U_{18}-Jo$ | $\sigma m_{18}$ |
| 27 | $u(U_{27}-Bo+iE)$ | $m_{27}-(u-1)(m_9-b)-i(E+b)$ |
| 36 | $U_{36}-Ko$ | $m_{36}$ |
| 45 | $uU_{45}$ | $m_{45}$ |

Each diagonal pair block is invertible. In the first pair the
difference $s-x$ stays fixed while E scales by u. At all later
offsets the displayed blocks are triangular with nonzero diagonal.
Thus every paired prefix has an invertible change.

**On the grid**, $E=x,\ b=-x,\ r=0$. The signs become $ux,\sigma\Delta$.
The sums at 9 and 18 transform with x and $V_6$ respectively. At
27 the change of the sum is $-(u-1)(m_9-b)$, precisely the negative
of the combined changes in $V_9$ and x. The sums at 36 and 45 still
match $-V_{12},-V_{15}$. This proves ideal preservation.

**On the selected sites**, $b=m_9=0$ and $r=d$. The offset-27 sum
is $-o+iE$ and becomes $-o$. The other changes agree with RR35
because the corresponding extra coordinates vanish or repeat a
sign. This sends the support to its canonical representative and
induces exactly the previous generator pullback. Between any two
members of a row, compose one normalization with the inverse of
the other. The [RR35 rank-three counts](../rr35/review/README.md)
of 6, 12 and 27 still separate the rows under this smaller group.

## Checks and scope

The [checker](check.py) verifies all 21 diagonal blocks and the grid
linear and sign conditions per map. It compares 178,848 selected
site images and independently reduces the difference of the two
variable pullbacks times each generator modulo the source RR33
quadratics. All $972\cdot43\cdot6=250,776$ tests vanish. Degree-one
generation makes these differences act by zero in every degree.
The [replay](replay.sh) also checks the compressed ghost bases, the
second construction and the projective ranks.

[Lean](formal/README.md) proves simultaneous preservation of grid
vanishing and graded quotient equivalence given compatible reversible
changes and a surjective grid action. The arithmetic hypotheses,
specific maps and numerical checks remain external. No claim is
made that these automorphisms arise from a single Witt parameter
substitution or fix the grid pointwise.

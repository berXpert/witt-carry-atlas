# Cycle 14 · Starting transport at five units

[Module](../../../lean/WittCarryAtlas/Binomial/Seeds18.lean) · [Audit](Audit.lean) · [Propagation](../formal13/README.md) · [Support argument](../support/README.md)

Base `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75`.

For every $n\ge0$ and all nonzero trits $c,a,b,d,e$, put
$w=0^n c a b d e$. The theorem `Seeds18.five_units` proves
`Response18.Start w 3 (-c) (c-a-d)`, the complete input to transport
at $M=9$. In particular, using exclusive precision,

$$
A(w)=-ct^{18}+O(t^{24}),\qquad
B(w)=(c-a-d)t^{36}+O(t^{42}).
$$

The two responses agree with cubes below 26 and 50 respectively.
The second displayed coefficient may vanish. No enumeration, upper
bound on $n$, safety premise or finite seed certificate is needed.
The case $n=0$ gives five units without a prefix.

## How the proof reaches the first scale

The existing `stateC.initial.persist` and `stateC.opening` lemmas give
the orders 2 and 4 and the trigger $c$ after the first unit.
`depth_high` supplies the sign $-c$. In fact `from_opening` works
after any stem ending in a unit with
$A=xt^2+O(t^3)$, $B=\beta t^4+O(t^5)$ and $x\ne0$.
It gives the starting trits $x,\beta-a-d$ after the next four units.

For every stem, ghost comparisons in rows 1, 2 and 3 hold below
9, 27 and 81. Row 4 holds below 162 by the previous high-row
lemma. Shifting these comparisons through the units gives the
following response windows. Write $A_j,B_j$ for responses after
the first $j$ units, including the prefix.

| Appended digit | Row-zero precision before appending | Second response below that precision |
|---|---:|---|
| $a$ | 8 | $B_2=A_1^3$ |
| $b$ | 14 | $B_3=A_2^3$ |
| $d$ | 26 | $B_4=A_3^3+d A_3^4$ |
| $e$ | 50 | $B_5=A_4^3+e A_4^4$ |

The first response update gives $A_3=xt^6+O(t^8)$ and
$A_4=(\beta-a-d)t^{12}+O(t^{14})$. Their fourth powers therefore
agree with cubes below $8+3\cdot6=26$ and $14+3\cdot12=50$.
The square of $A_4$ agrees with a cube below $14+12=26$, as
needed for $A_5=B_4-eA_4^2$. The intermediate first orders are
at least $2,4,6,12$, so `initial_rows` supplies the entire row
family for $w$.

`Start.next` now applies repeatedly to further nonzero digit
pairs. The claim does not classify histories with interior zeros
or extend the precision of the transport law.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Seeds18
lake env lean ../research/chapter18/formal14/Audit.lean
```

The targeted build passed. All ten audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.

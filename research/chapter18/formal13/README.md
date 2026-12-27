# Cycle 13 · Transport from actual unit updates

[Module](../../../lean/WittCarryAtlas/Binomial/Response18.lean) · [Audit](Audit.lean) · [Transport](../formal12/README.md) · [Pair calculation](../compose/README.md)

Base `71f23a33cde26a237fae8f044d1af270e7f9504e`.
All endpoints below are exclusive. Work over $\mathbf F_3[t]$.

## Starting conditions

At $M=3m$, $m\ge1$, `Start w m x β` asks for $x\ne0$,
two gaps, two cube comparisons and ghost rows. The second trit
$\beta$ may vanish.

| Response | Agrees with the indicated monomial below | Agrees with a cube below |
|---|---|---|
| $A(w)$ | $xt^{6m}$ below $8m$ | $9m-1$ |
| $B(w)$ | $\beta t^{12m}$ below $14m$ | $17m-1$ |

For every $r\ge0$, require agreement of the ghost at index $j+2$
with the expansion of the ghost at index $j$ below $36m\cdot3^r$
for $j=2r$ and $54m\cdot3^r$ for $j=2r+1$. The Lean predicate
`rowAgree` takes the last included degree, so the code subtracts one.

**At $M=9$ these row conditions follow from four prefix depths.**
For any stem followed by four units with first orders at least
$2,4,6,12$ immediately before the respective digits, `initial_rows`
proves every required row. The lemma `high` supplies the rows from
index $2r+4$ upwards at the stem using the scalar cutoffs and the
positivity of every prefix depth. The four unit shifts then suffice.
Word-level work remains to verify those depths and the four entries
in the table at the starting word. No safety or ending assumption is
added to the general step.

## Regeneration under one pair

Append nonzero $a,b$. Put $Y=A(wa)=B-aA^2$, $Z=B(wa)$,
$U=A(wab)=Z-bY^2$ and $V=B(wab)$. The explicit
[second response](../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
and the ghost reduction give

$$
Z=A^3+aA^4+A^5+O(t^{36m}),\qquad
V=Y^3+bY^4+O(t^{54m}).
$$

Only the first two input rows are needed here. In the first update
$A^5$ agrees with a cube below $33m-1$ because the first possible
noncube factor occurs at $9m-1$ and four further factors contribute
$24m$. Similarly $Y^4$ agrees with a cube below $51m-1$.
The power lemma proves this using polynomial representatives.

* `Start.windows` derives every hypothesis of the leading and wide
  transport laws for the actual appended responses.
* `Rows.pair` uses the two-step growth of the scalar cutoffs and
  the depth bounds $6m,12m$ to propagate the whole family of rows.
* `Start.next` regenerates the entire starting condition at $3M$,
  with trits $x,\beta-a$. This allows repeated pairs even if
  $\beta-a=0$.
* `Start.two_pairs` applies the composite law to four actual
  nonzero digits $a,b,c,d$. For $N\le17m-1$, the discrepancy
  class shifts by $120m$ with multiplier
  $ac(1+b(\beta-a))(1+d(\beta-a-c))$.

These results leave the starting support checks explicit. They do
not extend the precision of the leading map or certify a census.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Response18
lake env lean ../research/chapter18/formal13/Audit.lean
```

The targeted build passed. All 23 audited declarations reported
only `[propext, Classical.choice, Quot.sound]`.

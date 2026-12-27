# Cycle 8 · Reading an incoming Witt digit

[Lean module](../../../lean/WittCarryAtlas/Binomial/Parent18.lean) · [Axiom audit](Audit.lean) · [Cycle-seven decoder](../decoder/README.md)

Base `ef17ce16c0a21933c879eefc7cd8bb10ed989f3f`. Lean 4.30.0.

## Two labeled responses

Write $A,B$ for the parent responses, $A',B'$ for the responses after
appending a nonzero digit $b$. Here the four polynomials come from
actual ternary Witt addition. Let $d$ be the order of $A$. The equation $B-A'=bA^2$ implies

$$
b=[t^{2d}]B(f)-[t^{2d}]A'(f)
$$

for any polynomial parameter $f$ of order one. The two readings must
use the **same** parameter. Their difference survives because the first
coefficient of $A^2$ is one and its order is even. This holds for every parent word, without safety, depth-pair or
sparsity assumptions. This uses a parent reading outside the child-only measurement.

## Reading earlier coefficients using the child

Now assume the parent is safe and unit-ending with depths $(36k,54k)$.
The safety theorem gives $B'=A^3$ strictly below $144k$. Indeed the
parent scale is $\min(3\cdot36k,2\cdot54k)=108k$. The trigger of
either child is $s=B'_{108k}=A_{36k}$. With $g=s(A'+B')$ and
$E=sB'-(A')^2$, the digit formula is also $b=B_{72k}-s g_{72k}$.

Assume the only possible nonzero coefficient of $g$ below $72k$ is
at $54k$. For $36k<j<48k$ put

$$
R_j=E_{3j}-g_{54k}g_{3j-54k}.
$$

Then $R_j=s A_j$. The proof uses $E=sA^3-g^2$ below $144k$ and
the two cross terms of $g^2$. This gives the signed parent readings
at $42k$ and $44k$ by using $E_{126k}$ and $E_{132k}$.

If $E$ also vanishes strictly below $126k$, $A$ has no support
strictly between $36k$ and $42k$. Applying the same square calculation
to $A$ now gives

$$
g_{36k+j}+g_{72k}R_j=s B_{36k+j}+B_{72k} A_j.
$$

The right side depends only on the parent. At $j=42k,44k$ the left
side involves $g_{78k}$ and $g_{80k}$ respectively. The identity
holds for either sibling satisfying the two support conditions.

The finite graph coverage, support census, decoder lookup and
minimality of the query set remain separate. The formulas hold for
all positive scales meeting the hypotheses.

## Replay

From `lean/` run

```sh
lake build WittCarryAtlas.Binomial.Parent18
lake env lean ../research/chapter18/formal8/Audit.lean
```

The module imports `WittCarryAtlas.Binomial.Recovery18` and
`WittCarryAtlas.Ternary.FourBranches`. In
`WittCarryAtlas.Binomial.Parent18`, the general theorems are
`intrinsic` and `square_gap`. The restricted parent results are
`Parent.cube`, `Parent.trigger`, `Parent.read`, `Parent.digit`,
`Parent.discrepancy`, `Parent.extract`, `Parent.parent_gap` and
`Parent.sibling`. The module build passed. All ten declarations
reported exactly `[propext, Classical.choice, Quot.sound]`.

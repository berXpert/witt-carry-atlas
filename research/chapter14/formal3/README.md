# C14.89 · Which two coordinates can be deleted?

Astra Lean · Cycle 3, task 4 · `codex/lean-14-scope3` · reviewed base `36a6a103c44a2a9a380b4c3952a7710a1698dd97`

[Projection.lean](Projection.lean) proves the linear algebra step of [C14.83](../rank2/README.md#c1483--omit-one-prime-from-each-octic). **Given a two-dimensional radical over $\mathbf F_3$, the restriction to vectors vanishing on the deleted pair is nondegenerate exactly when projection onto that pair is injective on the radical.** Under the two section support patterns this means deleting one coordinate from each octic.

## What the proof uses

Write $B$ for the pairing on vectors indexed by $I$. The file uses `Fin 3` arithmetic and pointwise subtraction. `Laws` requires subtraction in both slots and $B(x,y)=0\Rightarrow B(y,x)=0$, all consequences of alternating bilinearity. `Plane` supplies a bijection $R$ from the nine pairs of trits onto the left radical. This is the cardinality consequence of the dimension hypothesis. The enumeration need not be linear.

For deleted coordinates $i,j$ let $D(x)=(x_i,x_j)$. The retained space is $K=\ker D$. The predicate `Retained` says that if $x\in K$ pairs to zero with every $y\in K$, then $x=0$.

1. In `projection_iff`, two radical vectors with the same projection have difference in $K$ and in the radical. Nondegeneracy on $K$ forces that difference to vanish.
2. Conversely, injectivity of $D\circ R$ gives surjectivity by counting nine pairs (the private lemma `onto`). From any $y$ subtract a radical vector with projection $D(y)$ to obtain a vector in $K$. An $x\in K$ pairing to zero with all of $K$ therefore pairs to zero with every $y$. Now $x$ and zero are radical vectors with the same projection, so $x=0$.
3. For `deletion_iff`, supply $R(p)_i$ and $R(p)_j$ as nonzero multiples of the first trit of $p$ on A and the second on B. The lemma `axes` cancels each multiplier independently. On AA, $(0,0)$ and $(0,1)$ collide. On BB, $(0,0)$ and $(1,0)$ collide. The four examples check AB, BA, AA and BB using scalings 1 and 2.

The pair refers to **deleted** coordinates. In a $1+3$ split a successful deletion leaves two primes from the larger side.

## External hypotheses and replay

The [arithmetic argument](../rank2/README.md#c1483--omit-one-prime-from-each-octic) must supply the pairing in dual bases, its radical and the two section classes. The tame identification, Tate valuation argument and residual exponents prime to three justify the coordinate hypotheses. The Lean file does not derive these facts, identify a matrix determinant with nondegeneracy, or infer dimension two for any fibre. In particular the dimension-four case at $j=6313$ is outside the hypothesis. C14.70 remains open.

From the repository root with the pinned Lean 4.30.0 and `Std` run

```sh
sh research/chapter14/formal3/check.sh
```

The proof and four controls passed with warnings as errors. The three axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No GP or Fourier data enter this replay.

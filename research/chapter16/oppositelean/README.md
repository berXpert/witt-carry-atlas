# Opposite-prefix differences and surviving rank

Astra Lean · C16.55 · `codex/lean-opposite` from
`7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`.

[Survival16](../../../lean/WittCarryAtlas/Survival16.lean) proves a
conditional bound for the [two signed components](../prefix30/README.md).
If their projected stack loses at most $d$ dimensions from full row
rank, the reading has rank at least $(3^j-1)/2-d$. The theorem permits
any correction constant across prefixes for each column.

## Fixed projection

A prefix in `Word j` is a function from $j$ ordered sites to
$\mathbf F_3$. The negation in `opposite` acts on trits separately.
Compare representatives $0,1,2$ lexicographically, starting at the
first site. For each nonzero pair $\{x,-x\}$ take the earlier word.
Negation exchanges the selected and unselected nonzero words, so
`representative_count` gives exactly $s=(3^j-1)/2$ selected words.

The linear map `differences` sends a column $f$ to
$(f(x)-f(-x))_x$ on this fixed set. Write $P$ for the map. The theorem
`differences_const` proves invariance under a constant shift. In
particular subtracting the zero-prefix value first has no effect.
The theorem `differences_rank` shows that applying $P$ cannot increase rank.

## Exact hypotheses

Work over any field $K$ on a finite-dimensional space $V$ of column
coefficients. The prefix labels are ternary regardless of $K$. Let
$D,E,C$ be linear maps from $V$ into $K$-valued functions on prefixes.
Assume that for each $v$ there is a $c_v$ such that at every prefix $x$,
$$
 (Cv)(x)=(Dv)(x)+(Ev)(x)+c_v.
$$
Write $r$ for image dimension, and $T(v)=(PDv,PEv)$. Then
`opposite_certificate` and `opposite_stack` prove
$$
 r(T)\le r(PE)+r(PC),\qquad
 2s\le r(T)+d\ \Longrightarrow\ s\le r(C)+d
 \quad(d\in\mathbf N).
$$
In particular the bound applies even if full row rank fails. For the
Atlas application take $K=\mathbf F_3$ and use the signed sums, with
their signs included. Identifying the reading through the cubic
formula, certifying the finite ranks and proving uniform growth for
the Witt family remain external to these theorems.
The [one-cut criterion](../central/limit.md) is a written reduction.

## General rank lemmas

For maps $A,B$ with common finite-dimensional domain, restricting
$A+B$ to the kernel of $B$ leaves $A$, and projecting modulo the image
of $B$ leaves the projected $A$. Theorems `kernel_bound`,
`quotient_bound`, `vertical_stack` and `horizontal_stack` give
$$
 r([A;B])=r(B)+r(A|_{\ker B}),\qquad
 r([A\ B])=r(B)+r(\pi A)
$$
with each added term at most $r(A+B)$. Here $\pi$ is the quotient by
the image of $B$. The horizontal identity also assumes finite-dimensional
codomain. Theorems `projected_stack`, `stack_defect` and `full_stack`
carry these bounds to a common output projection. These arguments use
only Mathlib.

## Verification

Lean 4.30.0 and Mathlib `c5ea00351c28e24afc9f0f84379aa41082b1188f`
checked the module with temporary object files. All [14 public theorem
reports](../../../lean/Audit16Survival.lean) list only `propext`,
`Classical.choice` and `Quot.sound`. Equivalent commands from the
repository root follow.

~~~sh
cd lean
lake build WittCarryAtlas.Survival16
lake env lean Audit16Survival.lean
~~~

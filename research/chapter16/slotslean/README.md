# C16.55 · Two slots, row intersections and odd witnesses

Astra Lean · `codex/lean-slots` from
`2a3fb9d85b97a0305ad905b4466570ab861bfaf9`.

[Slots16](../../../lean/WittCarryAtlas/Slots16.lean) proves that the
reverse kernel certificate counts exactly the dimensions of the first
projected slot outside the row space of the second. It also characterizes
both kernel gains by families of odd linear tests. The [Witt coefficient
identities](../oppositerecurrence/README.md) are inputs to the application.
The module proves the linear algebra, including the projection on actual
ternary prefix labels.

## Corrections and row spaces

Let $X$ be a finite-dimensional space of suffix coefficients over a field
$K$. The four linear maps $U,V,A,B$ send $X$ to functions on ternary
prefixes of length $j$. The hypothesis `Corrected` is
$$
 A(z)(x)=-V(z)(x)+c_z,\qquad
 B(z)(x)=U(z)(x)+V(z)(x)+d_z.
$$
The corrections may depend on the input $z$, but must be constant across
prefixes $x$. In the last intercept with $q=3^n$, take $U=Z_{q+2}$,
$V=Z_{2q+1}$ and $A,B$ the signed cubic sums. On individual suffix columns
the written reduction gives $c_z=1$ and $d_z=-1$. Extend linearly to
suffix combinations. Any additional prefix-constant correction to the
reading vanishes by `projected_correction`.

Write $P$ for the [fixed differences](../oppositelean/README.md) and
$s=(3^j-1)/2$ for their number. The map `projected` applies this same
$P$ to every column. Then `projected_slots` and `projected_reading` give
$$
 PA=-PV,\qquad PB=PU+PV,\qquad P(A+B)=PU.
$$
The row space $R(F)$ in `rows` is the image of the dual map inside
$X^*$. In particular the two slots use the same ambient dual.
`rows_stack` uses the annihilator of a kernel intersection, and
`shear_rows` compares the kernels before and after the block change.
Hence `slot_rows` proves equality of subspaces
$$
 R([PA;PB])=R(PU)+R(PV).
$$

Let $r$ denote image dimension and let
$D=\dim(R(PU)\cap R(PV))$. Theorems `stack_intersection`, `slot_rank`
and `slot_full_iff` give
$$
 r([PA;PB])+D=r(PU)+r(PV).
$$
The stack has rank $2s$ exactly when both slots have rank $s$ and the
two row spaces have zero intersection. The individual ranks alone do
not guarantee this.

For the forward and reverse kernel gains
$g_A=r(PA|_{\ker PB})$ and $g_B=r(PB|_{\ker PA})$, `slot_gains` proves
$$
 g_A+r(PU+PV)+D=r(PU)+r(PV),\qquad g_B+D=r(PU).
$$
For example, bounding $D$ from above by $d$ and proving $r(PU)\ge m+d$
would certify $g_B\ge m$. No full row rank assumption is needed.

## Which witnesses suffice?

Now take $K=\mathbf F_3$. Choose $m$ suffix combinations $z_i$ and
linear tests $L_i$ on prefix functions. The structure `OddFamily`
requires
$$
 L_i(f(-\cdot))=-L_i(f),\quad
 L_i(Uz_i)\ne0,\quad
 L_i(Uz_k)=0\quad(i<k).
$$
The upper triangle matters. Distinct inputs and nonzero diagonal
evaluations alone permit all output columns to coincide.

`differences_zero_iff` identifies the kernel of $P$ with exactly the
even functions. An odd test annihilates these functions, so
`factor_odd` factors it through $P$. Then `triangular_bound` rules out
a nontrivial dependence by testing the first nonzero coefficient.
The following bounds are equivalences when the tests and suffix
combinations can be chosen freely.

| Bound | Necessary and sufficient existence condition |
|---|---|
| $r(P(A+B))\ge m$ | An odd family of size $m$ for $U$ |
| $g_A\ge m$ | Such a family with every $(U+V)z_i$ even |
| $g_B\ge m$ | Such a family with every $Vz_i$ even |

For the forward implications from witnesses see `reading_witnesses`,
`forward_witnesses` and `reverse_witnesses`. For the converses,
`odd_family_iff` takes basis vectors in the projected image, chooses
preimages and extends coordinate functionals to the ambient space.
Pulling them back through $P$ makes them odd. `independent_slots_iff`
applies the same construction on $\ker PV$, and `kernel_families_iff`
handles both gains. The existential construction allows arbitrary linear
combinations. It does not guarantee a prescribed monomial or a selected
set of original columns.

**Example outside the Witt family.** At $j=1$ take one suffix
coordinate $z$, slots $(Uz)(x)=(Vz)(x)=zx$, and zero corrections.
The test $f\mapsto f(1)-f(-1)$ and $z=1$ give an odd family of size
one. Both $PV$ and $P(U+V)$ have trivial kernel, so both kernel gains
are zero. The sums and tests in this example are elementary calculations
outside the Lean module.

## Propagation across cuts on one table

The [Tails16 namespace](../../../lean/WittCarryAtlas/Slots16.lean#L389)
proves Vela's defect bound. Fix any field and *the same two tables* on ternary words
at both cuts. Write $j=k+\ell$. Move the $\ell$ sites just after $k$
from the suffix to the prefix and keep the remaining suffix labels
in a common finite set $R$. Use all $3^\ell$ possible tails at the
earlier cut. For the two projected blocks at cut $a$, define
$$
 d_a = 3^a-1-r([P_a U_a;P_a V_a]).
$$
This counts all row relations, including dependencies within each
slot as well as the intersection between slots. The theorem
`table_defect` gives
$$
 d_j\ \ge\ \frac{3^\ell+1}{2}\,d_k.
$$
In particular, `earlier_full` forces the earlier stack to have full
row rank whenever $d_j<(3^\ell+1)/2$. For a one-site move, even one
missing dimension at the later cut still forces full earlier rank.

**How the relations extend.** For an old representative $x$, all
$(x,t)$ are later representatives because the old prefix already
decides the comparison with its negative. The map `foldRows` reads the
coordinate $(x,0)$ once. For each nonzero tail pair it sums the
coordinates $(x,t)$ and $(x,-t)$. On a table column $f$ this gives
$$
 \big(f(x,t)-f(-x,-t)\big)+\big(f(x,-t)-f(-x,t)\big)
 =\big(f(x,t)-f(-x,t)\big)+\big(f(x,-t)-f(-x,-t)\big).
$$
Thus each orbit gives a column in the earlier image, using the same
suffix inputs in the two slots. There are $(3^\ell+1)/2$ orbits.
The map on ambient row coordinates is surjective. For each orbit
put the requested value on its chosen tail and set the other entries
to zero. This uses the fact that all selected later coordinates are
distinct, proved by `extendPair_injective` and `tail_not_opposite`.

The map `liftRelations` takes a tuple of earlier relations, one per
orbit, and adds their pullbacks. Every pullback annihilates the later
image. Surjectivity on ambient coordinates makes the map on relations
injective by testing one orbit at a time. The dimension inequality
`block_defect` follows from this injection.

**Exact scope.** The more general theorem `tail_defect` assumes
`CommonSlices`. For each later suffix combination $z$ and tail $t$,
there must be a single earlier input $w$ giving the two later
slices at $(x,t)$ for every $x$, up to one prefix-independent constant
in each slot. In `table_slices` the input $w$ is $z$ on tail $t$ and
zero elsewhere. The theorem `corrected_defect` also transfers the
inequality to the two signed components under `Corrected` at both
cuts. These are statements within a fixed pair of tables. Comparing
different word lengths or inferring a lower bound on a later rank from
an earlier rank would require more information.

## Scope and replay

No concrete table, determinant, recurrence, or growth rate is certified
by this module. A single nonzero odd witness for the sum need not
satisfy either evenness condition. Constructing enough witnesses for
the [one-cut criterion](../central/limit.md) remains open.

The module was compiled directly with Lean 4.30.0 and Mathlib
`c5ea00351c28e24afc9f0f84379aa41082b1188f` using temporary object
files. The [40 axiom reports](../../../lean/Audit16Slots.lean) cover
every public theorem in both namespaces and list only `propext`,
`Classical.choice` and `Quot.sound`. Equivalent commands from the
repository root follow.

~~~sh
cd lean
lake build WittCarryAtlas.Slots16
lake env lean Audit16Slots.lean
~~~

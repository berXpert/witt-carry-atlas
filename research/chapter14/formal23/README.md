# C14.169 · Two-section deletion and an even-order certificate

Astra Lean · Cycle 23, task 4 · `codex/lean-14-kernel23` · base `fc09d58cbb8ea4cdb308166361c7094a9fed132f`

## Deleting two coordinates

[Deletion.lean](Deletion.lean) models the coordinate set as an arbitrary
fixed part $F$ and $r$ remaining indices. Values lie in $\mathbf F_3$.
`FixedInvertible` says that a vector supported on $F$ pairing to zero
against every vector supported there vanishes on $F$.

For each of two radical vectors $u,v$ assume a nonzero fixed coordinate.
Then `outside` forces each to have a nonzero remaining coordinate.
Assume also disjoint supports outside $F$. The theorem `deletion` finds
distinct such indices $i,j$ and, given $r\le12$, proves
$r=(r-2)+2$ and $r-2\le10$. Thus the retained tail has order $k=r-2$
even at the endpoint $r=2$.

The theorem constructs a retraction onto the subspace vanishing at $i,j$.
It subtracts $x_i u_i u$ and then clears coordinate $j$ with $v$.
Each nonzero ternary scalar is its own inverse. Disjointness protects the
first zero. The retraction preserves all pairings and testing against
retained vectors alone detects the full radical. The needed invariance
under these subtractions follows from skew symmetry and linearity in the
first argument by `compatible_of_skew`. This gives a coordinate proof of
the deletion step without a rank API.

## Counting directions

[Lines.lean](Lines.lean) proves `direction` for any kernel predicate closed
under scalar multiplication. Trivial kernel is equivalent to absence of a
kernel vector with some coordinate equal to one. Pivot charts can overlap.
For counting, use a basis of a $d$-dimensional kernel and normalize the
**first** nonzero coordinate. For $d+1$ digits a leading zero leaves the
$d$-digit problem, while a leading one leaves $3^d$ choices.
Lean takes this recurrence as the definition of $L(d)$ and proves
$2L(d)+1=3^d$, $L(d)=(3^d-1)/2$ and $L(d)=0\iff d=0$.
The basis identification with a concrete kernel remains external.

For a list of $(k,d)$ satisfying $k\equiv d\pmod2$, `evenRows` keeps
the even orders, including zero. Using [C14.165](../formal22/README.md),
`even_test`, `even_bound` and `hit` prove
$$
L(d)<4\iff d=0\quad(k\text{ even}),\qquad
4\,\#\{k\text{ even},d>0\}\le\sum_{k\text{ even}} L(d).
$$
A total strictly below four times the number of even rows forces a
success in the original list. The strict inequality excludes empty
subsamples. The row $(2,2)$ attains four and fails, while $(1,1)$
fails at one line and has penalized cost four.

## Inputs still needed

* [C14.114](../rank10/README.md#which-omissions-work) supplies the
  arithmetic section interpretation. On the appropriate side a nonzero
  coordinate requires multiplicity prime to three. The two marked sides,
  the fixed invertible restriction and the bound on remaining distinct
  primes are inputs from the [family argument](../family22/README.md).
* Ordinary Schur elimination on the fixed part, even rank of the
  alternating residual form and [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test)
  supply the residual nullity, parity and Selmer dimension $2+d$.
  Independent sections give rational rank two when $d=0$.
* For C14.70 one still needs nonempty even subsamples with mean line
  count below four at unbounded minimum weight, or the corresponding
  penalized bound on all orders, and the signed transfer. The finite
  implication needs no uniform gap. No prime average is proved here.

Run from the repository root using Lean 4.30.0 and Std.

```sh
sh research/chapter14/formal23/check.sh
```

This compiles C14.165's Tail module and both proofs with warnings as
errors. Axiom reports use at most `propext`, `Classical.choice` and
`Quot.sound`.

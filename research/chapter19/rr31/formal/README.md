# RR31 · Separate equations and joint agreement

Base `05d4b38460ddf8556bffed4414b15704ed580d18`. The
[Lean module](../../../../lean/WittCarryAtlas/RR31.lean) uses the
[RR21 ternary spaces](../../rr21/README.md). It proves the interpolation
criterion and the obstruction quotient argument in one degree.

## Reading spaces

Let P index the parent residual sites and $S_i$ the projected parents
seen on slice $a=i$ of a chosen [RR29 support](../../rr29/README.md).
Let $K_j$ be the readings on P of parent grid equations of degree at
most j, with negative degrees giving the zero space. Work with tuples
indexed by $(i,p)$, ignoring coordinates where $p\notin S_i$.

* `separate` consists of tuples whose restriction to each slice agrees
  with some reading in $L=K_d$. The three witnesses may differ.
* `joint` consists of tuples matching a single
  $u+a v+a^2 w$ with coefficients in $L,M,N$ respectively. For a
  degree-d grid equation take $L=K_d,M=K_{d-1},N=K_{d-2}$.

This model applies when the selected sites have $b=0$ and the child
grid carries all three horizontal lifts at $b=0$. Set b to zero and
reduce $a^3=a$ on affine readings. All three coefficients then vanish
on the parent grid by interpolation. Conversely lifting three parent
equations with the indicated degree bounds gives a child equation.
These geometric hypotheses and the polynomial interpretation are
external to the Lean model.

## Exact degree test

The theorem `glue` assumes $M,N\subseteq L$. A tuple belongs to
`joint` exactly when there exist extensions $r_i\in L$ of its slice
readings to P for which

$$
v=r_2-r_1\in M,\qquad
w=(r_1-r_0)-v=-(r_0+r_1+r_2)\in N.
$$

The constant term is $u=r_0$. The tests concern simultaneous choices
of extensions on the entire parent set. Merely picking one extension
per slice and failing these tests cannot rule out other choices.

| Question | L | M | N |
|---|---|---|---|
| Joint agreement in degree d | $K_d$ | $K_{d-1}$ | $K_{d-2}$ |
| General agreement in degree d+1 | $K_{d+1}$ | $K_d$ | $K_{d-1}$ |
| Interpolation in degree d+1 of degree-d witnesses | $K_d$ | $K_d$ | $K_{d-1}$ |
| Interpolation in degree d+2 of degree-d witnesses | $K_d$ | $K_d$ | $K_d$ |

For the third row `one_more` leaves just the condition on w. In the
fourth row `two_more` proves that separate agreement suffices.

## Obstruction and survival

The map `split` on tuple classes quotients first by joint readings and
then by separate readings. Its kernel `Obstruction` identifies the
space of separately attainable tuples modulo joint equations. The
theorem `survives` says that a separate tuple gives a nonzero obstruction
exactly when no joint witness exists with the given degree bounds.

Take E to be the parent sum of equation spaces in degree d. If parent
evaluation respects subtraction and sends E into joint readings,
`liftParent` descends to the parent compatibility quotient. The map
`induced` takes the intersection of the three slice kernels into
`Obstruction`. Under the additional assumption that joint grid
agreement implies membership in E, `induced_injective` proves this
map is injective. The reflection assumption needs a separate argument
at the concrete cuts. No surjectivity onto all tuple obstructions
is claimed.

## Replay

From the repository root with the pinned toolchain run

```sh
(
  set -e
  cd lean
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  mkdir "$tmp/WittCarryAtlas"
  export LEAN_PATH="$tmp"
  lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
  lean WittCarryAtlas/RR31.lean
)
```

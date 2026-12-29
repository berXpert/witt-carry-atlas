# RR27 · Projecting a preserving set onto every slice

Base `245636c3a609d2ac2d89170f5dfbf2c9ab10b749`.
The [Lean module](../../../../lean/WittCarryAtlas/RR27.lean) uses the
[equation criterion](../../rr26/formal/README.md) for preservation.
A selected set preserves a degree if every polynomial of that degree
vanishing on the set lies in the sum of the grid and residual equation
spaces. Here degree means filtered degree, or homogeneous degree after
setting the homogenizing variable to one.

Let F be selected sites at 54. In a fixed slice $a=k$ project away b to
obtain the parent set $S_k$. The three sets may differ. Suppose x of
degree at most d vanishes on $S_k$. Then
$$
f=((a-k)^2-1)x
$$
vanishes on F and has degree at most $d+2$. The multiplier takes value
$-1$ on the chosen slice and zero on both others. If F preserves
degree $d+2$, write $f=g-r$ with g a grid equation and r a residual
equation. Extract the quadratic coefficient on horizontal lines by
$$
T(y)(p)=-\sum_{a\in\mathbf F_3} y(p,a,0).
$$
The degree of $T(y)$ is at most d for y of degree at most $d+2$.
Indeed terms of a-degree zero or one sum to zero, and every remaining
term has parent degree at most d. On the parent grid $T(g)=0$ and
$T(f)=x$, so $x+T(r)$ is a grid equation. On any certificate of
parents carrying all horizontal lifts, $T(r)$ vanishes. If that
certificate preserves degree d then $T(r)$ lies in the parent sum of
equation spaces. Subtraction shows x lies there too.

* `Model` records the evaluation hypotheses, availability of the
  horizontal grid and certificate lines, and sufficiency of that
  certificate. The above degree statements for multiplication and
  extraction appear as the fields `mul` and `coeff`.
* `recover` verifies the ternary interpolation step. `project` proves
  the implication from preservation at $d+2$ to preservation at d
  on each projected slice.
* `triple` lifts injections into the three parent sets to one injection
  into F, choosing one b for each distinct parent within its slice.
  `lower_bound` combines these results over all degrees, assuming
  the [192-parent bound](../../rr26/README.md), to construct an
  injection from `Fin 576` into F.

The concrete [horizontal fibers](../../rr25/README.md), polynomial
model, parent bound and attaining set are external inputs or checks.
The formal proof does not assume a common projection across slices.

From the repository root with the pinned Lean toolchain run

```sh
(
  set -e
  cd lean
  tmp=$(mktemp -d)
  trap 'rm -rf "$tmp"' EXIT
  mkdir "$tmp/WittCarryAtlas"
  export LEAN_PATH="$tmp"
  lean -o "$tmp/WittCarryAtlas/RR21.olean" WittCarryAtlas/RR21.lean
  lean -o "$tmp/WittCarryAtlas/RR26.olean" WittCarryAtlas/RR26.lean
  lean WittCarryAtlas/RR27.lean
)
```

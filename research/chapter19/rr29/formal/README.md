# RR29 · What each projected slice must retain

Base `0476aa402d502eb52f3b0d93436b436b4162e525`.
The [Lean module](../../../../lean/WittCarryAtlas/RR29.lean) specializes
[RR27 slicing](../../rr27/formal/README.md) using the
[RR28 reading model](../../rr28/formal/README.md).

## A surjection even for incomparable subsets

At the transitions 33 → 36 and 42 → 45 use the old coordinates p
and the two appended coordinates a and b from the
[RR23](../../rr23/README.md) and [RR24](../../rr24/README.md) fiber
tables. Every parent in the grid G and every parent in the
opposite-sign chart O carries all three horizontal lifts
$(p,a,0)$ in the corresponding lifted set. This also holds in the
zero-shift control. Other parents can behave differently.

Let F preserve the child compatibility quotient in degree $d+2$.
For $k\in\mathbf F_3$, write $S_k=\{p:\exists b,\ (p,k,b)\in F\}$.
Let V be the space of polynomials of degree at most d and $I_A$ the
equations vanishing on A in V. Then the identity on V gives a
surjection

$$
V/(I_G+I_{S_k})\longrightarrow V/(I_G+I_O).
$$

Thus each slice has at least the opposite-chart defect in each
degree when F preserves all degrees. This conclusion requires neither
$O\subseteq S_k$ nor $S_k\subseteq O$. In particular, no assumption
that O preserves the entire parent defect is needed.

## Formal argument

* `Lines.chart` instantiates the RR27 model using $I_O$ for the
  parent residual equations. Sufficiency of O for that target follows
  directly from $I_O\subseteq I_G+I_O$.
* `Lines.project` proves that any equation x on the projected slice
  belongs to $I_G+I_O$. Multiply by $(a-k)^2-1$ to obtain a child
  equation on F. Preservation puts this equation in the sum of the
  lifted grid and residual equation spaces. Taking the negative sum
  over the three horizontal lifts recovers x. Each summand from
  the decomposition gives an old equation on its respective set.
* `Lines.inclusion` adds the grid equations, yielding
  $I_G+I_{S_k}\subseteq I_G+I_O$. The map `Lines.toChart` keeps
  the same representative. `Lines.onto` proves surjectivity and
  `Lines.kernel` characterizes classes mapping to zero.

The model assumes subtraction-compatible evaluations, the horizontal
fibers and degree bounds for multiplication and extraction. The latter
bound follows for polynomials since summing over a kills a-degree
zero and one, leaving parent degree at most d. Instantiation with the
carry equations, numerical dimensions, support minima and enumeration
of profiles are external to this theorem.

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
  for mod in RR21 RR26 RR27 RR28; do
    lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
  done
  lean WittCarryAtlas/RR29.lean
)
```

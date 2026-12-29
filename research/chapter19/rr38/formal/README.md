# RR38 · Joint ranks with a marked prefix

Base `95d4c5926ef870aba6a91c977f5fa38894c39b85`.
[Lean source](../../../../lean/WittCarryAtlas/RR38.lean) · [RR37 transport and rank](../../rr37/formal/README.md)

## Simultaneous conditions

Assign weight zero to Z and weights 1 through 21 to the successive
paired offsets, starting at $-2187$ and ending at 45. The predicate
`Cut` says that a linear form has no coefficients above the chosen
weight. Theorem `cut_iff` expresses prefix preservation in the
coefficient action. An output coefficient at weight j is zero if
all input coefficients of weight at least j are zero. For a linear
map this is the triangular substitution test on the variables.

The structure `Filtered` records an invertible difference-preserving
substitution L fixing Z, satisfying $E(Lu)=E(u)$ on the grid and
preserving membership in every prefix in both directions.
Theorem `certificate` derives this from an explicit inverse, forward
and reverse cutoff checks, linearity, fixation of Z and
$E(Lu-u)=0$ for every u.

## Joint count obstruction

With f and g the actions on two pairs of consecutive graded pieces,
suppose $q(f(u)m)=g(Lu)p(m)$ for every u and m. It suffices for p
to be surjective and q injective. A probe is any expression in a
tuple of linear forms and Z made with differences. These include
sums by `plus_eval`. Theorem `Probe.transport` commutes evaluation
of each probe with L. By [RR37](../../rr37/formal/README.md),
the image of the corresponding multiplication has the same size
on the two sides. Over the ternary field rank r means image size
$3^r$.

Theorem `marked_counts_iff` matches **tuples** with prescribed weight
bounds, grid readings and simultaneous ranks of a list of probes.
Applying L to every entry at once preserves all conditions and is
bijective. The same entries must realize all the rank tests, so no
independence of their distributions is assumed.

Specifically `slope_counts_iff` uses triples $(X,T,Y)$ with X in
the first prefix, T and Y unrestricted through weight 21, and
grid readings those of $U_{-2187},U_{45},U_0$ respectively.
The simultaneous ranks are

$$
(\rho(X+Z),\rho(T),\rho(Y),\rho(Y+X+T))=(3,1,2,2).
$$

Any graded intertwiner with a filtered pointwise substitution
preserves the number of such triples, whether or not it comes from
a map of selected sites. The specific grid, orbit representatives,
finite counts and reductions of the search to smaller spaces are
external. The axiom audit of `slope_counts_iff` lists `propext`,
`Quot.sound` and `Classical.choice` for the finite enumeration
transport. The prefix and certificate theorems list only `propext`
and `Quot.sound`.

## Replay from the repository root

~~~sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32 RR35 RR36 RR37; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR38.lean
)
~~~

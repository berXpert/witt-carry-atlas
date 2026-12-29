# RR33 · Minimal relations and multiplication cycles

Base `40e9188a5f321f4e6a77f140d7f9ae5a27cd3a9a`.
[Lean source](../../../../lean/WittCarryAtlas/RR33.lean) · [RR32 module](../../rr32/README.md)

## Formal result

Over ternary coordinate spaces take subtraction-preserving maps
$\mu:T\to F$, $q:T\to U$, $\pi:F\to M$, $m:U\to M$ with
$\pi\mu=mq$ and both $\mu,q$ onto. In `WittCarryAtlas.RR33.Square`,
`previous_relation` and `boundary_cycle` give the inclusions for the
quotients below. Theorems `on_lift`, `bijective` and `respects_diff`
prove that the rule

$$
\ker\pi/\mu(\ker q)\longrightarrow\ker m/q(\ker\mu),
\qquad [\mu t]\longmapsto[qt]
$$

is independent of lift, bijective and preserves differences on
representatives. The key step is `Map.exchange`. If $\mu t=\mu y$
with $qy=0$, then $t-y$ belongs to $\ker\mu$ and maps to $qt$.
Interchanging the maps proves the converse. Applying this to differences
of lifts gives exactly the equivalence of the two equality tests.

## Application outside Lean

Take the homogeneous polynomial ring $S$ over $\mathbf F_3$ with
variable space $V=S_1$ including the homogenizer. Present the graded
RR32 cokernel $M$ by a free module $F$ on a basis of $M_1$ via
$\pi:F\to M$. This uses RR32 generation in degree one. For $d\ge2$
take the square with top map $\mu:V\otimes F_{d-1}\to F_d$ and
bottom map $m:V\otimes M_{d-1}\to M_d$ given by multiplication.
The vertical maps are $q=1\otimes\pi_{d-1}$ and $\pi_d$. Generation
makes $q,m$ onto and monomial factorization makes $\mu$ onto.

Writing $R=\ker\pi$, the old relations $\mu(\ker q)$ are exactly
$V R_{d-1}$ by expansion in the variable basis. Each basis element
$x_i\otimes p e$ of the top source maps to the monomial $x_i p e$.
In a fiber over one monomial, kernel coefficients sum to zero, so
pair differences span the kernel. Each such difference has form
$x_i\otimes x_j n e-x_j\otimes x_i n e$. Applying $q$ gives precisely
the span of the Koszul boundaries
$x_i\otimes x_j y-x_j\otimes x_i y$ with $y\in M_{d-2}$, since the
images of $n e$ span that piece. At $d=2$ there are no pairs and
$M_0=0$.

Thus the number of minimal relations in degree $d$ is
$(\dim V)\dim M_{d-1}-\dim M_d-\dim q(\ker\mu)$.
Degree one has no relations by the basis choice. If $M$ ends in
degree $D$, only $2\le d\le D+1$ can contribute, through 7 at 36 and
9 at 45 including the control. The polynomial interpretation, concrete
ranks and module comparisons remain external to the Lean theorem.

## Replay from repository root

```sh
(
set -e
cd lean
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
mkdir "$tmp/WittCarryAtlas"
export LEAN_PATH="$tmp"
for mod in RR21 RR32; do
  lean -o "$tmp/WittCarryAtlas/$mod.olean" "WittCarryAtlas/$mod.lean"
done
lean WittCarryAtlas/RR33.lean
)
```

# RR27 · Two trits of freedom in minimum sets

Base `245636c3a609d2ac2d89170f5dfbf2c9ab10b749`. This finite
research calculation uses the [RR25 fibers](../../rr25/README.md),
the [RR26 classification](../../rr26/README.md) and the [RR27
reduction](../README.md) of every minimum to 192 complete a-lines,
each at some fixed b over its parent.

## Exactly nine choices of displacement

Let $x=U_{-2187}$ and $s=V_{-2187}$. Above each eligible minimum
parent set the allowed functions are exactly

$$
b=\alpha(U_{51}+V_{51})+\beta(s+x),\qquad
\alpha,\beta\in\mathbf F_3 .
$$

Eligibility excludes diagonal fibers. This leaves 2,916 parent sets.
In the notation of RR26, the 170 O parents allow only $b=0$. The
remaining parents consist of twelve opposite-sign M sites (block A),
eight E sites (block B), and an equal-sign M pair (block P). All 22
allow every displacement. Of twelve possible pairs, nine admit lines.
Each determines the E set through the RR26 compatibility rule. This
leaves only nine small configurations to examine.

Both displayed readings vanish on O. They are restrictions of linear
grid equations. For the second use $(s-x)+2(V_3+x)$ since $V_3=0$
on these residual parents. The first reading is nonzero throughout A
and zero on B, the second zero on A and nonzero throughout B. Thus
the choices are distinct. Every choice works by the invertible linear
change of b subtracting the corresponding grid equation. It fixes
the extended grid pointwise and sends these lines to the zero lift,
which preserves by the product formula. This gives
$2,916\cdot9=26,244$ minimum sets.

## Why these exhaust the choices

Enlarge any successful minimum by all O lines at zero displacement.
Success persists by monotonicity. Write Y for the enlarged set of
parents and g for its displacement function. For a subset U of Y
let $C'_d,K'_d$ be the degree-at-most-d readings **on Y supported
in U**, restricted to U. For K the polynomial must vanish on the
old grid. Write $C_{d-1}(U)$ for unrestricted readings on U.

Suppose g is supported in U and $C'_d$ fills all functions on U.
For every polynomial f of degree at most $d-1$ there is an old
polynomial H of degree at most d agreeing with gf on Y. Then
$H-bf$ vanishes on the selected lines. By preservation it is zero
in the full compatibility quotient. At $a=b=0$ this implies H is
zero in the old quotient for Y, since the full residual includes
the zero lift of every parent and the grid includes its zero lift.
Consequently $gf\in K'_d$. Equivalently each vector

$$
h\cdot f,\qquad h\in(K'_d)^\perp,\quad f\in C_{d-1}(U)
$$

gives a linear constraint on g by dot product, with pointwise
multiplication inside the vector. One can replace g throughout by
g minus any linear grid reading L. Use $H-(b-L)f$ in that case.

The [checker](check.py) verifies the same ranks for all nine configurations.
Each row has $C'_d$ of full dimension.

| d | U | size | $\dim K'_d$ | $\dim C_{d-1}(U)$ | rank of constraints | coordinates involved |
|---|---|---:|---:|---:|---:|---|
| 4 | A, B, P | 22 | 21 | 21 | 11 | A only |
| 3 | B, P | 10 | 9 | 9 | 7 | B only |
| 2 | P | 2 | 1 | 2 | 2 | P only |

Thus on A only one independent direction remains. Subtract a multiple
of the first grid reading to make g zero there. The next row leaves
one direction on B. Subtract the corresponding multiple of the second
reading, which leaves A unchanged. The final row forces zero on P.
This proves necessity without enumerating all $3^{22}$ functions.

The computation reuses the RR26 independent filtration, putting U
in the low bits so rows with pivots there span the supported spaces.
It computes the indicated constraints from bases and checks their
support. From this directory run
`python3 -B check.py /path/to/51.txt | diff -u expected.txt -`
with pipefail enabled, using the RR27 regenerated offset-51 keys.

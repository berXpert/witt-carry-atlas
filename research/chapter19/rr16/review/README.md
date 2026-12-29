# RR16 · Independent audit of residual lines

Base `935933accc65f414e0e78d185564e4c640705f20`, [forecast](../forecast.md)
`f95e2b9`. These are finite checks outside Lean.

## Which lines lie on the arithmetic image?

Use the [RR15 direction](../../rr15/README.md)
$d=e_{U_{27}}-e_{V_{27}}$. Two points p have the same line exactly
when their values of $p-U_{27}(p)d$ agree. Group the 132 residual
observations by this invariant and intersect each resulting ambient
line with **all** [26,376 observations](../../rr8/image/README.md).
Every intersection stays in one residual group.

Write $x=U_{-2187}$, $s=V_{-2187}$ and $w=V_0$. Depth 32814
uses the special group labels $(x,0,0)$.

| Group type | Groups | Lines per group | Image points per line |
|---|---:|---:|---:|
| Depth 32814 | 2 | 18 | 1 |
| Other, $s=x$, $w\ne0$ | 4 | 3 | 2 |
| Other, $s=x$, $w=0$ | 2 | 3 | 3 |
| $s=-x$ | 6 | 3 | 3 |

Thus 36 singletons, 12 pairs and 24 full lines account for all
$36+24+72=132$ residual points. A pair parallel to d has its third
point outside the image precisely in the second row of the table.

## The published examples

The [checker](check.py) first runs the [RR14 verifier](../../rr14/review/check.py)
on the [nine rows](../../rr14/rows.txt), covering 212,784 vanishing
moments. For each of the three allocations it groups the 23 residual
sites into three triples and seven pairs and computes all sixteen
normalized differences within groups. Each gives d. For each pair
$p,r$ it checks the third point $-p-r$ directly. Three completions
belong to the image and four lie outside. This last count describes
the published examples. The census above applies to every residual
line in direction d.

From this directory replay the [output](expected.txt) with

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```

An optional path to a different set of consecutive RR14-format triples
reports their directions and completion counts. As in the RR14 audit,
use at most one triple per allocation in each file.

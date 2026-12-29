# RR19 · Independent audit of six-line grid configurations

Base `f69072a01e0c63f456b38b73c0b427cb41968729`, [forecast](../forecast.md)
`2efac6c`. The [checker](check.py) reads weighted triples in quotient
order 100, 010, 001. It recovers line sets and labels from the actual
sites without using parameters of the [generator](../construct.py).

## What is checked

* For each weighted row check distinct keys in the [RR8 image](../../rr8/image/README.md),
  unit weights and all 5,456 monomials of degree at most three. The
  [RR17 packed calculation](../../rr17/review/README.md) caches repeated
  monomial vectors. Each byte sum is at most 148.
* Recompute the three quotient coordinates, 14 grid and 23 residual
  sites, and all thirteen grid costs. Recover the allocation, residual
  groups, line labels and seven omitted trits. Require the resulting key
  to occur in the [RR18 classification](../../rr18/README.md).
* Group grid sites by the full intercept at $u=U_{27}=0$ using the
  [RR15 direction](../../rr15/README.md). There are 8,748 grid intercepts
  and all admit three sites. Each witness uses six distinct cells
  $(x,D,q)$ and six lines arranged in three opposite pairs. Two lines
  have three occupied sites and four have two.
* Check zero mass on each line, the first u moment $-D e_C$ per
  $(x,D)$ block and the $qu$ moment $e_B$ per x half. The
  [cell argument](../../rr14/grid/README.md) supplies these equations.

## Counts and scope

Count unordered line sets by sorted intercept IDs. Count supports by
sorted site IDs, ignoring weights. The [output](expected.txt) reports
the counts separately for all three allocations. Each allocation has
39,366 distinct sextets across six sets of cell labels and nine RR18
keys. The 118,098 sextets are distinct across allocations. This audit
checks representative residual cases. Extending the classification to
every residual support requires the [general proof](../README.md).
It does not enumerate all ways to occupy the six selected lines.
All checks on the arithmetic image are external to Lean.

From this directory replay the audit as a stream.

```sh
set -eo pipefail
python3 -B ../construct.py | python3 -B check.py /dev/stdin | diff -u expected.txt -
```

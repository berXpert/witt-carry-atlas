# RR20 · Incidence in Lean

Base `f8bfc1a581b2e909797c7835fd0973cfd2b60c07`, [forecast](../forecast.md)
`fe9ce21`. The [Lean module](../../../../lean/WittCarryAtlas/RR20.lean)
uses Std. Run from the repository root with the pinned toolchain.

```sh
(cd lean && lean WittCarryAtlas/RR20.lean)
```

In namespace `WittCarryAtlas.RR20`, `double_count` applies to any Boolean
incidence relation on two finite lists. If every support meets the
listed sites in k entries, the sum of their frequencies equals k times
the support list length. List entries count with multiplicity. For
RR20 each distinct site and each distinct optimal support is listed
once. The theorem does not require materializing these lists.

* `grid` assumes uniformity, 26,244 grid sites, 2,008,846,980 supports
  and 14 grid sites per support. It derives frequency 1,071,630.
* `sign_balance` weights the two constant sign words by six and
  the other six words by three, following the [RR19 completion
  count](../../rr19/README.md). The total weight is thirty and
  fixing any one sign in any position gives weight fifteen.
* `checks` verifies the numerical sums from the [RR20 classification](../README.md).
  The grid contributes 28,123,857,720 incidences and the residual
  piece 46,203,480,540. Together these equal 37 times the support count.

The RR19 parametrization, absence of repeated supports, grid symmetry,
and the residual incidence classes are inputs from the research argument.
The numerical checks alone cannot distinguish different tables with the
same totals.

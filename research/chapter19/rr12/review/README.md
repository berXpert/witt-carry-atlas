# RR12 · Independent witness audit

Base `4418171b19f03284e98757802b870412baf89a27`, forecast `abd3273`.
The [checker](check.py) reads only the [RR8 image](../../rr8/image/rows.txt)
and the [thirteen rows](../rows.txt) from `f3d93e4`. It rejects duplicate
sites, nonunit weights and off-image points. It computes A, B, C on
the residual set using the RR8 depth field and requires lexicographic
coverage of all triples normalized to first nonzero entry one.

All 5,456 monomials of degrees zero through three in 30 variables
are tested on each row, including cubes. All **70,928** weighted sums
vanish modulo three. The [output](expected.txt) gives the split into
residual and grid points. These checks establish the upper bounds.

## Cross-check of the residual cost

The separate [projection check](residual.py) uses the
[RR11 residual space](../../rr11/review/README.md) of dimension 61.
For nonzero C the 27 projected words give nine possible sets of
six inactive buckets, meaning buckets with zero first moment of u.
For each set we restrict the six second moments to this space.
Adding A leaves the rank unchanged. Thus nonzero A forces a nonzero
second moment in an inactive bucket. Since its mass and first moment
vanish, at least three sites are needed there. The eight active buckets
each need two, giving 19 residual sites. The check also verifies
that the residual moment of $D u^2$ vanishes on the whole space.
See [bounds](../bounds/README.md) for the grid argument.

Both checks are finite and external to Lean. From this directory run

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
python3 -B residual.py
```

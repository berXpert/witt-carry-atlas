# RR13 · Independent joint support audit

Base `a433a1efb1637fab52a91579076d24e4f9c9cc73`, [forecast](../forecast.md)
`99c3a2b`. The [audit](check.py) reads the [three rows](../rows.txt)
as weights in the order 100, 010, 001. It constructs all thirteen
projective combinations without importing the RR13 generator.

## Why the count gives a lower bound

Any independent triple maps bijectively onto the three coordinates
of the quotient. Changing basis to the three coordinate vectors
preserves the union because each site has a column of three weights,
and an invertible transformation preserves whether that column vanishes.
A nonzero column kills exactly four projective directions. Its kernel
has nine vectors, hence eight nonzero vectors or four pairs up to sign.
This leaves nine incidences per occupied site. The audit checks this
for all 26 possible nonzero columns.

The [RR12 lower bounds](../../rr12/bounds/README.md) sum to
$15+3(20)+3(24)+6(30)=327$. A union of 36 sites allows only
324 incidences. The certificate realizes 333 incidences on 37 sites.
Thus joint support 37 is sharp. The argument uses the RR12 theorem
for arbitrary representatives. The audit reads its tabulated bounds.

## Checking the certificate

The [RR12 direct verifier](../../rr12/review/check.py) checks the generated
combinations for membership in the RR8 image, the prescribed pairing
triples and all 70,928 cubic and lower moments. The three coordinate
triples in this check certify independence. The [result](expected.txt)
gives 207 residual incidences and 126 grid incidences, hence 23 residual
and 14 grid sites. All six excess incidences occur on the grid. Direction
012 costs four extra sites and directions 112 and 121 cost one extra each.
These checks are external to Lean.

From this directory run

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```

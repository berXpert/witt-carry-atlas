# RR14 · Independent audit of the three allocations

Base `c4539d6c32496af15fc23b728f7596782e4f4574` and
[forecast](../forecast.md) `e18f4ab`. The [checker](check.py) reads
the [witnesses](../rows.txt) in consecutive triples ordered 100,
010, 001. It uses the [RR13 verifier](../../rr13/review/check.py)
to build all thirteen combinations per triple, certify their quotient
coordinates, and test all monomials through degree three on the
RR8 image. All **212,784** moment sums vanish.

## Recovering the columns

Normalize the three weights at each grid site by setting the first
nonzero entry to one. For each normalized column p, take the four
directions d orthogonal to p. A site with that column contributes
zero to the sum of those four support sizes on the grid. Each other
grid site contributes three, since its kernel meets that line in
one projective point. The multiplicity of p is therefore
$$
m_p=14-\frac{1}{3}\sum_{d\perp p} |\operatorname{supp}_G(d)|.
$$

The audit distributes six excess incidences in all 18,564 ways over
the [RR13 minima](../../rr13/bounds/README.md). Exactly 31 give
nonnegative integer multiplicities. For every one, summing the
multiplicities of columns with nonzero pairing recovers each original
support size. The audit compares those multiplicities with the actual
columns on each 14-site grid support and rejects duplicate allocations.

| Witness triple | Four extra sites | One extra site each |
|---|---|---|
| 1 | 001 | 101, 102 |
| 2 | 011 | 111, 122 |
| 3 | 012 | 112, 121 |

These finite checks certify realization of three allocations.
Excluding the other candidates requires the separate grid argument.
From this directory replay the [output](expected.txt) with

```sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
```

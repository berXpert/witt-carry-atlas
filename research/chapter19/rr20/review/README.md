# RR20 · Independent incidence audit

Base `f8bfc1a581b2e909797c7835fd0973cfd2b60c07`, [forecast](../forecast.md)
`fe9ce21`. This [check](check.py) reconstructs the incidence of every
site without reading the main counting script or the RR18 key list.
It uses the [RR18 witness stream](../../rr18/construct.py) and the
[RR19 classification](../../rr19/README.md). It is external to Lean.

## Reconstructing the counts

For each of the 122,472 triples, recover the three residual triple
signs at the sites where the A weight is nonzero and u vanishes.
For sign sum S zero, include the second grid placement obtained by
negating the two grid A lines. This gives 153,090 placements in all.
Count their residual sites directly. Every placement has 13,122
transports, from two choices of j, three choices of s, six free
trits and one simultaneous shift trit. Each transport keeps the
residual sites.

Count the actual grid sites of each placement by $D=U_0-V_6$. One
such site goes to every target of the same D exactly once. Indeed
the target x determines j, the target q then determines s, the six
transverse coordinates determine the six trits, and target u determines
the final shift. This yields 1,071,630 occurrences at every grid site
by separate counts for each sign of D.

As an additional test, take the first witness for each of $S=0,1,2$
and apply the RR19 transport and placement functions directly. These
52,488 generated supports reproduce the expected counts on all 26,244
grid points for each representative. The check compares the resulting
full census with [every table row](../incidence.tsv), requiring the
correct depth, piece, incidence, and exact coverage. The [output](expected.txt)
includes the two incidence sums.

Run from the repository root after integration.

```sh
set -eo pipefail
r=research/chapter19/rr20/review
python3 -B "$r/check.py" | diff -u "$r/expected.txt" -
```

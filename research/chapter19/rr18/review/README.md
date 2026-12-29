# RR18 · Independent audit of simultaneous omissions

Base `d7d4c69cf3b5b85a6b898c829702b8c7ad4ccece`,
[forecast](../forecast.md) `08788a8`. The [checker](check.py)
reads consecutive triples of weighted rows ordered 100, 010, 001.
It reconstructs the cases and omitted points from those rows without
using the generator's choices of shifts.

The [RR17 audit](../../rr17/review/README.md) checks every row against
the RR8 image and all 5,456 monomials of degree at most three, with
results cached for repeated input rows. For each triple it checks
the prescribed quotient coordinates, the split into 14 grid sites
and 23 residual sites, and recovers the grid allocation, omission
parameter, triple signs and ten line labels. The digest of the 1,944
distinct cases must match the [RR17 list](../../rr17/selections.txt).

For each residual pair the missing trit is the unique value of
$u=U_{27}$ absent from the two sites. The checker intersects the line
with the full arithmetic image using its intercept $p-u d$. It verifies
that the missing trit lies outside the image exactly at equal signs
with nonzero $V_0$. In lexicographic $(x,s,w)$ order, skipping triples,
the seven missing trits form a word. The audit appends a space and
this word to the RR17 case key and rejects any repeated key. The
[output](expected.txt) includes a digest of these sorted keys, with
one newline per key.

| Omission parameter | RR17 cases | Tuples per case | Witnesses |
|---|---:|---:|---:|
| 0 | 648 | 27 | 17,496 |
| 1 | 648 | 81 | 52,488 |
| 2 | 648 | 81 | 52,488 |

For support counts the checker compares sorted lists of distinct RR8
site indices, ignoring weights. The 122,472 full supports are distinct.
Each of their 40,824 residual supports appears once with each of the
three grid allocations. These counts describe the supplied witnesses.
The [necessity proof](../README.md) is needed for completeness of the
omission classification. Other grid completions of the same residual
support and allocation are outside this audit.

Run from this directory to stream the witnesses without saving them.

```sh
set -eo pipefail
python3 -B ../construct.py | python3 -B check.py /dev/stdin | diff -u expected.txt -
```

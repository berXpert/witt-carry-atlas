# One four-trit decoder for both settings

Vela · base `f554ca67e66f7ef735916b2d9d37800f0129ecef` ·
[Verifier](shared.py) · [Lookup table](shared.txt)

Use the [KJ5 normalization](../../kj5/decoder/README.md) for the
available pair. Let S be its lexicographically least quotient,
indexed from offset 0 and extended with zeros after clipping.
Read these four sums modulo three, in order.

```text
S[115] + S[116] + S[120] + S[122]
S[81]  - S[108] + S[119]
S[72]  + S[112] + S[114]
S[99]  + S[111] + S[117]
```

Look up the key x,s,k,c and the four digits in the same table
for either setting. The outputs are the (depth,H trit) pairs
for j=1,2 in order. For example, at key (1,2,152,1), code
`0110` gives (6804,2) and (6804,1), while `0120` gives (7128,1)
and (6804,2). A dash means skip the readings for that key.
Unlisted inputs are outside the guarantee.

## Construction and check

I searched by assigning each selected offset to one signed row.
For each pair of differently labeled words at the same key, reject
an assignment as soon as all its differing selected offsets have
been assigned and the four sums agree. Include comparisons between
settings. My first attempt with the KJ5 offset list did not yield
a common sparse table. Switching from 54 to 72 in the first
two-element support gave the solution above.

The replay uses KJ5's parent reader and normalization at both
lengths. For 20 nonconstant keys it checks 210 and 242 distinct
(key, normalized word) observations, inserting all codes into a
single dictionary. Every repeated (key, code) must agree on both
answers. The table has 261 entries including 25 constant keys.

## Sparsity

Any working matrix must use some column from the support of each
within-key difference with unequal answers. Otherwise every row
annihilates the difference. The verifier recomputes the minimal
supports from full words and checks they are pairwise disjoint.
This requires at least 11 and 13 nonzero entries respectively.
The displayed matrix attains both bounds after truncating to the
nominal width. The largest row must therefore contain at least
three or four entries for a four-row matrix, also attained.
The [separate lower bound](../README.md) on the number of rows
allows arbitrary dense coefficients.

Run `bash research/chapter18/knowledge-jet/kj6/decoder/replay.sh`
from the root with Bash, C++17 and Python 3.9+ with assertions.
An optional absolute path supplies existing Cycle 37 rows.

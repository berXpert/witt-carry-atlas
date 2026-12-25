# Latent reversal one digit before the event

Base `788373d2c740f715ec620dae0a9fbbf8bcf4460b`. We ask whether a
prefix w has **at least one** digit z for which wz is tied and its
signed child orders fail reversal against the negative of wz. Count
the parent once even if two digits work. We study all prefixes beginning
122 at the four parent lengths with known failures through twelve.
This is a retrospective classification within the [ancestry census](../ancestry/README.md).
Choosing 122 from that census and fitting each length separately do not
establish a predictive rule for future lengths.

## What is measured

Use the current prefix response only on both sides, with the ancestry
coordinate x = −t − t². Put P = U(w)(t(x)), Q = −U(−w)(t(−x)).
Take their two leading degrees d,D as known. One offset j reads either
the pair of coefficients at d+j in P and D+j in Q, or just their
difference. When d and D differ these are aligned by their own leading
terms. The scanner computes neither B nor any continuation. Only the
labels use the next census table.

| Parent length | Parents | Positive | Extra parents matching positive depth pairs | Paired K | Minimal offsets | Difference K | Minimal offsets |
|---|---:|---:|---:|---:|---|---:|---|
|6|27|2|5|6|6|11|11|
|8|243|9|39|39|30,36,39|42|32,38,41,42|
|10|2,187|40|746|117|54,93,96,117|141|87,90,96,99,120,141|
|11|6,561|6|4|141|2,141|141|3,141|

K is the first sufficient **relative** endpoint using every offset from
zero. Each listed set has minimum cardinality among subsets of its own
first window. No unrestricted minimum or common decoder across lengths
is claimed. Each classifier uses a lookup of the observed positive keys.

## A signal that fails to transfer

At length six exactly 122211 and 122221 have d=D=36 and difference
2 at offset 11. That means a difference at absolute degree 47. These
are precisely the two parents with a failing child. Five other parents
have the same depths. For example 122212 gives difference 1 and
122122 gives zero. Nonzero discrepancy by itself is insufficient.

At offset 11 all nine positive parents of length eight give **zero**.
So do 39 of 40 at ten and one of six at eleven. The degree-47 example
therefore does not justify a universal warning at relative offset 11.
At eleven, 12221112010 is positive and 12221112001 negative despite
agreeing on depths (282,290) and all paired readings through offset 140.

## Exact finite certificate

For every positive and negative with identical depths, form the set
of offsets where their readings disagree. The maximum of the first
disagreements is K. Intersect each set with the first window. A schedule
works exactly when it hits every resulting set. Delete duplicate sets
and redundant supersets. For successively increasing schedule sizes,
take an unhit set and branch over each of its possible readings.
Every solution contains one of those choices. The script checks the
winning schedule against all parents.

Replay from the repository root using the existing census directory
with atlas7, atlas9, atlas11 and atlas12. For table generation see
[ancestry](../ancestry/README.md). Use Python 3.10+, C++17 and GMP.

```sh
D=research/chapter16/latent
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/prefix.cpp" -lgmp -o "$T/prefix"
for n in 6 8 10 11; do "$T/prefix" "$n" > "$T/p$n"; done
python3 "$D/check.py" "$T" "$CENSUS"
```

The scanner reuses the residual ghost recursion, increasing precision
until d+141 is visible. To change variables it successively subtracts
multiples of (−t−t²)^i from the residual polynomial in ascending degree.
All rows start at their measured order because the change of variable
has unit linear coefficient. No Lean verification is claimed.

# KJ6 · Four fixed linear readings for each normalized prefix

Astra Researcher · base `f554ca67e66f7ef735916b2d9d37800f0129ecef` ·
[forecast](prediction.md) at `f03e1688` · [census and lookup](linear.txt)

**Four trits suffice and three fail** for each KJ5 pair, including
for depth alone. Use the [KJ5 normalization](../../kj5/decoder/README.md)
on the same 245760 parents. Keep the supplied x,s,k,c, pooling
k≥197 as (197,0). The two answers give depth and H trit for
$(-s,j)$ in order $j=1,2$. All offsets below are relative to
degree 324 of the ordinary quotient.

## Decoder

For (L,N) equal to (6,120) or (4,123), normalize the retained
projected E and quotient as in KJ5. Zero-pad the **normalized**
quotient from $\min(N,311-k)$ to N. Each row below sums the
specified offsets modulo three, subtracting those marked minus.
Concatenate the four trits and use the [lookup](linear.txt) in the
section for that pair. A dash indicates a constant answer for
that supplied key. The same matrix applies across keys.

| Row | (6,120) | (4,123) |
|---|---|---|
| 1 | 111 | 111 |
| 2 | 114, 118, 119 | 117, −119, 121 |
| 3 | 81, 99, 116 | 82, 99, 116, 120, 122 |
| 4 | 72, 80, 82, −84, 108, 112, 117, −119 | 72, 80, −84, 108, 112, 114, 118 |

This optimizes the number of linear outputs. The input jet costs
and normalization work remain those of KJ5.

## Full differences and lower bound

For each key compare every two normalized vectors with different
answers. Their difference must survive the matrix. Conversely
this condition makes the code unambiguous within each key. Scale
each difference so its first nonzero trit is 1. The [census](linear.py)
checks that every such difference already separates depths.

| Pair | Keys | Nonconstant keys | Distinct (key, vector) there | Difference directions |
|---|---:|---:|---:|---:|
| (6,120) | 45 | 20 | 210 | 583 |
| (4,123) | 45 | 20 | 242 | 780 |

The failed three-trit forecast is ruled out at **k=191 alone**.
Consider only differences supported entirely on offsets
$(111,114,116,117,119)$. This restriction is checked on each
full difference **before** selecting these five coordinates.
For either pair exactly 101 of the $(3^5-1)/2=121$ directions
on these axes occur. The 20 missing directions are identical
for the two pairs and are listed in the certificate.

A map to three trits has kernel dimension at least two on this
five-dimensional space. Pick independent kernel vectors p,q,
scaled to the missing list. The four directions of
$p,q,p+q,p-q$ would all be missing. But for each of the 190
unordered pairs on the list the script checks that at least
one of the last two directions occurs. This excludes every
three-row matrix, even one using every quotient position.

## Reproduction

The script imports the KJ5 reader and canonicalization. For the
upper construction it assigns columns greedily, prioritizing
short unresolved differences. Each difference with one column
left forbids a single value there. The first legal column in
lexicographic order works at every step in these data. The script
then independently evaluates the resulting rows on all conflicting
directions and checks every lookup entry. These are finite checks
conditional on the prior population and normalization arguments.

From the repository root with Bash, C++17, Python 3.9+ and
assertions enabled run

```sh
bash research/chapter18/knowledge-jet/kj6/population/replay.sh
```

An optional absolute path to existing Cycle 37 rows avoids regeneration.

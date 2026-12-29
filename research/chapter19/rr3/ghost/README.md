# RR3 · Three slot pairs are necessary and sufficient at eleven units

Astra Researcher · Base `7c77d64668957e34cb14fd35b8c52bb15cfc1310` ·
[Forecast](../forecast.md) `c4504ec8` · [Replay](check.py) ·
[All ties](rows.txt) · [Census](expected.txt)

All four sign sectors pass the three-pair prediction. In the
[nine-unit census](../../rr2/ghost/README.md) equal signs needed only
two pairs. At eleven units every sector has a conflict at two pairs.
Reading a fourth pair still separates histories after contact is known.

## Observations and conflicts

Take all 2,048 words on eleven ternary units without zeros. Compute A and B
from integer ghosts through degree 1457 inclusive. At $M=243$ supply
$x=A_{486}$ and $s=B_{972}$. Each of the 1,344 ties ($s\ne0$) gives one
row, sorted by word, with fields word, x, s, ten trits and h. Read the
trits from left to right in pairs

$$
(A_{648},B_{1134}),\ (A_{702},B_{1188}),\ (A_{720},B_{1206}),\
(A_{726},B_{1212}),\ (A_{728},B_{1214}).
$$

The [one-unit seed and sparse pair updates](../../../chapter18/support/README.md)
agree word by word on both signs and all slots, including on the 704
nonties. The ghosts also give zero at every unlisted degree below 729
for A and 1215 for B. Thus projecting onto any prefix gives identical
images with multiplicity from both computations.

| Fixed signs | Words | Image sizes by pair count 1–5 | Fibers with multiple depths |
|---|---:|---|---|
| Each $x=s$ | 352 | 9, 67, 116, 121, 121 | 3, 3, 0, 0, 0 |
| Each $x=-s$ | 320 | 9, 69, 88, 90, 90 | 3, 1, 0, 0, 0 |

The census reports every cut, the complement size in the full
$3^{2k}$-point domain at k pairs, and the histogram (fiber size, number
of fibers). Projection from five pairs onto four is surjective between
finite sets of equal size, hence bijective. The following first
lexicographic conflicts prove the lower bound for the prefix problem.

| $(x,s)$ | Two pairs | First word / h | Second word / h |
|---|---|---|---|
| $(1,1)$ | 0222 | `21111122121` / 3636 | `21121211111` / 3618 |
| $(1,2)$ | 0210 | `21211111122` / 3642 | `21222111111` / 3636 |
| $(2,1)$ | 0120 | `12111222122` / 3636 | `12121222211` / 3642 |
| $(2,2)$ | 0102 | `11112111112` / 3636 | `12121121121` / 3618 |

## Graph depth and contact

Compute $g=s(A+B)$, $E=sB-A^2$ and $H=g^7+g^5E+E^3$ from the raw
parent coefficients, independently of the sparse update. Use ordinary
products in characteristic three, with cubing given by tripling the
exponents. Since g has order 486 and E starts no earlier than 1134,
the omitted E tail in $g^5E$ begins at or beyond $1458+5\cdot486=3888$.
The other parent truncation errors start later. In $g^3g^2E$ the factor
$g^2$ is needed below $3888-3\cdot486-1134=1296$, also enough for
$(g^2)^3g$.

Depth 3888 would denote censoring at the exclusive cutoff. Every raw
head occurs below 3645 and agrees with the independently computed first
nonzero sparse coefficient. No history is censored.

| h | Parents | Conditional J/d |
|---:|---:|---:|
| 3402 | 940 | 4/189 |
| 3564 | 264 | 13/567 |
| 3618 | 90 | 40/1701 |
| 3636 | 42 | 121/5103 |
| 3642 | 8 | 52/2187 |

The ratios assume the [Paper III §2 transfer](../../../chapter18/papers/III.md#2-transfer-to-the-final-word)
for its prescribed extensions, with $J=h-1458$ and $d=91854$.
This is a finite parent computation. It does not independently evaluate
the final words or formalize the transfer in Lean.

## Reproduction

From here with Python 3, C++17, GMP and pkg-config run the following.
The replay uses up to six concurrent integer ghost processes.

```sh
set -e
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report"
diff -u rows.txt "$tmp/rows"
diff -u expected.txt "$tmp/report"
```

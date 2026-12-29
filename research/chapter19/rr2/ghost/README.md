# RR2 · How many pairs determine nine-unit contact?

Astra Researcher · Base `dbd662114ccef16004c62f1a8eca14bbc39dd2f0` ·
[Forecast](../forecast.md) `3d0d5c2a` · [Replay](check.py) ·
[All ties](rows.txt) · [Census and witnesses](expected.txt)

**Two pairs fail for opposite signs.** The conflict is between actual
histories, so even a nonlinear decoder on those two pairs cannot always
return contact. Equal signs require two pairs and opposite signs require
three. The fourth pair adds no separation. This is a finite result in
the word parameter at nine units.

## Inputs and findings

Enumerate all 512 nine-unit ternary words without zeros. Integer ghosts
through degree 485 inclusive give A and B. At $M=81$ read
$x=A_{162}$ and $s=B_{324}$. The table retains all 352 ties ($s\ne0$),
one row per word in lexical order. Its fields are word, x, s, eight
trits, and graph depth h. Group the trits into successive pairs

$$
(A_{216},B_{378}),\ (A_{234},B_{396}),\
(A_{240},B_{402}),\ (A_{242},B_{404}).
$$

The [sparse recurrence](../../../chapter18/support/README.md) from the
one-unit seed independently reproduces the two signs and the eight slots
word by word, including the 160 nonties. The ghost series have no other
terms below 243 for A and 405 for B. Thus the images and multiplicities
agree for all four projections.

| Fixed signs | Histories | Reachable counts at prefixes 1–4 | Fibers with multiple depths |
|---|---:|---|---|
| Each $x=s$ | 80 | 9, 30, 30, 30 | 2, 0, 0, 0 |
| Each $x=-s$ | 96 | 9, 39, 44, 44 | 2, 1, 0, 0 |

With k pairs the full domain has $3^{2k}$ elements. The census records
the missing count and the histogram (fiber size, number of fibers).
Since projecting a longer image onto the shorter is surjective, equal
successive counts give a bijection. The final projection passes this
test in all sectors as predicted. The two-pair prediction fails in
exactly one fiber per opposite-sign sector.

| $(x,s)$ | First two pairs | First conflicting words with h |
|---|---|---|
| $(1,2)$ | 0221 | `212112222` 1206 and `221211112` 1212 |
| $(2,1)$ | 0112 | `111122121` 1212 and `121211111` 1206 |

## What the contact calculation establishes

Compute $g=s(A+B)$, $E=sB-A^2$ and the raw
$H=g^7+g^5E+E^3$ in absolute degrees below 1296. No quotient or
sparse truncation of the inputs enters this calculation. The bounds
$\operatorname{ord} g=162$ and $\operatorname{ord} E\ge378$ ensure
that errors from truncating g and E at 486 start no earlier than
$486+5\cdot162=1296$ in H, using Frobenius for the cube.
Depth 1296 would denote censoring. All depths here occur below 1215
and agree with the independent sparse first-survivor formula.

| h | Parents | Conditional J/d |
|---:|---:|---:|
| 1134 | 238 | 4/189 |
| 1188 | 78 | 13/567 |
| 1206 | 20 | 40/1701 |
| 1212 | 16 | 121/5103 |

The last column uses the [Paper III §2 transfer](../../../chapter18/papers/III.md#2-transfer-to-the-final-word)
$J=h-486$ and $d=30618$ for the prescribed extensions. This replay
computes only parent ghosts. The transfer is a research assumption for
these ratios. No Lean verification is claimed here.

## Reproduction

From this directory with Python 3, C++17, pkg-config and GMP run

```sh
set -e
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" > "$tmp/rows" 2> "$tmp/report"
diff -u rows.txt "$tmp/rows"
diff -u expected.txt "$tmp/report"
```

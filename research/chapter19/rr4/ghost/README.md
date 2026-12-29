# RR4 · Thirteen-unit contact through a silent comparison

Astra Researcher · Base `755a76d017f48bfde232b25d9d819ccfca2651fb` ·
[Forecast](../forecast.md) `09fb35d` · [Replay](check.py) ·
[Tie rows](rows.txt) · [Census and leading trits](expected.txt)

**Four slot pairs determine depth at equal signs and three suffice at
opposite signs. Both thresholds are sharp. Even all six pairs lose
the leading trit on the two silent fibers.** The distinction appears
in word coordinates, before allowing a change of parameter.

## What the sparse comparison misses

Use all 8,192 words on thirteen ternary units without any zeros. Compute
the raw parents A and B by integer ghosts through degree 4373 inclusive.
At $M=729$ supply $x=A_{1458}$ and $s=B_{2916}$. Each of 5,504 ties
($s\ne0$) contributes a line in lexical order. Fields are word, x, s,
twelve trits and depth h. Read the trits in successive pairs

$$
(A_{1944},B_{3402}),\ (A_{2106},B_{3564}),\ (A_{2160},B_{3618}),\
(A_{2178},B_{3636}),\ (A_{2184},B_{3642}),\ (A_{2186},B_{3644}).
$$

The [one-unit seed and sparse update](../../../chapter18/support/README.md)
agree on the two signs and twelve slots word by word, including all
2,688 nonties. The ghosts also confirm that no other terms occur below
2187 for A or 3645 for B. Form $g=s(A+B)$, $E=sB-A^2$ and
$H=g^7+g^5E+E^3$. At 5,500 ties the sparse comparison gives a nonzero
coefficient below 10935. Its first surviving exponent and coefficient
agree with the raw head in every case.

The four remaining ties are silent below 10935. Their first raw term
appears 27 degrees later, within the larger graph window.

| $(x,s)$ | Six pairs | Word | h | $[t^h]H$ |
|---|---|---|---:|---:|
| $(1,1)$ | 021001110000 | `2122221212111` | 10962 | 1 |
| $(1,1)$ | 021001110000 | `2122222212111` | 10962 | 2 |
| $(2,2)$ | 012002220000 | `1211111121222` | 10962 | 2 |
| $(2,2)$ | 012002220000 | `1211112121222` | 10962 | 1 |

Thus each silent fiber has a unique depth and both possible nonzero
leading trits. On all nonsilent fibers the full slots determine the
trit by the sparse formula. The failure for silent histories persists
even with the signs supplied.

## Prefix tests

| Fixed signs | Histories | Image sizes for k = 1 through 6 | Fibers with multiple depths |
|---|---:|---|---|
| Each $x=s$ | 1,344 | 9, 80, 240, 274, 275, 275 | 3, 5, 2, 0, 0, 0 |
| Each $x=-s$ | 1,408 | 9, 81, 299, 350, 352, 352 | 3, 7, 0, 0, 0, 0 |

The census records the complement size in the full $3^{2k}$-point space,
the histogram (fiber size, number of fibers) and the first conflict
at each cut. Equal image sizes at the last two cuts make the projection
bijective. Here are sharp witnesses that already differ at nonsilent
depths, independent of how silence is resolved.

| $(x,s)$ | Common prefix | First word / h | Second word / h |
|---|---|---|---|
| $(1,1)$ | 110000 | `2121121111112` / 10926 | `2211211222121` / 10908 |
| $(2,2)$ | 220000 | `1112122111112` / 10908 | `1211121212122` / 10926 |
| $(1,2)$ | 1001 | `2111111121111` / 10854 | `2122121121122` / 10908 |
| $(2,1)$ | 1200 | `1111111212122` / 10854 | `1212121111112` / 10926 |

## Cutoffs and normalized contact

The raw graph uses absolute degrees below 11664. Since A and g have
order 1458, B has order 2916 and E starts at or above 3402, it is enough
to retain A below 2916 and B below 4374. An omitted A term affects
$A^2$ only from 4374 onward. In $g^7$ its first possible effect is at
$2916+6\cdot1458=11664$. The $g^5E$ error from E is at or above
$5\cdot1458+4374=11664$, and that from g begins still later. The cube
term triples orders. In the replay $g^2$ below 3888 suffices for both
$(g^2)^3g$ and $g^3g^2E$.

Depth 11664 denotes censoring. No ties are censored. Under the
[Paper III §2 transfer](../../../chapter18/papers/III.md#2-transfer-to-the-final-word)
for its prescribed extensions, $J=h-4374$ and $d=275562$.

| h | Ties | Conditional J/d |
|---:|---:|---:|
| 10206 | 3678 | 4/189 |
| 10692 | 1290 | 13/567 |
| 10854 | 350 | 40/1701 |
| 10908 | 150 | 121/5103 |
| 10926 | 28 | 52/2187 |
| 10932 | 4 | 1093/45927 |
| 10962 | 4 | 122/5103 |

This finite parent check assumes the transfer for the last column.
It does not evaluate the final words or prove the transfer in Lean.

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

The default runs eight ghost processes in batches of sixteen. Use
`--jobs 2` for lower concurrency. To verify the saved tables quickly
add `--quick` to the Python command. This uses the sparse recurrence for
every word and recomputes ghosts only for the four silent histories.
It omits the independent ghost check on the other 8,188 parents.

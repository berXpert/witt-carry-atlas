# Cycle 5 · Unknown width through level eleven

Vela · `codex/vela-15-scan5` · fetched base
`9c1c58f8406e6cbf00008b0c7879154bb6352c1d`.

[Checker](check.py) · [All 660 width comparisons and cutoffs](results.txt) ·
[Cycle 4 triple variables](../terminal4/tail.md#triple-rule)

**Finite result.** Let the unknown level $k=h+v$ range from two
through $K$. At every tested bound $2\le K\le11$ the two words
agreeing longest differ only in the terminal digit at $h=K-1,v=1$.
The sharp depth for complete recovery is thus unchanged from knowing
$k=K$. Among pairs of unequal widths at the same placement, the
unique deepest pair for $K\ge3$ has $h=K-2$ and compares $(v,b)=(1,1)$
with $(2,2)$. All 5,995 pairs at $K=11$ separate.

## Cutoffs

For $1^{2h}2\,1^{2v}b$ with $h,v\ge1$, let $+$ mean $b=1$ and
$-$ mean $b=2$. For each word take **both** labeled readings in the
[same parameter](../projective3/README.md#observation-model) $s=x-1$.
Form $H=L/R$ and use $z=s^2$. A depth $n$ includes degree $n$ in
$H$. For unequal widths $v<w$, each entry $(n,t)$ in the results
means
$$
 H_{h,v,b}-H_{h,w,c}=t z^n+O(z^{n+1}),\qquad t\in\{1,2\}.
$$
The shorter word comes first. Columns are ordered $++,+-,-+,--$.

| $K$ | Placements alone | Unequal widths at fixed $h$ | All $(h,v,b)$ | Aligned trits per reading for all |
|---:|---:|---:|---:|---:|
| 2 | 0 | — | 6 | 13 |
| 3 | 1 | 9 | 17 | 35 |
| 4 | 2 | 26 | 36 | 73 |
| 5 | 3 | 90 | 125 | 251 |
| 6 | 29 | 233 | 407 | 815 |
| 7 | 38 | 692 | 1046 | 2093 |
| 8 | 74 | 2492 | 3329 | 6659 |
| 9 | 656 | 6245 | 10901 | 21803 |
| 10 | 1046 | 18638 | 28370 | 56741 |
| 11 | 2126 | 66806 | 89729 | 179459 |

The table takes maxima over actual pairs in each candidate set.
The first column of depths compares different $h$ with all other
parameters free. At two there is just one placement. For a pair
with first difference at $n$, a shorter common prefix cannot separate
it under arbitrary common units. Dividing each aligned pair by its
own right section leaves $(H-1,H+1)$. Conversely through $s^{2n}$
one can divide the two recovered sections to read $[z^n]H$.
This gives [length $2n+1$](../unitslean/README.md) for each reading.

## Repeated sign differences

For widths five and six, the [sign law](../terminal4/README.md)
gives the same leading difference $H_+-H_-$ at each width. For
example at $h=1$ both start with $2z^{69}$. Comparing across
widths instead gives four different leading terms.

| $h$ | $++$ | $+-$ | $-+$ | $--$ |
|---:|---:|---:|---:|---:|
| 1 | 129, 1 | 69, 2 | 69, 1 | 91, 2 |
| 2 | 449, 2 | 233, 2 | 233, 1 | 260, 1 |
| 3 | 1332, 2 | 684, 1 | 684, 2 | 783, 2 |
| 4 | 3782, 1 | 1973, 1 | 1973, 2 | 2384, 2 |
| 5 | 12071, 1 | 6239, 1 | 6239, 2 | 7010, 2 |

**Retrospective fit.** Use the triple-start variables
$r,p,\delta,t,\sigma,\rho,u$ of [Cycle 4](../terminal4/tail.md#triple-rule)
at $j=3,6$. In this display $t$ is the exponent in that recurrence.
Measure the offset $m=6n-2$. All seven available comparisons
$j+2\to j+3$ (including widths eight and nine) match the following
pairs of offset and signed coefficient.

| $++$ | $+-$ | $-+$ | $--$ |
|---|---|---|---|
| $(5r-3\delta+t,\sigma\rho)$ | $(2r+t,-\rho)$ | $(2r+t,\rho)$ | $(p,u)$ |

For $j+1\to j+2$ with digits $+-$, all nine available rows give
$(5r+3\delta+t,\sigma\rho)$. These are exactly the nine cases
at widths four or seven that required a longer first window.
The checker tests these fits after measuring the contacts. The
finite scan alone does not establish them at arbitrary widths.

## Which ties were resolved

For raw coefficients $a_i$ let $p$ be the first occupied non-cube
index. A cap $C$ through degree $C$ in $s$ gives $H$ through
$\lfloor(C-p+2)/6\rfloor$ since the last numerator at degree $n$
uses $a_{p+6n-2}$ and the denominator need only reach $a_{p+6n-6}$.
The smaller available depth controls each comparison.

The [earlier windows through nine](../ratio3/full.txt) and
[ten and eleven](../joint4/full.txt) left **12 lower bounds** among
the 660 width comparisons. All were $+-$ at adjacent widths. The
remaining three in addition to the nine above had $v=1$ and
$h=3,6,9$. At $h=9$ the old prefixes reached $z^{51333}$ and
$z^{61174}$, both short of the first difference at $z^{66806}$.

The replay extends 13 rows using these inclusive caps. All other
rows retain their earlier caps. The first block of [results](results.txt)
lists the old and new caps, available degrees, first exponent and
SHA-256 of each extended row. Every one of the 110 original prefixes
must match its earlier digest, computed on ascending ASCII trits
excluding the newline.

| Rows | New cap in $s$ |
|---|---:|
| $v=4,7$, digit 1, $h+v\le10$ | $12\cdot3^{h+v}$ |
| $v=2$, digit 2, $h=3,6,9$ | $9\cdot3^{h+v}$ |
| $v=1$, digit 1, $h=9$ | $15\cdot3^{10}$ |

All 660 unequal-width comparisons use both [packed cross products](../joint4/check.py)
and [long division over trit masks](../ratio3/check.py). These
methods share raw ghost data. The first method bounds every
convolution slot below $2^{24}$. For each word the second divides
through the largest observed width contact, its predicted sign depth
and at least degree three. All 5,995 pairs then use actual divided
trits. A missing difference fails the check. Of these pairs 55
change only the terminal digit and are checked against the
[sign recurrence](../terminal4/law.py). The remaining 5,280 compare
different placements. No unresolved pair remains in these windows.

## Replay

Use Python 3 with assertions enabled. From the worktree root,
regenerate the 110 files with the unmodified C++17 driver, GMP and
pkg-config. Saved rows occupy 47,388,271 bytes with newlines.

```sh
set -eu
d=research/chapter15/scan5
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" --save "$out/raw" > "$out/scan.txt"
diff -u "$d/results.txt" "$out/scan.txt"
```

To reuse those windows, set `raw` to the directory of files named
`k{k}h{h}b{b}` and run

```sh
d=research/chapter15/scan5
out=$(mktemp -d)
python3 -B "$d/check.py" --raw "$raw" > "$out/scan.txt"
diff -u "$d/results.txt" "$out/scan.txt"
```

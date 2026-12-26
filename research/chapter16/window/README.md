# Where can a shortest window begin?

Base `50a886d884361ef3f7a5b01b894d930fa70d2cd4`.
Use the [ordinary interval model](../matched/README.md) without a
constant output. At prime p with n digits there are $N=p^n$ word rows.
An interval must keep their full linear rank over the prime field.

**The latest feasible start is always $p-1$. It need not minimize
width.** At $p=5$ with four digits the unique shortest interval is
$[1,625]$. Starting at four needs 627 columns instead. Even where
the latest start is optimal, uniqueness can fail.

## Why at most p−1 starts matter

Let $F_{n+1}(w)$ be the response. In its [integral ghost identity](../independence/README.md),
the final digit x occurs only through
$$
-\sum_{b=1}^{p-1}\frac{\binom pb}{p} F_n^{p-b}x^b.
$$
These multipliers are integral before reduction. Summing over x in
the field annihilates the constant and all powers through $p-2$.
The sum at $p-1$ is $-1$, so the sum of the p siblings is exactly
$F_n$. Repeating gives
$$
\sum_{w\in\mathbb F_p^n} F_{n+1}(w)
=F_1=\frac{1+t^p-(1+t)^p}{p}.
$$
This nonzero combination has degree $p-1$. Any interval starting
later misses it entirely. Conversely the [high-degree basis](../independence14/README.md)
has smallest scheduled degree $p-1$, so the full tail from there
suffices. Degree zero vanishes on every response. It cannot help a
shortest interval. Thus scanning only starts 1 through $p-1$ is exact.

More generally the span of the responses at each shorter length
embeds in the longer span via these sibling sums. Every interval
injective at a longer length must remain injective at all shorter
lengths, allowing zero padding. In binary there is only one possible
start, proving uniqueness for all lengths.

## The base-five counterexample

At four digits, row order is lexicographic and column order increasing.

| Start | Rank in 625 columns | Determinant mod 5 | First full width | Last degree needed |
|---:|---:|---:|---:|---:|
| 1 | 625 | 1 | 625 | 625 |
| 2 | 624 | 0 | 627 | 628 |
| 3 | 624 | 0 | 626 | 628 |
| 4 | 624 | 0 | 627 | 630 |

The first row attains the dimension bound, and the other three
exclude all competing intervals of the same width. At lengths
one, two and three the sets of minimizing starts in base five are
respectively $\{3,4\}$, $\{1,2,3,4\}$ and $\{2,3,4\}$.
In base three at six digits the unique minimum is $[2,730]$ of
width 729. In binary at eight digits it is $[1,258]$ of width 258.

## Verification

Run `python3 check.py | diff -u results.txt -` from this directory
with NumPy and assertions enabled. The [replay](check.py) computes
the low degrees by integer ghosts. At coordinate j the ith earlier
term has been powered $j-i$ times and is kept modulo $p^{j-i+1}$
before multiplication by $p^i$. Each pth power gains a digit
of congruence precision. The packed slots exceed the convolution
bound $L^{p-1}M^p$ for length L and largest entry M. Truncation
in degree commutes with multiplication, and the script checks every
ghost division and the sum identity.

For each permitted start, elimination processes the columns in order
using field inverses, checks the first N columns, and stops at the
first full span. The [output](results.txt) lists p, n, N and a triple
for each ascending start. Each triple gives rank and determinant in
the N-column square, followed by first full width.

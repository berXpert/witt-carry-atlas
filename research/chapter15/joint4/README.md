# Cycle 4 · Joint placement and terminal digit at ten and eleven

Vela · `codex/vela-15-joint` · fetched base
`dddff140bba64685f691a06e3f4489a0c937a0a3`.

[Checker](check.py) · [Orders, depths and digests](full.txt) ·
[Earlier levels](../ratio3/README.md#sharp-finite-depths-at-fixed-level)

**Finite result.** At each fixed level $k=10,11$, the last placement
$h=k-1$ gives the unique pair that agrees longest. It differs only
in the terminal digit. Both levels confirm the proposed maximizer
from levels two through nine.

| $k$ | Candidates | Pairs | Depth for $h$ | Depth for $(h,b)$ | Relative degree in both readings |
|---:|---:|---:|---:|---:|---:|
| 10 | 18 | 153 | 1046 | 28370 | 56740 |
| 11 | 20 | 190 | 2126 | 89729 | 179458 |

Take $w=1^{2h}2\,1^{2v}b$ with $v=k-h\ge1$, $h\ge1$. As in the
[placement theorem](../projective3/README.md#observation-model),
use both labeled supersingular models at one in the same $s=x-1$.
The ratio $H=L/R$ lies in $\mathbf F_3[[z]]$ for $z=s^2$. Here
$H_+$ uses digit $b=1$ and $H_-$ uses $b=2$. These subscripts
refer to the word, independent of the two model labels.

Depth means **last included degree in $z$**. Every pair with
different placements separates at the smaller depth in the table or
earlier. The placement maximum is attained at $k-2,k-1$ for all
choices of digits. The joint depth is necessary since the two
maximizers agree through one degree less. Indeed one can normalize
both aligned readings by their common right section to obtain
$(H-1,H+1)$. A tie in $H$ therefore persists under the allowed
[common shift and unit](../ratio3/README.md#from-readings-to-a-minimum-prefix).

## Terminal changes

Entries are $(n,t)$ for $H_+-H_-=t z^n+O(z^{n+1})$ at the same
placement. The trit 2 denotes $-1$.

| $h$ | $k=10$ | $k=11$ |
|---:|---:|---:|
| 1 | 2073, 2 | 22045, 1 |
| 2 | 6281, 1 | 6281, 1 |
| 3 | 7425, 1 | 18828, 1 |
| 4 | 1973, 1 | 22445, 2 |
| 5 | 6239, 1 | 6239, 1 |
| 6 | 7946, 2 | 18542, 2 |
| 7 | 2126, 1 | 24848, 2 |
| 8 | 5516, 1 | 10901, 1 |
| 9 | 28370, 1 | 17558, 1 |
| 10 | — | 89729, 2 |

The second largest change is at $v=4$ both times. Testing $v=2$
alone as the closest competitor would underestimate that depth.

## A check from the shorter word

Write $A_+,A_-$ for the centered outputs. The word with its final
digit removed gives the shared variation $Y$ in coordinate $2k+2$.
Indeed the input at that coordinate changes only its constant.
In the [centered ghost relation](../../frobenius/two-rates.md#the-two-update-windows)
the two choices have constants $1,-1$. All previous rows cancel in
the difference. With the same integral lift of $Y$ on each side,
$$
 \Delta=A_+-A_-=D_0(-1,Y)-D_0(1,Y)=-2Y^2=Y^2
 \quad\text{in }\mathbf F_3[[s]].
$$
The divided cubes cancel before reduction. Equivalently the integral
numerator of the difference is
$2-((1+Y)^3-(-1+Y)^3)=-6Y^2$, to be divided by three.

For $v=1$ we recompute the shorter word separately and square its
variation. Both signs have the same first non-cube exponent $p$.
In these two cases the corresponding exponent $d$ of $\Delta$ is
greater than $p$ and also congruent to 4 modulo six. Thus
$$
 H_+-H_-=(R_\Delta/R_+)(H_\Delta-H_-),\qquad
 o_z(R_\Delta/R_+)=(d-p)/6.
$$
This is exact by linearity of the sections. The checker verifies the
whole square identity through $p+6n-2$ and computes both factors.

| $k$ | $p$ | Raw cap | $o_s(Y)$ | $d$ | Shift $(d-p)/6$ | Head of $H_\Delta-H_-$ |
|---:|---:|---:|---:|---:|---:|---|
| 10 | 341542 | 511760 | 236196 | 499006 | 26244 | $z^{2126}$ |
| 11 | 1010764 | 1549136 | 767718 | 1542286 | 88587 | $-z^{1142}$ |

The first factor has leading trit one at both levels. The residual
orders 2126 and 1142 account for the extra agreement beyond the shift.

## Windows and verification

The [direct driver](../../geometry/astra/two-run-excess/replay.md)
uses only the word, center one and the following inclusive cap.

| Input | $k=10$ | $k=11$ |
|---|---:|---:|
| $v=1$, either digit, $11\cdot3^k$ | 649539 | 1948617 |
| $v>1$, digit 1, $10\cdot3^k$ | 590490 | 1771470 |
| $v>1$, digit 2, $8\cdot3^k$ | 472392 | 1417176 |

The old cap $8\cdot3^k$ would reach only $z^{21808}$ and $z^{67735}$
respectively for $v=1$. These give lower bounds alone. For cap $C$
the available degree after alignment is $\lfloor(C-p+2)/6\rfloor$
since $H(0)=0$. The output column `available` takes the smaller of
the two values. Every measured discrepancy is within this range.
A missing discrepancy raises an error with the unresolved bound.

The original run reused the 17 negative windows with $v>1$ and
computed all remaining rows. All 19 negative prefixes match the
[historical digests](../gap/windows.txt). Digests are SHA-256 of the
ascending ASCII trits without the newline. The maximum coordinate is
25 and the maximum cap 1,948,617, within the unmodified driver limits.

Each of the 343 comparisons uses both exact cross multiplication
and [bit-mask long division](../ratio3/check.py). Each packed
convolution slot holds at most four times the number of terms, checked
below $2^{24}$. The second calculation divides each row through at
least degree 4096 and through its observed digit discrepancy. It
rechecks every first differing degree and trit. Both calculations
share the same ghost driver. The shorter-word test uses two further
calls to that driver. No independent ghost implementation or Lean
certificate is claimed.

## Replay

From the worktree root, with Python 3, C++17, GMP and pkg-config,
keep assertions enabled. Regenerating all 40 files takes 44,458,158
bytes including newlines.

```sh
set -eu
d=research/chapter15/joint4
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" --driver "$out/direct" --save "$out/raw" > "$out/full.txt"
diff -u "$d/full.txt" "$out/full.txt"
```

To reuse a saved directory instead, set `raw` to its path and run

```sh
d=research/chapter15/joint4
out=$(mktemp -d)
python3 -B "$d/check.py" --raw "$raw" > "$out/full.txt"
diff -u "$d/full.txt" "$out/full.txt"
```

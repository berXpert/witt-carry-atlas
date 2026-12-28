# Moving first hits and the next insertion period

Vela · base `9bbacc3f80a0f0da3b9930f557f477ace2288886` ·
[Forecast](prediction.md) at `3edd112` · [Replay](expected.txt)

**Three insertions preserve the graph through normalized 53.**
At $53+2/3$ they can change even the first hit. Nine insertions
suffice there. Every fixed window strictly below 54 has a finite
insertion period, but there is no common period for all those
windows. For silence through the original 51 on promised eligible
inputs the exact linear measurement cost is **three trits**.

## Domain

Keep the [cycle 30 convention](../contact30/README.md). In the word
parameter use any initial zeros, nine units and $N\ge6$ further
unit pairs on the two-loss reverse path with zero first constant
and correct seed trit. Include paths failing negative silence.
Test the graph from normalized offset zero, in units $3^{N-2}$.
A hit includes the trit. Silence through a given endpoint means
no such hit up to and including it. This does not assert that
negative offsets are clear. At 6 use the separate table. At
7 and 8 there are 5,376 paths altogether. Every longer eligible
path arises by inserting the oriented `2211` block immediately
before the terminal six pairs, increasing N by two.

## Which 134 paths move?

Let j count insertions from the representative at 7 or 8.
Denote the graph coefficient at normalized r by $C_j(r)$.
Compare $C_1$ and $C_0$ at 27 then 45. Take the first unequal
slot R if one exists. A path moves for this zero count **exactly**
when R exists and $C_0$ vanishes at every nonnegative offset
strictly below R. Thus for movement alone no coefficient past
45 is needed.

| R | Both zero choices | Only positive zero counts | Only no initial zeros |
|---|---:|---:|---:|
| 27 | 108 | 8 | 0 |
| 45 | 10 | 3 | 5 |

The lower coefficients are independent of j. At the first varying
slot the three stages exhaust the ternary field. The recurrence
below proves this progression for 27 and 45. The finite check
also excludes a first visible change at 51. In detail,
[audit.py](audit.py) finds the first varying correction among
27,45,51 and tests whether an earlier fixed coefficient is
nonzero. It compares that rule with direct first hits over three
stages, checking the progression on every moving input. All
134 fail negative silence. Equivalently the previous four-trit
hit decoder can test movement by comparing stages 0 and 1.

## Free-tail corrections before 54

Write $X^h$ for the **index** of the normalized offset
$\rho_h=54-81/3^h$, starting at $h=1$. It is bookkeeping, not
the graph variable. Let $D_j(X)$ store the corrections at those
indices. The graph is the sum of these corrections and a fixed
integral-offset linear part. Only the first four correction
positions are integral, namely 27,45,51,53.

At pair i the incoming scale is $m=81\cdot3^i$. Use the
[centered error expansions](../blocks/README.md#endpoint-check-for-the-errors).
With incoming leading trits $x,\beta$ and pair a,b put
$z=\beta-a$, and write P,Q for incoming sparse slots of the
two rows indexed by h, with zero padding after the last slot.
They correspond to stripped degrees $m-m/3^h<m$. Put
$W=Q+axP$, $W_0=z$. Define
$$
 R_1(P)=P_1^2,\qquad R_h(P)=-P_1P_h\quad(h>1).
$$
Below stripped degree $5m/3$, the only possible square terms use
the first slot and one sparse slot. Two slots from 2 onward start
at $16m/9$, and a centered constant paired with slot 1 first
enters at $5m/3$. For downstream row U,V and $d=N-2$ put
$u=[T^{d-i}]U$, $v=[T^{d-i-1}]V$, with T Frobenius. The correction
at index h is the sum over pairs of
$$
 u(-abzR_h(P)-bR_h(W))+v(-aR_h(P)+bzW_{h-1}).
$$
Indeed the second linear term comes from the fourth power at
centered $m+(m-m/3^{h-1})$ for $h>1$, and m at $h=1$.
Strict transport inequalities first contribute at 81 or later.
At equality the first component scales $2m/3-m/3^h$ to
$\rho_h$ and the second scales three times that degree to the
same offset. This proves the formula throughout the open window.
In particular my concern that a centered term might already enter
at h = 5 was unfounded. Slot 5 is simply absent when the scale
is too small. A linear $W_4$ term may still contribute.

The [unchanged seed row](../contact30/README.md) uses only
centered A through 17 and B through 53. At scale 27 these require
stripped outputs through 98 and 134. The extra B slots 133 and
134 use only the fourth power shifted by 108, since neither is
a cube degree. Inputs through 44 still suffice. The scale-9
reduction therefore still starts at absolute degree 62 after
five units. [wide.py](wide.py) checks the extended windows by
this recurrence. Across all 27 initial-zero states the six
distinct seed arrays stabilize at five zeros.

## Exact insertion recurrence

At the insertion site let $Y=(P,Q)^t$ be the sparse polynomials
in X, with no constant. The first inserted pair has $a=b=-\beta$,
so $c=ax$, $bz=1$, and the second has the opposite c. Both
injections vanish. The [forward update](../blocks/predict.py)
on the first pair sends Y to
$((1-cX)P+XQ,Q+cP)^t$. Thus the block matrix is
$$
 M=I+L,\qquad
 L=X\begin{pmatrix}c-X&-1+cX\\1&-c\end{pmatrix},
 \qquad L^2=-X^2 L.
$$
Both leading trits return, and both first slots are unchanged.

The reverse loop preserves the primitive row including the
incoming trit, as checked by [tails.py](../contact25/tails.py).
Thus all earlier normalized corrections are unchanged. Subtract
the six-pair correction from the new eight-pair correction. Its
weights and leading signs are fixed. At every intermediate step
the first slots are fixed across j because the two first slots
at the site are fixed. The sparse arrays propagate by an affine
matrix over the polynomial ring. The square row has series
$-P_1 P-P_1^2 X$, affine for fixed first slot. Likewise the shifted
linear row is $X(z+W)$. Consequently there exist a fixed polynomial
K and polynomial row H such that
$$
 D_{j+1}-D_j=K+HM^jY.
$$
For the shift S in j and $\Delta=S-1$, this gives
$\Delta^2D_j=HLM^jY$ and $\Delta^3D_j=-X^2\Delta^2D_j$.
In characteristic three, for $r\ge1$,
$$
 D_{j+3}-D_j=-X^2(D_{j+2}-2D_{j+1}+D_j),\qquad
 D_{j+3^r}-D_j=X^{2(3^r-3)}(D_{j+3}-D_j).
$$
Also $\Delta^2D_{j+1}=(1-X^2)\Delta^2D_j$. Therefore its first
nonzero index, if any, is unchanged with j.

At j = 0 the first difference after three insertions occurs
at h = 5,6,7,9 on respectively 1,616,752,1,816,536 paths.
The remaining 656 agree through the tested index 14. The replay
compares the recurrence with direct projection through h = 14
on every base path. Hence the earliest difference after $3^r$
insertions over the family is exactly $h=2\cdot3^r-1$.
This also forces $\Delta^2D$ to vanish through h = 2 as used
above. The displayed periods suffice for finite prefixes. There
cannot be a uniform period even on one path with nonzero
$\Delta^2D$: multiplication by $(1-X^2)^k$ cannot fix a nonzero
polynomial for positive k.

For example take `1211122112211112111121222` at 8 with no
initial zero. At j = 0,3,6,9 the graph is silent through 53.
The trits at $53+2/3$ are respectively 1,2,0,1. Thus the
first-hit reading through this endpoint has exact period nine,
since it has period nine and fails period three. The conclusion
about no common period above concerns the **series**, without
claiming it for the first hit alone.

## Silence cost

Read the first response after five units through absolute degree
33. The decoder is given the remaining four units and N pairs,
promised eligible. Use the three fixed readings
$$
 2A_{18}+A_{24}+A_{31},\qquad 2A_{18}+A_{27},\qquad
 A_{18}+A_{24}+A_{26}.
$$
For the Boolean question of silence through 51, the [all-length
tables](../contact30/periods.py) give 304 projective differences
forbidden in the kernel. Only disagreements on common eligible
suffixes impose constraints. The displayed columns avoid them
all. The [exhaustive column search](../contact29/README.md#why-fewer-readings-fail)
rules out two readings. This is a minimum for fixed linear forms
in that input range with a nonlinear lookup. It concerns neither
eligibility recognition nor the cost for longer output windows.

## Replay

Use Python 3.9+, C++17 and assertions enabled here.

~~~sh
set -eo pipefail
{ python3 -B audit.py; python3 -B silence.py; } | diff -u expected.txt -
~~~

These are finite checks and written deductions using the earlier
reverse classification and free-tail bounds. They do not extend
the graph window to 54, replace the derivative comparison or
constitute Lean verification.

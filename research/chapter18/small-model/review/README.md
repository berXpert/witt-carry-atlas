# SM1 review · Why the first pair can fail

Base `0953589edec0d7ade06e585cc1c466662b8148b5` · [SM1 design](../README.md)

Independent finite calculation using the [sparse recurrence and depth
formula](../../support/README.md). The review takes those formulas as
input and uses neither integer ghosts nor the other SM1 calculation.
All words have seven units, with signs supplied. No Lean claim.

## The two images

Negating every digit negates both slot lists by induction in the pair
recurrence. This fixes $G_i=sA_i$ and $F_i=sB_i+xA_i$ for $i>0$ and
preserves depth. Hence normalize $x=1$ by multiplying all digits and
slots by the original x. Write s for the **normalized** sign. The first
digit is now $-1$. Write the three following pairs as $(a_l,b_l)$, and
put $(i,j,k)=(b_1,b_2,b_3)$.

Let $u,v$ denote the current first tail slots, initially zero, and z
the current leading B slot, initially $-1$. At each pair $(a,b)$,
$$
z'=z-a,\qquad u'=u+a-b(z')^2,\qquad v'=v+au .
$$
Thus $s=-1-\sum_l a_l$. The following substitutions exhaust the ties.
Final u,v are the normalized coefficients at degrees 72 and 126.

| s | a string | u | v |
|---|---|---|---|
| 1 | ++− | $1-i-k$ | $-1$ |
| 1 | +−+ | $1-i-j-k$ | $-1-j$ |
| 1 | −++ | $1-j-k$ | $-1-j$ |
| −1 | +++ | $-i-k$ | $i$ |
| −1 | −−− | $-j-k$ | $j$ |

For equal original signs the first row covers the entire line $v=-1$.
The second covers both other lines since $i+k$ takes every trit. For
opposite signs the last two rows have identical images. Each gives
$v\ne0$ and $u\in\{0,v\}$, four points. Thus neither missing set is an
affine line. In the opposite case the omitted five points are the union
of the lines $v=0$ and $u=-v$.

## Which points determine depth?

Take $F_0=F_4=0$. Evaluate $G_l+sF_l+F_{l+1}$ at the four possible
degrees 378, 396, 402, 404 in order. This covers the sparse window
below 405. All 40 normalized ties have a nonzero result by 402. The
[replay](check.py) uses all 64 normalized words and checks these rules.

* For $s=1$ the first coefficient is $1+u+v$. Off its zero line the
  depth is 378. On the line depth is 396 except at $(0,2)$ where it
  is 402.
* For $s=-1$ only $(0,2)$ cancels the first coefficient among the
  four reachable points. There the +++ row has second slots
  $(A_{78},B_{132})=(0,2)$ and depth 402. The −−− row has $(2,0)$
  and depth 396. Elsewhere depth is 378.

These are normalized coordinates. In the original opposite-sign
coordinates the conflict lies at $(0,s_{\rm original})$. The transfer
rule in [Paper III §2](../../papers/III.md) gives $J/d=(h-162)/10206$
for these depths. The review does not independently verify transfer.

## Why linear compression fails

The table counts distinct points, including a separate column for
points with conflicting histories. Run `python3 -B check.py` here.
The first two output columns are normalized s modulo three and n.

| s | coordinates n | reachable | 378 only | 396 only | 402 only | both 396 and 402 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 9 | 6 | 2 | 1 | 0 |
| 1 | 4 | 16 | 11 | 4 | 1 | 0 |
| 1 | 6 | 16 | 11 | 4 | 1 | 0 |
| −1 | 2 | 4 | 3 | 0 | 0 | 1 |
| −1 | 4 | 8 | 6 | 1 | 1 | 0 |
| −1 | 6 | 8 | 6 | 1 | 1 | 0 |

Whenever the joint label exists, **exactly one** point is labeled 402.
Any nonzero kernel vector would translate it to a different point with
the same readings. Since the domain includes every formal point and
rejection is a separate label, this is impossible. Thus fixed linear
readings need rank n and the coordinate readings attain it. Even
membership alone needs full rank whenever the reachable count is prime
to three, since each accepted fiber of a map with nontrivial kernel
has size divisible by three. This argument does not apply to a promise
that every input is reachable.

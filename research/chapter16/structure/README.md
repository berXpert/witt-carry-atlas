# First cut of the Chapter 15 numeric probes

Base `c5ba70c949d64b9b77615aaee9f0797552495f88`.
Research proof with a finite certificate for [16.47](../cost/README.md).
Run `python3 research/chapter16/structure/replay.py` with assertions on.
Only the standard library is needed.

**Result.** At every length $n\ge2$ the first cut has rank three over
the ternary field. It suffices to use the first four readings (or all
when shorter), varying only digits two and three after the cut.

The first reading and the constant column span the affine functions of
digit one by Chapter 15. The constant is obtained by differencing the
second reading at two choices of digit two. A column escapes this span
exactly when its entries sum to a nonzero residue. Thus a single witness
suffices at each length.

## Reverse the polynomials

Put $m=n+1$, $x=1/t$ and let $R_m$ be the coordinate polynomial
including its own digit, reversed with weight $3^m$. Use words with
the first three digits arbitrary and all later digits zero. At m=3
the third digit contributes only at degree 27 and can be removed.
Write $Q_m$ for the all-zero specialization. Over the rationals the
[integral ghost recursion](../independence/README.md) becomes

$$
R_m=w_m x^{3^m}+\frac{1+x^{3^m}-(1+x)^{3^m}}{3^m}
-\sum_{k=1}^{m-1}\frac{R_{m-k}^{3^k}-(w_{m-k}x^{3^{m-k}})^{3^k}}{3^k}.
$$

Every R has order at least one. The difference $R_m-Q_m$ starts no
earlier than $2m+1$ **over the integers**, by induction. The digit
term costs $3^m\ge2m+1$, and the power difference costs at least
$3^k+2(m-k)$. Write $D_m=(R_m-Q_m)/x^{2m+1}$.
Reading i uses offset $3^i-2i-1$ of D, up to a common constant.
For i from one to four these are 0, 4, 20 and 72.

## Why a finite check suffices

The replay finds $Q_m/x$ constant modulo $(3,x^{73})$ from m=45 through
48. This persists. In the ghost recursion through degree 73, only
$k\le3$ can contribute. The powers divided by $3^k$ depend modulo
three only on the reduced inputs, since cubing gains one digit of
3-adic congruence. The explicit binomial term at degree j is

$$
\frac{(-1)^j}{j}\prod_{a=1}^{j-1}(1-3^m/a).
$$

Through degree 73 each factor differs from one by a multiple of
$3^{m-3}$ in the 3-local rationals. Dividing by j loses at most
three more powers. Thus differences between consecutive explicit terms
vanish modulo three. These comparisons apply to differences, without
assuming integrality of each individual rational summand.

For $m\ge49$, put $V=Q_{45}/x$ and work modulo $(3,x^{73})$. Then

$$
D_m=-\sum_{k=1}^4 x^{3^k-1-2k}V^{3^k-1}D_{m-k}.
$$

Indeed k at least five costs 232 or more after normalization. For the
remaining k every term nonlinear in the difference costs at least
$3^k+4(m-k)$ before normalization, beyond the window. The linear
factor cancels the divisor exactly. The replay verifies
$D_{m+81}=-D_m$ for m=45 through 48 on all 27 inputs. The recurrence
propagates this relation forever. The witness sum discards the common
constant, so a witness survives each 81-step shift.

The replay checks a nonzero witness for every m from 3 through 129.
It retains 332 coefficients. Multiplying the recursion by 243 clears
the relevant powers of three because 729 exceeds the cutoff. Higher
powers cannot contribute. After scaling, reducing modulo 729 suffices
for the final division. The individual powered inputs are cubed with
one more digit of precision at each step. Packed integer cubing uses
slots strictly larger than the maximum possible coefficient.

This certifies one cut only. The first two readings alone do not
suffice in general. At m=4 their columns are affine in digit one.

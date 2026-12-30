# Fast extraction with a deterministic replay option

[scan.cpp](scan.cpp) reads a length $n$ and one or more increasing,
disjoint half-open intervals of length-$(n-1)$ ternary words. Both
endpoints must be multiples of three. The last input digit is zero.
This suffices for every coefficient used here. Each line lists the $n$
readings in increasing order.

## Integral residuals

Write $m=n+1$, $z=1/t$, and reverse the polynomials at coordinate $l$
by multiplying by $z^{3^l}$. We use the [residual recurrence](../high/README.md).
The probe at index $i$ now uses coefficient $h_i=3^i+2(m-i)$ at
coordinate $m$. At the beginning, row $l$ is
$(1+z^{3^l}-(1+z)^{3^l})/3$ modulo $3^l$.
When digit $k$ is next, $R_j$ denotes the residual at coordinate
$k+j$, known modulo $3^{j+1}$. Insert the digit $x$ by taking
$A=R_0+xz^{3^k}$. Replace row $j-1$, for $j\ge1$, by
$$
  (R_j-A^{3^j})/3 \pmod {3^j}
$$
on the interior coefficients. Reset the endpoints to zero. Cubing gains
one trit by binomial expansion, so centered representatives work throughout.
Only the top row can discard every coefficient except the $h_i$.
It is never used as a power input. Divisibility is checked before
reducing each residual.

The trit budgets matter. A trial reducing each divided Frobenius difference
directly to the field already gave incorrect values at five digits.
Replacing $Y$ by $Y+3Q$ changes $(Y^3-Y(z^3))/3$ by $-Q(z^3)$
modulo three. Tracking the integral residual avoids that ambiguity.

## Three words at a time

At $k=n-1$ set $N=3^{n-1}$, $A=R_0$, $T=A^3\bmod 27$,
$C=A^2\bmod 3$, and
$$
 B=(R_1-T)/3\bmod 3, \qquad E=(T-A(z^3))/3\bmod 3 .
$$
Choose a fixed integral lift of $A$ for both occurrences. With both
remaining digits zero, the last residual at each required slot is
$(R_2-A^9-3B^3)/9\bmod 3$. The ninth power needs just a dot product
per slot because
$$
 A^9\equiv T(z^3)+9 C(z^3) E \pmod {27}.
$$
Indeed, expand the cube of $A(z^3)+3E$, taking any lift of $E$.

For $X=xz^N$ in digit $n-1$, the new $B$ modulo three is
$B_X=B-A^2X-AX^2$. The pure cube of the digit is removed by the
endpoint reset. The earlier readings stay fixed through $n-2$ and
$f_{n-1}$ increases by $x$ by triangularity. At $h_n=3N+2$ the
last reading changes by $ux+vx^2$. Expand
$$
 -\frac{(A+X)^9-A^9}{9}-\frac{B_X^3-B^3}{3}.
$$
Terms with $X^3$ have residual order at least three since both $A$
and $B$ have zero constant term. Higher powers overshoot the slot.
Thus no fractional term enters the coefficient, and reducing it gives
$$
 u=[z^{2N+2}](A^2B^2-A^8),\qquad
 v=[z^{N+2}](AB^2-A^4B-A^7).
$$
In the field these products are $C(B^2-C(z^3))$ and
$A((B+A(z^3))^2+C(z^3))$. Two truncated inputs to the square
routine and two dot products complete the three outputs.

## Arithmetic and scope

With `-DEXACT`, all squares and cubes use the [GMP packing routine](../ancestry/scan.cpp).
For $n\le12$ the slot bound for cubes is at most
$(3^{12}+1)^2(3^{14})^3<2^{128}$, and squares need less.
The scanner reuses the Atlas unsigned coefficient vectors with
centered representatives. Conversion back to signed int assumes
the two's complement behavior of the tested Apple Clang.
The exact mode also works without Apple Accelerate. It is much slower.
The recorded large tables use the faster mode below.

Cubes at precision $3^{j+1}$ for $j\ge8$ still use GMP.
For $j\le4$ multiply the centered input $Y$ three times.
For $5\le j\le7$, take $L$ centered modulo $3^{\lceil j/2\rceil}$
and multiply $L^2(3Y-2L)$. The difference from $Y^3$ is
$(Y-L)^2(Y+2L)$, divisible by $3^{j+1}$. Thus all these products
have two factors bounded coefficientwise by 40 and one by 3359.
Squares use centered trits.

The FFT uses zero padding for the full ordinary products. Each result
must be within 0.04 of its nearest integer. A small residual alone
would give no assurance about the correctness of the integer.
The program also checks **every coefficient together**, before
truncation or reduction, using polynomial evaluation in the prime
field of order $p=2^{61}-1$. Two independent uniform points per
process are drawn with `arc4random_buf`, masking to 61 bits and
rejecting $p$. The evaluation uses four interleaved Horner chains
in $x^4$ and one final Horner evaluation in $x$. To reduce a product
plus an addend, split the unsigned 128-bit integer after 61 bits
and add the two parts. One subtraction suffices since the product
plus addend is below $p^2$. A signed coefficient $a$ contributes
$p+a$ via unsigned wraparound.

Every true cubic coefficient has magnitude at most
$(3^{12}+1)^2\cdot40^2\cdot3359<3p/4$, and every rounded coefficient
is checked to have magnitude below $p/4$. For squares both bounds
can be replaced by $10^8$. Hence any incorrect integer gives a
nonzero polynomial difference modulo $p$. Degree is at most $3^{13}$.
The chance of missing that difference at both points is at most
$(3^{13}/p)^2$. The points are reused within each process. This
is valid for a union bound because the calculations do not depend
on the points except for stopping on failure. Even one million
products give a bound below $4.8\times10^{-19}$, assuming uniform
independent draws and correct implementation.

This estimates only the risk of undetected rounding errors. It
does not cover errors in the recurrence, program logic or platform.
The linear algebra on the saved trits is exact. The connection of
the large tables to the numeric probes has randomized checks.

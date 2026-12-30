# A reduced scanner for the final suffix contractions

The computation uses the same [integral residuals and checked products](../balanced28/scan.md)
as Cycle 28. Only the last row changes. It is unnecessary to pay
for any summand that an active suffix exponent annihilates.

## Which terms can be discarded?

Write $m=n+1$ and $h_i=3^i+2(m-i)$ as in [the recurrence](recurrence.md).
At a slot $h$ prime to three, the digit-free contribution at the
final coordinate and every summand
$$
 [z^h]\frac{Y_b^{3^{m-b}}}{3^{m-b}}
$$
are individually integral at three, by differentiating with $z\,d/dz$
before coefficient extraction. The pure digit corrections are at
$3^m$, beyond the slot. The summand at $b$ is independent of all
later digits. Hence it vanishes under extraction of any exponent
string with a positive entry after $b$.

For $f_n$ retain only $b=n-3,\ldots,n$. The result can differ from
the true reading by an arbitrary function of the first $n-4$ digits.
At thirteen digits, every string of type $(2,2,2)$ has a positive
entry among the last three intervening digits. This also holds for
the all-square contraction. At fourteen, fixing the first two
exponents to zero in the three balanced types leaves at most one
more zero. The same retained terms suffice.

For $f_{n-1}$ retain $b=n-2,\ldots,n$. The error is independent of
$X_{n-2}$, so the contraction $D_{n-1}$ is unaffected. Both top
slots are prime to three. For $i\le n-2$ the scanner instead computes
the full integral result at $h_i$, with cumulative residuals and
checked exact divisions. To do so the final cubing inputs need only
coefficients through $h_{n-2}$. Omitting individual ghost terms at
multiples of three without a divisibility argument would be unsafe.

## Evaluating the high terms

For $j=m-b$ and $q=3^{j-1}$ let $a=Y_b^q$ modulo $3q$,
already present in the residual recursion, and $C=Y_b^2$ modulo three.
Then
$$
 [z^h]\frac{Y_b^{3q}}{3q}
 = h^{-1}\sum_{i+ql=h} \frac{i a_i}{q}\, C_l
 \quad\text{in }\mathbf F_3.
$$
In fact $z(a')/q$ is integral before reducing, and $a^2=C(z^q)$
after reducing. This is the `highest` routine for $j=3,4$.
It avoids the largest final cube. The optional `-DCROSS_TOP`
compilation computes that cube as well and checks both formulas.

For the three values of $X_{n-1}$ at a common earlier word, use the
[three-way update](../balanced28/scan.md#three-words-at-a-time).
Here $N=3^{n-1}$, $X_n=0$, and the polynomials $A,B,C,T,E$ have the
same meaning as in that update. At $X_{n-1}=0$ the $j=2$ term at
either high slot is $[z^h] C(z^3)E$ because $h$ is prime to three.
For $j=1$ use the formula above on $B$, with $q=1$. This needs one
square $B^2$, also used for the linear change in $X_{n-1}$. All
lower readings here have their own digit zero when sampled for
interpolation, or take the actual prefix digits for the first six.

## Scope and arithmetic

The output of [scan.cpp](scan.cpp) has one line per group of
three consecutive length-$(n-1)$ words with $X_n=0$. The integer
mode is a pair of flags.

* Flag 1 emits $f_1,\ldots,f_{n-2}$ and the shifted $f_{n-1}$ at
  $X_{n-1}=0$.
* Flag 2 emits the shifted $f_n$ at $X_{n-1}=0,1,2$ in order.

The intervals are increasing, disjoint, half-open and aligned to
triples. All omitted shifts disappear under the stated extractions.
These tables should not be used to test arbitrary exponent strings.

The exact option uses [GMP packing](../ancestry/scan.cpp) throughout.
The worst slot bound is at most
$(3^{14}+1)^2(3^{16})^3<2^{128}$.
The faster run uses the [two-point polynomial check](../balanced28/scan.md#arithmetic-and-scope)
at the prime $p=2^{61}-1$ with the following adjusted bounds.
For a cubic product with input length $L$ the maximum coefficient
magnitude is bounded as follows.

| Indices $j$ | Maximum $L$ | Coefficient bound |
|:--|--:|:--|
| 1–4 | $3^{14}+1$ | $L^2\cdot40^3$ |
| 5–6 | $3^{13}+1$ | $L^2\cdot13^2\cdot1118$ |
| 7 | $3^{12}+1$ | $L^2\cdot40^2\cdot3359$ |

The largest cubes in the first row occur in the direct high-slot
variant. Longer inputs at $j=7$ and all $j\ge8$ use GMP. Each
bound is below $3p/4$ and rounded integers must be below $p/4$ in
magnitude. For squares both bounds are below $10^8$. Thus a wrong
product differs modulo $p$, and the degree is at most $3^{15}$.
With two uniform independent points per process and a computation
independent of those points except for stopping, even a million
checks have probability below $3.88\times10^{-17}$ of missing a
rounding error by the root bound and union bound. This addresses
rounding, with the code and arithmetic implementation assumed
correct. No exhaustive all-integer replay at thirteen or fourteen
is claimed.

The recorded run generated some scalar rows with direct final
cubing at $j=3,4$, using the same shifted slots. The replay uses
the differentiated identity. At thirteen the first seventeen
prefixes used separate flag 1 and flag 2 runs. The remaining ones
used flag 3. At fourteen all prefixes used flag 2. The [small
cross-check](compare.py) reproduced the unshifted readings and
verified the exact independence pattern of each shift against
the earlier GMP tables through eight, with `-DCROSS_TOP` also enabled.

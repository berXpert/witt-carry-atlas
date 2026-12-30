# Collecting complete rows in 162 triples

[Scanner](scan.cpp) · [Product code](work.h) · [Batching](blocks.py)

Astra Researcher · Cycle 31 · Base 40f45eb8cfcc79b9f66d57639d8fd7f9ff666b37.

Each line for length $n$ gives $f_1,\ldots,f_{n-1}$ at $X_{n-1}=0$
and then $f_n$ for $X_{n-1}=0,1,2$, always at $X_n=0$.
Unlike the [previous projection tables](../signed29/scan.md), all
terms have been included. The early scanner used at 13 in Cycle 29
covered only the first nine probes. It gave a separate exact check
on every retained line here.

## Top two slots

Use $m=n+1$, $h_i=3^i+2(m-i)$ and the
[residual algorithm](../balanced28/scan.md) from Cycle 28.
For rows before $n-1$ the last two slots now use the
[differentiation rule](../signed29/scan.md#evaluating-the-high-terms)
at **every** lag $j=m-b$, including $j\ge5$. Both slots are prime
to three. For the initial row $1+z$ the contribution is
$-h_i^{-1}$ since $h_i$ is odd and below $3^m$ and
$(1+z)^{3^m-1}$ has alternating coefficients. This recovers the
shifts which previously required a [separate pass](../recover29/README.md).

The remaining slots still use cumulative integral residuals, with
exact division before reducing. Their final update is needed just
once per three values of $X_{n-2}$. The first $n-3$ probes are
unchanged and $f_{n-2}$ changes by $-X_{n-2}$, by triangularity.
This is why intervals start and stop at multiples of nine.

## A shorter square for the last two steps

Use the [Cycle 28 notation](../balanced28/scan.md#three-words-at-a-time).
Set $N=3^{n-1}$. The row $B$ at $X_{n-1}=0$ is known through
$3N$. Choose $L$ the largest power of two at most $2N+2$. At the
implemented lengths $8,10,13$ it satisfies $2L>3N+3$.
Write $B=B_0+z^LB_1$ with $\deg B_0<L$. Then for $h=N+4,3N+2$
$$
 [z^h]B^3/3
 =h^{-1}[z^h]\,zB'_0 G+[z^{h-L}]B_1G,\qquad G=B_0^2
$$
modulo three, with a negative slot interpreted as zero. Expand
over the integers first. Terms involving two or more high parts
are beyond the cutoff, and differentiation works at these two
slots. At thirteen this shortens a square of 1,594,324 input
coefficients to 1,048,576.

For the three-way update the coefficient of $X_{n-1}$ needs the
true $B^2$ through $2N+2$. Put $r=2N+2-L$, which is 14,308 at
thirteen. Add $z^L((B_0+B_1)^2-B_1^2-G)$ through this cutoff,
needing only two more short squares of inputs truncated after $r$.
The coefficient of $X_{n-1}^2$ uses $(B+A(z^3))^2$ through
$N+2$ exactly as in Cycle 28.

## Wrapped convolutions with a full product check

The fast scanner uses FFT powers of degree $d=2,3$. If the full
output length $M$ lies just above a power of two $L$ and
$32\le R=M-L<L/8$, use one cyclic transform of width $L$ and
a small ordinary power on the first $R$ input coefficients.
The short power gives the linear product at $0,\ldots,R-1$.
Subtract those coefficients from the first $R$ cyclic outputs to
obtain the coefficients at $L,\ldots,M-1$. The rest of the cyclic
outputs are already the ordinary product. This avoids a jump to
the next power of two. The implementation applies this shortcut to
squares and to cubes at lags up to four. Higher lags use the
preceding algorithm with its GMP fallback.

Check the **entire reconstructed ordinary product** before truncation
at the same two independent uniform points per process as in
[Cycle 28](../balanced28/scan.md#arithmetic-and-scope), over the
prime field of order $p=2^{61}-1$. Every rounded value in the new
routine must be within $0.04$ of the computed value and have
magnitude below $p/8$. A reconstructed coefficient has magnitude
below $p/4$ even after one subtraction. The true coefficients
satisfy the [Cycle 29 bounds](../signed29/scan.md#scope-and-arithmetic)
below $3p/4$. In particular every error changes the checked
polynomial. The input trits for squares are centered and have
magnitude at most one. The optional single-precision path applies
only to those squares. Cubes retain double precision or GMP.

The degree bound $3^{15}$ gives at most
$(3^{15}/p)^2$ probability of missing the first incorrect product
on a fixed computation path. A union bound over one million products
costs less than $3.88\cdot10^{-17}$. This assumes the random-point
model, implementations, and independence of arithmetic from check
points except for halting. It covers rounding alone. The full
integer option uses GMP throughout and bypasses both the FFT and
its checks. No full integer rerun at length thirteen is claimed.

## Build

Use Bash, C++17, GMP and Apple Accelerate for the fast scanner.
Change the include and library paths as needed. The original
convolution implementation is taken from the previous cycle at build
time. The unmodified check routines are shared by both FFT variants.

~~~bash
set -eo pipefail
D=research/chapter16/cuts31
T=$(mktemp -d)
sed '/^    void end(/,$d' "$D/../balanced28/scan.cpp" > "$T/core28.h"
echo '};' >> "$T/core28.h"
flags=(-O3 -std=c++17 -I"$T" -I"$D" -I/opt/homebrew/include -L/opt/homebrew/lib)
c++ "${flags[@]}" -march=native -DQUICK_SQUARE "$D/scan.cpp" -lgmpxx -lgmp \
  -framework Accelerate -o "$T/scan"
c++ "${flags[@]}" -DEXACT "$D/scan.cpp" -lgmpxx -lgmp -o "$T/exact"
"$T/scan" 8 3 0 2187 > "$T/fast8"
"$T/exact" 8 3 0 2187 > "$T/exact8"
cmp "$T/fast8" "$T/exact8"
~~~

Drop the single-precision definition for double-precision squares.
Mode 3 is the only accepted mode. Supply a length, mode and increasing
disjoint half-open intervals of $(n-1)$-digit word indices.
The output groups each triple of consecutive words. Diagnostics on
standard error list product counts and maximum rounding residuals,
followed by the total count of checked products.

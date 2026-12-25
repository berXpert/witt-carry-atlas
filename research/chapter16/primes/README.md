# Numeric probe ranks at two and five

Base `e5074cf83ce1ec52b608ad8c166fa1b21f1eb0be`. Research arguments
with finite certificates. Use all words and the [Chapter 15](../../chapter15/README.md)
numeric readings. The [triangular bound](../middle/reduction.md) at prime p is
$\min(p^j,j+1+(p^{n-j}-1)/(p-1))$ for internal cut j.
The propagation arguments still work. Universal equality fails.

## Smallest binary obstruction

At length three over the binary field the map is exactly
$(1+x_1,1+x_2,1+x_2+x_3)$. Fixing digit three leaves only affine
functions of the first two digits, hence rank three instead of four.
The output still determines the input. All other interior cuts through
ten binary digits and every interior cut through five quinary digits
attain the bound. See [ranks](results.txt), with prime and length followed
by the ranks including the output cut. This does not decide the general
ternary or quinary conjecture.

## Binary lower bounds for all lengths

The first internal cut has rank two by triangularity and the constant.
For $n\ge4$ every internal cut $j\ge2$ has rank at least $j+2$.
In particular the second has rank four and the last has rank $n+1$.

**Second cut.** The affine span has dimension three. A column outside it
has nonzero sum over the four prefixes. [Replay](early.py) finds such
a column in the first five available probes, varying digits three and
four and setting later digits to zero, for every $5\le m=n+1\le72$.
At m=4 it checks the exception. For larger m use the
[reversed ghost argument](../structure/README.md) at prime two.
Here $D_m=(R_m-Q_m)/x^{m+1}$ and the offsets are $2^i-i-1\le26$.
The order bound follows from $2^k\ge k+1$. At precision 28 the
zero series $Q_m/x$ stabilizes by m=36 and D has period 32 from there.
The replay checks both assertions at the first five consecutive indices,
including their translates in the second comparison. They propagate
because the zero series needs only lags through four (denominators
through degree 28 lose at most four powers of two each), and from
m=41 the difference satisfies

$$
D_m=\sum_{k=1}^5 x^{2^k-1-k}(Q_{36}/x)^{2^k-1}D_{m-k}
\pmod{2,x^{28}}.
$$

Indeed nonlinear losses are at least $2^k+2(m-k)$, beyond the
window, and lag six costs 57. The replay takes 101 terms, clearing
denominators by 64 before division modulo 128. Squaring gains a digit
of precision. The packed slots suffice since $101\cdot128^2<2^{32}$.

**Later cuts.** For $n\ge6$ the reduced final probe contains the
monomial $X_2\cdots X_{n-1}$. Extracting its suffix part by interpolation
leaves a prefix function with nonconstant slope in digit j for every
$j\ge3$. This adds a dimension to the first j readings and constant.
The shorter cases follow by enumeration.

## Dense coefficient proof

Use [the weighted recurrence](../middle/README.md) at two, so
$X_i^2=z^{2^i-1}X_i$. Put $X_1=0$ and write
$H_m=A_m+z^{m-2}X_2 D_m$ for $m\ge2$ with A independent of digit two.
The factor follows by the loss argument of [16.3](../independence/README.md).
The target degree in D is three, since the final probe loss is
$2^n+1$ and we subtract one, the weights of digits two through n−1,
and $m-2$. Work through degree three. Variables from index three onward
square to zero in this window. Put $C_i=A_i+X_i$ for $i\ge3$,
$C_i=A_i$ otherwise.

The A recursion subtracts $z^{2^k-1} C_{m-k}^{2^k}/2^k$ from the
explicit binomial series for lags one and two only. Compute with
denominators cleared by four modulo eight. For D the lag k shifts
by $2^k-1-k$, excluding k at least three. Over the binary field
$D_3=C_2$ and for $m\ge4$,

$$D_m=C_{m-1}D_{m-1}+z C_{m-2}^3 D_{m-2},$$

using the placeholder $D_2=1$ only in this formula. For source index
i at least three, a second copy of the varying part costs an extra
$i-2+3\ge4$ including reduction of the square. At i=2 the pure
square is subtracted in lag one and the extra cost in lag two is at
least $1+3$. The linear power multiplier cancels the denominator.

[Certificate](dense.py) computes A and D through m=12. For A only
digits $m-3$ through $m-1$ can occur by the weight bound. For each
D term of degree h store missing digits among indices three through
$m-1$. Discard it after checking the current target if any missing
index b satisfies $m-b>3-h$. A future multiplier containing that digit
costs at least $m-b$ by the same weight bound, so it cannot repair the
omission. The discarded term cannot affect a later retained state or
target, as every later target requires b. Thus both stored masks use
at most three recent digits. The script verifies identical translated
states from m=6 through 12. The explicit part is stationary modulo two
there, by the binomial product through degree four (valuation loss at
most two plus one). Equal reduced A inputs suffice since raising to
$2^k$ gains k digits before division. The two-lag transition therefore
repeats indefinitely. The degree-three target equals one from m=7.

## Replay

From this directory with assertions enabled, use Python 3.10+ and GMP.

```sh
g++ -std=c++17 -O3 rows.cpp -lgmpxx -lgmp -o /tmp/prime-rows
python3 check.py /tmp/prime-rows > /tmp/prime-ranks
diff -u results.txt /tmp/prime-ranks
python3 early.py
python3 dense.py
```

The first replay uses integral ghost residuals with one extra p-adic
digit per remaining division and the Atlas packed polynomial power.
It checks bijectivity and ranks by modular elimination.

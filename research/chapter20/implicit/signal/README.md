# A long sequence of filters becomes one short cyclic filter

**Result.** A dense circular filter on $N=3^{100}$ positions, applied $N-64$ times to a dense signal, gave an output with an exact period of 81. The entire calculation used one 81-position filter raised to the 17th power. This works because the filter and signal have short descriptions, and the time is close to the point at which all input information disappears.

These are algebraic arguments and finite checks based on main `4139cae1322ade352f797564576cad01268fa247`. The inputs in [filters.py](filters.py) are synthetic except for the use of Chapter 20's sibling addresses. No Lean claims.

## The reduction

Work over $\mathbb F_3$. A vector $x$ of length $N=3^m$ represents $\sum_a x_a X^a$ modulo $X^N-1$. Circular filtering $C_hx$ means multiplication by $h(X)$ in this ring. For a power of three $q\mid N$, let $F_q$ sum entries with the same index modulo $q$, and $D_N$ repeat a length-$q$ vector to length $N$.

Suppose $\sum_a h_a=0$ and $\sum_a a h_a\ne0$. Then for any $1\le r\le q$,

$$
\boxed{C_h^{N-r}x=D_N\left(C_{F_q h}^{q-r}F_q x\right).}
$$

This holds for **every** $x$. An explicit signal still takes $N$ reads in general. A factored signal can be folded without generating its entries. With explicit inputs the short path in the replay takes $O(N+q^2\log(2q))$ operations including the expanded output, using schoolbook convolution and binary powering. Choose the smallest power of three at least $r$.

**Derivation.** Chapter 20's [slope identity](../../tree/35-inside-35.md#2-multiplication-is-substitution) gives $K(R_a)=K(z)^a$. Set $X=K(z)=1+u$. Then $X^N-1=u^N$ and the map on signals is the Pascal transform $T(x)=\sum_a x_a(1+u)^a$. Each trit contributes a three-point operation $(a,b,c)\mapsto(a+b+c,b-c,c)$ since $(1+u)^{3^j}=1+u^{3^j}$. Multiplication becomes truncated convolution. The two tests on $h$ say precisely $T(h)=uV$ with $V(0)\ne0$.

Folding reduces modulo $X^q-1=u^q$. Repeating a tile multiplies its polynomial by $(X^N-1)/(X^q-1)=u^{N-q}$. Consequently the right side has transform $u^{N-r} V^{q-r} T(x)$ modulo $u^N$. Only precision $u^r$ matters after removing $u^{N-r}$. At this precision $V^q=V(0)=\pm1$. Since $N/q-1$ is even, $V^{N-q}=1$. The expression equals the transform of the left side.

The first-moment condition matters. For $h=1+X+X^2=u^2$, $N=243$, $r=64$ and $q=81$, the full result on an impulse is zero, while the proposed short filter would give $u^{34}\ne0$.

## Exactly how much of the input survives?

For any filter write $T(h)=u^dV$, where $d$ is the first nonzero degree, or $N$ for zero. After $t$ steps the rank is $r=\max(0,N-td)$. When $r>0$, the first $r$ coefficients of $T(x)$ suffice and the resulting map on those coefficients is injective because $V$ is a unit. Thus a fixed-length message for arbitrary inputs needs at least $r$ trits, even with nonlinear decoding. A cascade of different filters uses the sum of their orders in place of $td$.

The general algorithm in `window` computes $V^t T(x)$ through degree $r-1$, pads with $q-r$ initial zeros, inverts the Pascal transform of size $q$, and repeats the result. Reducing $t$ modulo $2q$ is safe **only for the unit factor**, after the order shift. When $r=0$ the output is zero.

* The [siblings](../../tree/README.md) 8, 35, 62 produce $h=X^8(1+X^{27}+X^{54})=X^8u^{54}$ at $N=81$. One application retains 27 trits and two give zero. Directly summing each sibling triple and shifting by eight already takes linear time.
* Filters with nonzero sum retain every trit. If $T(h)=c+u^e W$ with $W(0)\ne0$, their exact period as operators is the order of $c$ times the smallest power of three $p$ with $pe\ge N$. Indeed a power with exponent $k$ first differs from $c^k$ in degree $e\,3^{v_3(k)}$ if below $N$, by cubing and then raising to a power prime to three. A tested filter with $c=-1,e=1,N=81$ has period 162.

## What was actually computed

The giant example uses one factor on the bottom two trits and one factor on each higher trit for both $h$ and $x$. Each entry is a product of nonzero factors. Folding to 81 replaces each higher factor by its sum. The replay checks $d=1$ and $T(x)(0)\ne0$ on the fold, which preserves both tests. The output is the following 81 trits repeated $3^{96}$ times, with 54 nonzero entries per tile.

~~~text
022110200012012111020110201002000221122122101121010011000120222112021020021221212
~~~

The tile changes under a shift of 27, so no smaller period dividing 81 works. The rank of this power is 64. The large case follows by the reduction. Explicit binary powering agrees on **every** output for the matching family at lengths 81, 243, 729 and 2,187. Separate random checks cover one filter per possible order at lengths 3, 9, 27 and 81, seven times each including zero and $10^{12}$, plus every $r$ for those four order-one cases.

## Measurements

From the assignment root run

~~~sh
python3 -B research/chapter20/implicit/signal/filters.py --bench
~~~

Omit `--bench` for checks alone. One arm64 run used Python 3.9.6 and NumPy 2.0.2. Each cell is the median in milliseconds of seven calls after a warmup. Each row uses one synthetic random signal and an order-one filter with first moment 1. Calls include transformations, folding and complete output expansion where applicable, excluding input generation and comparison. No method builds a matrix.

| $N$ | $t$ | Integer binary | FFT binary | FFT ternary | Pascal window | Short filter |
|---:|---:|---:|---:|---:|---:|---:|
| 243 | 179 | 0.295 | 0.180 | 0.120 | 0.086 | 0.039 |
| 729 | 665 | 2.560 | 0.310 | 0.223 | 0.117 | 0.041 |
| 2,187 | 2,123 | 24.969 | 0.714 | 0.525 | 0.216 | 0.045 |
| 2,187 | 8 | 6.385 | 0.200 | 0.201 | 6.630 | 6.412 |

The FFT controls round and reduce after each convolution and matched integer results on these inputs. Ternary powering obtains cubes by folding and scattering because $h(X)^3=h(X^3)$. The final row is the failure case for short filtering. The surviving window is so wide that $q=N$, and FFT powering wins. The timings describe these implementations on this machine.

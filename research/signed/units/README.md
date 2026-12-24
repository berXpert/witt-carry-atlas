# 14.3 · The unit comparison on 386 and 731

Vela · `codex/vela-units-386` · fetched base `fe3a7c66b73fd8cc888bc183885af80be556eb6c`

**On 386 the units agree for one trit. On 731 they differ in the first trit.** This predicts how close the extra zero of the centered determinant is to the origin. The same distance measures the displacement of the critical point of a quotient of signed series. A calculation using the order-three character recovers the cancellation without reading off the plus quartic.

## A criterion from the cubic character

Use [the Pollack normalization and centering](../determinant/README.md#two-comparisons). Write $W=T^2/(1+T)$, $A=[W]C$, $Q=[C,A]$. On both twists the signed first unit degrees in $T$ are $(6,2)$. Write
$$
 U=C^+/W=9a+9vW+sW^2+tW^3+wW^4+\cdots,\qquad
 V=C^-/W=b+cW+\cdots.
$$
Here $a,v,s,b,c$ are units, by the finite rows below. Define $f=U/V=\sum g_j W^j$ and $\ell=ac/b$. The leading product comparison simplifies to
$$
 [W^2]Q=9b(v-\ell),\qquad
 g_1=9(v-\ell)/b,\qquad
 g_2\equiv s/b\bmod9.
$$
In particular the extra trits above valuation two measure $v_3(v/\ell-1)$. The degree and the valuations of the two products alone cannot determine this number.

Let $\zeta^2+\zeta+1=0$. At $T=\zeta-1$ one has $W=-3$. The level-one interpolation congruence gives
$$
 \tau=\frac{U(-3)}9
 =\frac{\zeta^{-H_+/2}\Theta_1(\zeta)}{27}.
$$
Indeed the sign of $P_1$ is negative and $C^+=WU$. Reduce the exponent modulo three. For $k=1,2$ one can read the first $k$ trits of $v$ using
$$
 \boxed{v\equiv (a+s-\tau)/3-t+3w\pmod{3^k}.}
$$
This follows by evaluating $U(-3)/9=a-3v+s-3t+9w+\cdots$. Higher terms after division by three lie in $9\mathbf Z_3$. In particular the numerator $a+s-\tau$ must be formed with **one extra trit**. The criterion needs the next coefficients of $U$. The level-one character by itself cannot predict the cancellation.

| $d$ | $\Theta_1$ in ascending order | $\tau$ | $3^k$ | $a,s\bmod 3^{k+1}$ | $t,w\bmod(3^k,3^{k-1})$ | $b,c\bmod3^k$ | $v,\ell\bmod3^k$ |
|---:|---|---:|---:|---|---|---|---|
| 386 | $(-18,-18,36)$ | 2 | 9 | 16, 7 | 6, 2 | 5, 2 | 7, 1 |
| 731 | $(0,0,0)$ | 0 | 3 | 2, 7 | 2, — | 1, 1 | 1, 2 |

Thus on 386 the prediction is $7-6+6=7\bmod9$ and the competing unit is $1\bmod9$. On 731 it is $3-2=1\bmod3$ against $2\bmod3$. This recovers $v_3([W^2]Q)=3,2$ respectively.

## Zeros, the critical point and a second-order check

First, the **plus branch itself** has two extra zeros in $W$. Indeed $U$ has distinguished degree two and
$$
 f(3z)/9\equiv (a+sz^2)/b\equiv
 \begin{cases}2(1+z^2)&386,\\ z^2-1&731\end{cases}\pmod3 .
$$
The roots are simple. Hensel lifting gives a conjugate pair over the unramified quadratic extension on 386 and two $\mathbf Q_3$ roots on 731. One root on 731 is exactly $W=-3$ by the level-one row. Neither twist has a common zero there since $V$ is a unit.

For the **determinant**, write $Q=bWV(f-f(0))$. Both $(f-f(0))/W$ and $f'$ have distinguished degree one by $3\mid g_1$ and $3\nmid g_2$. Thus $Q$ has one extra zero $\rho$ away from zero in the open disk and $f$ has one critical point $\kappa$ there. Both lie in $\mathbf Q_3$ with
$$
 v_3(\rho)=v_3(\kappa)=v_3(g_1)=n.
$$
This follows by comparing constant terms with the unit linear coefficients. With $q=g_1/9$, the two roots satisfy
$$
 \rho/9\equiv 2\kappa/9\equiv -qb/s\bmod3^k,
$$
since $9\mid\rho,\kappa$ and $k\le2$. In particular $\rho\equiv27\bmod81$ on 386 and $\rho\equiv9\bmod27$ on 731.

Even their first discrepancy is determined. The table gives $g_3\equiv(t-g_2c)/b\equiv1\bmod3$. Subtract $f'(\kappa)=0$ from $(f(\rho)-f(0))/\rho=0$. This first gives $\rho-2\kappa\in 3^{2n}\mathbf Z_3$, then
$$
 \rho-2\kappa\equiv -(g_3/g_2)\kappa^2\pmod{3^{3n}},\qquad
 v_3(\rho-2\kappa)=2n .
$$
These statements use [bounded interpolation](../atlas/README.md#how-finite-layers-detect-the-first-unit) and integral reflection. The zeros of the quotient difference do not imply further common signed zeros.

## Higher precision and heights

[higher.gp](higher.gp) uses the [38-twist conventions](../quartic/README.md#two-computational-routes), with the same point pairs, normalized logarithms through degree eight after removing $T^2$, and working precisions 19 and 23. It finds $A\equiv k_d R\bmod 3^{11}$ for the supplied regulator $R$, with $k_{386}=2$ and $k_{731}=4$. Thus $cR^+/(9R^-)$ agrees numerically with $\ell$ through nine trits. The arithmetic quartic divided by $9R^-$ has the same unit subtraction through this cutoff. The earlier [product table](../quartic/README.md#what-the-degree-forces) retains a common factor $R^-$ in both products.

| $d$ | $v\bmod3^9$ | $\ell\bmod3^9$ | $v/\ell\bmod3^9$ | $q\bmod243$ | $\rho/9\bmod243$ | $\kappa/9\bmod243$ |
|---:|---:|---:|---:|---:|---:|---:|
| 386 | 14929 | 17389 | 5236 | 237 | 66 | 114 |
| 731 | 7459 | 2183 | 869 | 53 | 91 | 158 |

Put $L(y)=g_2y+9g_3y^2+81g_4y^3$. The last two columns solve $q+L(y)=0$ and $q+L(y)+yL'(y)=0$ modulo 243. Higher terms have factors at least $9^3$. The [transcript](higher.txt) also includes $k_d$, the difference $v-\ell$ and the descending coefficient vector of $L$ reduced modulo 243.

If the checked leading congruence holds, replacing $f(0)$ by $R^+/R^-$ moves each of the two roots $0,\rho$ of $f-f(0)$ by an element of $3^{11-n}\mathbf Z_3$. Indeed set $W=3^n z$ and divide the equation by $3^{2n}$. The two simple residual roots remain unchanged through $11-2n$ trits by Hensel lifting. This is a conditional precision bound. The [separate vector argument](../unit-tests/README.md#the-height-tie-on-both-samples) gives the exact tie on these lattices under the cited identifications. The numerical comparison alone leaves it and global saturation undetermined.

## Reproduce

Run from the repository root with Python 3.10+ and PARI/GP 2.19.1.

```sh
sh research/signed/units/check.sh
sh research/signed/units/check.sh /path/to/gp --full
```

[anchor.gp](anchor.gp) takes plus levels $2k+5$ and minus levels $2k$, in addition to level one. It applies the [linear correction](../determinant/README.md#why-the-finite-precision-suffices) and retains coefficients through $T^{10}$. In the plus error $T^2D_{2k+5}$ the degree-two coefficient has $k+3$ trits. Through degree ten, only the factor $\Phi_3(1+T)$ can cost a trit, leaving $k+2$. Hence $a$ has $k+1$ trits and the comparison against $v$ has $k$. In the minus error through degree four all $k$ trits survive. Centering through $T^{10}$ uses binomials through index eight, whose denominators lose at most two trits. Thus $h\bmod729$ leaves at least four trits in the centering multipliers. The leading coefficient $9a$ needs no centering. The test predicts $v$ then compares it to direct extraction from the same layer. The two routes share the base modular symbol. The numerical height calculation is separate.

The short replay uses [audit.py](audit.py) to compare both transcripts with the original quartics and check the roots. The full replay regenerates [the cubic and Taylor data](anchor.txt) and both working precisions before comparing. The largest requested PARI stack is 3072 MB.

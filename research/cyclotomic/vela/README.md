# Exact signed coefficients for $E_{34}$ at 3

Vela · Chapter 13.3 · base `150b964d0c77206633adeeed0863145401716ccc`

**Result.** In the convention below the two quadratic coefficients are
$(47,69)\bmod 81$, with valuations $0,1$ respectively. These are coefficients
of signed 3-adic series. The computation uses rational modular symbols and
the research argument below, with the stated interpolation input. It does
not compute heights, the order of the Tate–Shafarevich group or the leading
coefficient of the complex L-function. No Lean claim is made here.

## Which series?

Use [18496.j3](https://www.lmfdb.org/EllipticCurve/Q/18496/),
$E:y^2=x^3-1156x$, of rank two and conductor $N=18496$. Its reduction
at 3 has four points, so $a_3=0$. Put $Y=1+T$ and fix the cyclotomic
generator corresponding to $4\in1+3\mathbb Z_3$. Write $\Omega_E$ for the
least positive real period of $dx/(2y)$, **one component**. Using the
integral over both real components would halve all the normalized symbols
and both answers. For the associated normalized newform $f_E$ use
$$
s(r)=\Omega_E^{-1}\operatorname{Re}
\left(2\pi i\int_{i\infty}^r f_E(z)\,dz\right).
$$

At level $n$, put $b=3^{n+1}$. The units modulo $b$ are uniquely
$\pm4^j$ with $0\le j<3^n$ by $v_3(4^{3^k}-1)=k+1$.
Write $\phi_i=\Phi_{3^i}(Y)$ for $i>0$ and define
$$
\Theta_n(Y)=\sum_{j=0}^{3^n-1}2s(4^j/b)Y^j,\quad
B_n=\prod_{1\le i<n,\ i\not\equiv n\ (2)}\phi_i,\quad
D_n=\prod_{1\le i\le n,\ i\equiv n\ (2)}\phi_i .
$$
The factor two uses $s(-r)=s(r)$. With $e_n=(-1)^{\lfloor n/2\rfloor+1}$
set $P_n=e_n\Theta_n/B_n$. Our identification with signed L-functions
uses the bounded integral series and primitive-character interpolation of
[Pollack–Rubin, section 7, (10)–(12)](https://www.math.uci.edu/~krubin/preprints/pollack-rubin.pdf#page=11),
in the period convention above. Specifically, at each primitive $3^n$-th
root $\zeta$ we require
$$
F^\pm(\zeta-1)=e_n\Theta_n(\zeta)/B_n(\zeta)
\quad(+\text{ for odd }n,\ -\text{ for even }n).
$$
Indeed the character $\chi(4)=\zeta$ has conductor $b$, and summing
the Fourier primitive at $a/b$ against $\chi(a)$ gives
$\tau(\chi)L(E,\bar\chi,1)/\Omega_E$ by the Gauss sum identity. Evenness
kills the imaginary part of each symbol in the paired sum. The formula
uses the Gauss sum at **conductor** $b$, one power higher than the order.
These are the plus/minus conventions, with no unverified identification
of the two entries with a sharp/flat regulator.

## Exact arithmetic input

1. Start with [32.a3](https://www.lmfdb.org/EllipticCurve/Q/32/a/),
   $E_1:y^2=x^3-x$. For its
   [form](https://arxiv.org/pdf/2103.06154#page=8)
   $f=\eta(4z)^2\eta(8z)^2$, normalize the real integral from infinity
   to zero to 1. Its actual value is $L(E_1,1)=\Omega_1/4$.
   To see the factor, let $q=e^{2\pi iz}$, $Q=q^2$ and
   $\lambda=\theta_2^4/\theta_3^4$ at nome $Q$.
   [Theta products](https://dlmf.nist.gov/20.4) give
   $f=\theta_2^2\theta_3\theta_4/4$. The usual
   [nome relation](https://dlmf.nist.gov/22.2) gives
   $Q\,d\lambda/dQ=\theta_3^4\lambda(1-\lambda)$ by
   [differentiating the elliptic integrals](https://dlmf.nist.gov/19.4)
   and applying [Legendre's relation](https://dlmf.nist.gov/19.7).
   Hence $\int_0^1 f\,dq/q=\mathrm B(1/2,1/4)/8$ while
   $\int_1^\infty dx/\sqrt{x^3-x}=\mathrm B(1/4,1/2)/2$.
2. Let $M(c,d)$ denote this normalized real integral from $g0$ to $g\infty$
   for $g\in\mathrm{SL}_2(\mathbb Z)$ with bottom row $(c,d)$.
   Invariance gives 48 projective classes modulo 32. Solve over the
   rationals using reversal, triangle and conjugation
   $$
   M(c,d)+M(d,-c)=0,\qquad
   M(c,d)+M(d,-c-d)+M(-c-d,c)=0,\qquad M(c,d)=M(-c,d).
   $$
   Add $M(1,0)=1$ and $T_3M=0$. The Hecke sum on a path applies $z\mapsto
   3z$ and $z\mapsto(z+j)/3$ for $0\le j<3$ to both endpoints.
   Continued fractions split paths from infinity into determinant-one
   edges, with denominator signs harmless by conjugation. The first
   convergent needs denominator seeds $(1,0)$, as reversing these in a
   trial run led to inconsistent equations. The code checks full pivot
   rank, consistency, integral answers and the separate Hecke eigenvalues
   $-2,0,6$ at $5,7,13$. Write $M(r)$ for the resulting sum from infinity
   to $r$.
3. Twist by the primitive even quadratic character $\psi=(136/\cdot)$
   of conductor 136. Since $f_E=f\otimes\psi$ (the bad factors at 2 and
   17 both have zero coefficients), translating the Fourier primitive
   and using $\tau(\psi)=\sqrt{136}$ gives
   $$
   s(r)=\frac{\Omega_1}{4\sqrt{136}\,\Omega_E}
   \sum_{u\bmod136}\psi(u)M(r+u/136)
   =\frac18\sum_{u\bmod136}\psi(u)M(r+u/136).
   $$
   Here $\Omega_E=\Omega_1/\sqrt{34}$ by changing variables in the
   minimal equations. The finite sum gives $s(0)=0$ exactly. All symbols
   belong to $\mathbb Z[1/2]$, which suffices at 3.

## Why the double zero holds at all levels

Write $m=\lceil n/2\rceil$. The following argument does not assume a
3-adic BSD rank statement.

* At $s(0)=0$ the Hecke equation
  $s(3r)+\sum_{j=0}^2s((r+j)/3)=0$ gives $\Theta_0=0$.
  At $r=1/3$ and $-1/3$ it gives $\Theta_1(1)=0$. Grouping the three
  lifts of each class at level $n-1$ gives for $n\ge2$
  $$
  \Theta_n\equiv-\phi_{n-1}\Theta_{n-2}\pmod{Y^{3^{n-1}}-1}.
  $$
  In particular every augmentation vanishes. For $n=2$ this gives
  $\phi_1\mid\Theta_2$. For $n\ge3$ use $B_n=\phi_{n-1}B_{n-2}$ and
  $Y^{3^{n-1}}-1=(Y-1)B_nD_{n-2}$. Thus $P_n$ is integral at 3 and
  $P_n\equiv P_{n-2}\pmod{(Y-1)D_{n-2}}$. The two base numerators
  use signs $-,+$ respectively.
* The same-parity sequence converges after $Y=1+T$, since each factor
  of $D_n$ lies in $(3,T)$. Its limit has the required interpolation.
  Conversely, a bounded integral series with those values agrees with
  $P_n$ modulo $D_n$ by distinguished polynomial division and evaluation
  at all its distinct roots. This also proves uniqueness.
* To see the missing linear term, take $a$ coprime to $b$ and choose
  $Ab-Nka=1$. The matrix with rows $(A,a),(Nk,b)$ followed on the right
  by the Fricke matrix $W_N$ sends $\infty$ to $a/b$ and $k/b$ to
  $\infty$. Reversing the path gives $s(a/b)=-w_Ns(k/b)$ for the Fricke
  eigenvalue $w_N$, where $k\equiv-(Na)^{-1}\pmod b$. The sign is fixed
  by $N\equiv1\bmod9$ and $2s(1/9)=16\ne0$, so $-w_N=1$.
  Consequently the coefficient at $j$ equals that at $h-j\bmod 3^n$
  where $4^h\equiv\pm N^{-1}\pmod b$. Summing indices gives
  $2\Theta_n'(1)\equiv h\Theta_n(1)=0\bmod 3^n$.
  Since $P_n(1)=0$ and $B_n(1)=3^{\lfloor n/2\rfloor}$, we obtain
  $P_n'(1)\equiv0\bmod 3^m$. Both limits belong to $T^2\mathbb Z_3[[T]]$.

## Recovering the digits

Take the canonical remainder $R_n=P_n\bmod D_n$ (only the top term
may need subtraction). Write $r_i,d_i$ for the coefficients of $T^i$
in $R_n(1+T),D_n(1+T)$. In $F=R_n+D_nU$ the two forced zeros give
$$
u_0=-r_0/d_0,\qquad u_1=(-r_1-d_1u_0)/d_0,\qquad
[T^2]F\equiv r_2+d_1u_1+d_2u_0\pmod {d_0},\quad d_0=3^m.
$$
An independent check within the calculation retains the unreduced
$P_n$. Its augmentation is zero and $d_1$ is divisible by $d_0$ by
the product rule, so its quadratic moment already gives the answer.

| Signed series | Levels | Raw canonical residues | Corrected residues | Moduli |
|---|---|---|---|---|
| $+$ | 1, 3, 5, 7 | 0, 5, 20, 47 | 2, 2, 20, 47 | 3, 9, 27, 81 |
| $-$ | 2, 4, 6, 8 | 0, 6, 15, 69 | 0, 6, 15, 69 | 3, 9, 27, 81 |

The raw rule fails already at level one. At level three the canonical
triple is $(-18,-126,-634)$, so the correction is $-r_0/3=6\bmod9$.
The raw minus zero modulo three becomes 6 modulo nine. Both signed
series therefore have order exactly two under the stated conventions.

## Replay

From the worktree root, Python 3.9 or later with assertions enabled.

```sh
cd research/cyclotomic/vela
python3 -B symbols.py | diff -u results.txt -
```

[Code](symbols.py) recomputes all 9,840 coefficients at levels 1 through 8,
conductors 9 through 19,683, and checks the exact [archive](theta.json).
Its key is the level in decimal and its list contains coefficients in
ascending powers of $Y$, before any division or sign. Use
`python3 -B symbols.py --save /tmp/e34-replay.json` for a separate copy.
[Output](results.txt) gives the table, forced coefficients and precision.
No floating-point reconstruction or precomputed curve symbols enter.

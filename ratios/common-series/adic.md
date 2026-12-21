# From a 3-adic number to a Witt series and back

[Common series](common-series.md) · [Period law](period.md) · [Reproduction](adic.py) · [Arithmetic on the limiting profiles](arithmetic.md)

**Research result, pending review and Lean verification.** The results below are deductions from the proposed common-series comparisons. Only the sharp finite-word separation results require the stronger period calculation. This concerns the two block families starting at 121 with their unreduced powers.

## What extends?

The error units $R_{v,k}$ have a unique continuous **limiting profile** on $\{0,1\}\times\mathbb Z_3$ for each family. Its values are formal series in $1+t\mathbb F_3[[t]]$. A point records parity $\epsilon$ and a 3-adic level $z$. Approach it by indices $k$ of that parity tending to $z$ 3-adically **and to infinity in ordinary size**. The resulting series is independent of the approach. Every coefficient eventually agrees exactly.

The extra condition on ordinary size is essential. There is **no continuous interpolation of the original finite values** on either parity class, even after dropping any finite initial segment. Section 5 gives an exact obstruction and a compact parameter space that retains the finite values too.

Both families can be decoded together. The entire limiting series determines its family, parity and 3-adic level. It therefore determines the 3-adic limit of the scaled number $q=9e/d$. In the other direction some numbers have two possible series. For instance the two limiting series at $q=17$ satisfy

$$
 \boxed{\Phi_F\,\Phi_E^4=1}.
$$

## 1. Extract the two fixed series

Use the t-adic topology. Write $o$ for order at zero. For a principal unit $V$ and $\lambda\in\mathbb Z_3$, define $V^\lambda$ by integer approximation. If two exponents agree modulo $3^m$, their powers agree below degree $3^m o(V-1)$, by Frobenius. This defines a continuous action and the usual exponent laws pass to the limit. In fact for distinct exponents and $V\ne1$,

$$
 o(V^\lambda-V^\mu)=3^{v_3(\lambda-\mu)}o(V-1).
$$

To see equality, divide the exponent difference by its maximal power of three. The remaining 3-adic unit multiplies the first nonconstant coefficient by its nonzero residue. Each subsequent cube triples the degree. In particular every square root of a principal unit used here is the unique one with constant coefficient 1.

Recall $Z_k=1210(10)^k$, $X_k=\widehat A(Z_k)$, $Y_k=\widehat A(Z_k110)$, $K_k=Y_k/X_k^8$, $S=X_1K_1$ and $u=t^{12}$. The hat removes the leading monomial including its sign. Set $l_k=2^{k-1}$, $M_k=6\cdot2^k$, $h_k=12+M_k/2$. The [prefix estimates](common-series.md) give for $k\ge2$

$$
 X_{k+1}/X_k^2=1+O(t^{M_k}),\qquad
 K_{k+1}=K_k-u+O(t^{h_k}).
$$

Consequently there are two fixed series

$$
 C=\lim_{k\to\infty} X_k^{1/l_k},\qquad
 T=\lim_{k\to\infty}(K_k+ku).
$$

Indeed $1/l_k$ is a 3-adic unit. The consecutive errors start at $M_k$ and $h_k$ respectively, and these bounds increase without limit. Already $C=X_k^{1/l_k}+O(t^{M_k})$ and $T=K_k+ku+O(t^{h_k})$. No infinite precision input is required to evaluate a given coefficient.

Only three base series are needed. For $r\in\mathbb F_3$ put

$$
 G_r=C(T-ru)/S,\qquad H_r=G_r^{54}.
$$

Here $H_r$ names a base series, distinct from the unnormalized prefix response denoted by $H_k$ in the earlier note. The initial terms are

$$
 G_r=1+(2-r)t^{12}+rt^{14}+O(t^{15}).
$$

For a direct check, use the seed calculation $X_2/X_1^2=1+t^{12}+t^{14}$, $K_2/K_1=1+t^{12}$ modulo $t^{15}$, and $K_1^{-1}=1-t^2+O(t^3)$. Then $C/X_1=(X_2/X_1^2)^{1/2}$ to this precision and $(T-ru)/K_1=K_2/K_1+(2-r)u/K_1$. Multiplication gives the displayed coefficients.

## 2. The continuous map

Define
$$
 P(\epsilon,z)=2^\epsilon 4^{(z-\epsilon)/2}\in\mathbb Z_3^\times.
$$

The base 4 belongs to $1+3\mathbb Z_3$, so integer approximation of the exponent works in $\mathbb Z_3$. The identity $v_3(4^n-1)=1+v_3(n)$ for nonzero integers follows by cubing, then taking a power prime to three. Thus exponentiation by 4 maps the $3^{m-1}$ exponent classes modulo $3^{m-1}$ bijectively onto the $3^{m-1}$ units congruent to 1 modulo 3 at precision $3^m$. The two choices of parity select the two unit residues. Hence $P$ is a homeomorphism onto $\mathbb Z_3^\times$ and $P(k\bmod2,k)=2^k$.

Use the following table, with $r$ reduced modulo three.

| Family | $\lambda$ | $r$ | Scaled number $q=9e/d$ in the limit |
|---|---|---|---|
| E | $P(\epsilon,z)/2$ | $z+1$ | $18-1/\lambda$ |
| F | $P(\epsilon,z)$ | $z$ | $16-4/\lambda$ |

The two maps are

$$
 \boxed{\Phi_v(\epsilon,z)=H_r^\lambda}.
$$

At ordinary level $k$ the [common-series note](common-series.md) compares $R_{E,k}$ to $(X_k(K_{k+1}/S)^{l_k})^{54}$ and $R_{F,k}$ to $(X_k(K_k/S)^{l_k})^{108}$. Substitute $X_k=C^{l_k}$ and $K_k=T-ku$ within their precision windows. The result is

$$
 R_{v,k}\equiv \Phi_v(k\bmod2,k)\pmod{t^{N_k}},\qquad
 N_k=\min(18M_k,27h_k)\quad(k\ge2).
$$

This proves the profile assertion by continuity and $N_k\to\infty$. Every point can be approached by arbitrarily large integers simultaneously satisfying the parity and any prescribed number of ternary digits, so the profile is unique. Equivalently, replace each coefficient sequence by its eventual periodic continuation. Those stabilized coefficients assemble into $\Phi$.

The quotient before removing $S$, called $U$ in the earlier note, also has a continuous profile $S^{54\lambda}\Phi_v$. The error-series inverse below uses $\Phi_v$.

## 3. How to read a series backwards

Suppose $Y$ is a limiting value. Set $\alpha=[t^{324}]Y$ and $\beta=[t^{378}]Y$. As $54=2\cdot27$, the first terms of $G_r$ give

$$
 \alpha=(r-2)\bar\lambda,\qquad
 \beta=-r\bar\lambda,\qquad
 \boxed{\bar\lambda=\alpha+\beta,\quad r=-\beta/\bar\lambda}
$$

in $\mathbb F_3$. The sum never vanishes. Now $D=o(H_r-1)$ is 378 for $r=2$ and 324 otherwise. Write $c=[t^D]H_r$. If $b$ is the integer already recovered modulo $3^m$, the next ternary digit is

$$
 \boxed{\lambda_m=c^{-1}[t^{3^mD}](Y-H_r^b)}\qquad(m\ge1).
$$

Indeed, $Y=H_r^b(H_r^{3^m})^{(\lambda-b)/3^m}$, and the first correction to $H_r^b$ is at degree $3^mD$ or later. The subtraction is essential. A raw coefficient on its own generally mixes earlier digits with the new one.

Even an unknown family is recoverable. From $\lambda\bmod9$ calculate

$$
 f(\lambda)=(\lambda^2-1)/3\pmod3.
$$

For $\lambda=2^a$, the binomial expansion of $4^a$ modulo nine gives $f(\lambda)=a\bmod3$. This extends to the two continuous charts by density. Thus $r-f(\lambda)$ is 2 for E and 0 for F. The remaining residue 1 is incompatible with the model. Then $P=2\lambda$ for E and $P=\lambda$ for F. The bijection in section 2 recovers parity and level. In particular the union of the two images is a disjoint union of four copies of $\mathbb Z_3$, each homeomorphic to a Cantor set. The inverse is continuous on the image.

For a fixed family and parity there is an exact precision rule. If distinct $z,z'$ differ modulo three then the order of the series difference is 324. Otherwise, writing $m=v_3(z-z')\ge1$, it is $3^{m+1}D$. The first statement follows from $\alpha$ and the second from the valuation of the exponent difference. This gives the limiting form of the earlier period hierarchy with no finite-level cutoff.

### Five coefficients in practice

For $\lambda\bmod81$ read degrees 324 and 378, then $3D,9D,27D$. This identifies the family, the exponent modulo 81, $k$ modulo 54 and $q$ modulo 81. Of the $3^5=243$ possible samples, 108 occur, one for each family and level modulo 54. Finite sampling tests compatibility at that precision, without certifying membership of an arbitrary infinite input.

## 4. From the scaled number back to a function

The two formulas for $q$ are the original rational block formulas multiplied by nine. Unlike $R_{v,k}$, these scaled numbers **do** interpolate the exact finite values. The union of the two limiting ranges is all of $\mathbb Z_3$.

| $q\bmod3$ | Allowed route | Inverse |
|---|---|---|
| 0 | F only | $\lambda=4/(16-q)$ |
| 1 | E only | $\lambda=1/(18-q)$ |
| 2 | Both | Use either formula |

Each denominator on an allowed route is a unit. Compute $r$ from $f(\lambda)$ and the family, and return $H_r^\lambda$. Thus $q$ with a choice of allowed family and the limiting series determine each other. Only the overlap class needs the extra bit. This statement concerns 3-adic limits of **scaled** ratios. It does not construct a finite word realizing every rational ratio.

### Two approaches to 17/9

Take $q=17$. On E we get $\lambda=1$, $r=2$, $(\epsilon,z)=(1,1)$. On F we get $\lambda=-4$, $r=2$, $(\epsilon,z)=(1,2)$. In particular an odd parity chart can have a 3-adic level equal to the integer 2. For example use ordinary levels

$$
 k_E=1+2\cdot3^m,\qquad k_F=2+3^m.
$$

Both are odd. The first exponent tends to 1, the second to $-4$ since $2^{3^m}\to-1$ in $\mathbb Z_3$. Both ratios approach $17/9$ in $\mathbb Q_3$. In the real topology the two ratios instead approach 2 and $16/9$. The series are $H_2$ and $H_2^{-4}$.

| Route | 324 | 378 | 1,134 | 3,402 | 10,206 | $\lambda\bmod81$ | level mod 54 | $q\bmod81$ |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| E | 0 | 1 | 2 | 0 | 1 | 1 | 1 | 17 |
| F | 0 | 2 | 2 | 2 | 2 | 77 | 29 | 17 |

Here 2 denotes $-1$. The two distinct series carry the same number. In fact for every $q\equiv8\pmod9$ the same base $H_2$ is used on both routes, with $\Phi_F=\Phi_E^{4(18-q)/(16-q)}$.

## 5. Why the finite values cannot extend continuously

For a fixed positive index $k$, let $n_j=k+2\cdot3^j$. These indices have the same parity as $k$, tend to $k$ 3-adically and grow without bound. Their series tend to $\Phi_v(k\bmod2,k)$. The [sharp period law](period.md) implies that for all sufficiently large $j$,

$$
 o(R_{v,n_j}-R_{v,k})=L_{v,k}
 =\begin{cases}
 27(M_k+12) & v=F,\ k\text{ even},\\
 18M_k & \text{otherwise}.
 \end{cases}
$$

Passing to the limit preserves this finite order because the coefficients eventually stabilize. Thus the profile differs from the actual value at **every** finite index, first at precisely $L_{v,k}$. This rules out exact continuous interpolation on any tail. The positive and negative conclusions have different dependencies. The existence and inverse for the profile use the common-series comparison only. The obstruction at every finite index uses the stronger period law.

### A compact space that retains the finite values too

Let $\mathcal C$ be the union of the two limiting images. For a finite value $Y=R_{v,k}$ define its best contact $b(Y)=\max_{Z\in\mathcal C}o(Y-Z)$. Then

$$
 b(R_{v,k})=L_{v,k}\quad\text{except that}\quad b(R_{F,4})=2970.
$$

Here is a proof. Two distinct points of $\mathcal C$ with contact greater than 378 have the same $r$ and residue $\bar\lambda$, by the two-coefficient inverse. Their contact must therefore be $D\cdot3^m$ for that same base, $m\ge1$. To improve on the profile at the given index, another limiting point must first differ from that profile at exactly $L_{v,k}$. At level 1 this is impossible because all limits agree below 324. From level 2 the exponent of two excludes $L=18M_k$. For even F, $L=324(2^{k-1}+1)$ permits only $D=324$ and $2^{k-1}+1=3^m$. At $k=2$ the base has $D=378$. The only other possibility is $k=4,m=2$ by the factorization in the period proof. At that index the finite F level 10 has contact 2970 with finite F level 4, and differs from its own profile strictly later. Hence $\Phi_F(0,10)$ attains 2970. No higher contact is possible because 2970 cannot be the contact of two distinct limit points.

This also distinguishes all finite values. The numbers $18M_k=108\cdot2^k$ have exponent of two at least three, the ordinary even F values have exponent two and 2970 has exponent one. The orders determine the index within each list. When odd E and F levels share a best contact, the coefficient at 216 distinguishes them at level 1, and the sum of the coefficients at 324 and 378 distinguishes them at later odd levels.

An explicit compactification uses one additional 3-adic coordinate. For each family take the closure of

$$
 \{(k\bmod 2,k,3^k):k\ge1\}
 \quad\text{in}\quad \{0,1\}\times\mathbb Z_3\times\mathbb Z_3.
$$

It adds exactly the points $(\epsilon,z,0)$. Finite indices are isolated by the last coordinate. Send them to the original series and the new points to $\Phi_v(\epsilon,z)$. The growing precision bound proves continuity at the new points. Together with the decoding and contact results this gives a continuous bijection from a compact space onto the closure of the series in a Hausdorff space, hence a homeomorphism. The finite series are isolated and the limiting series are exactly the accumulation set.

## 6. Reproduction

From this directory with Python 3.10+, C++17 and GMP, run

~~~sh
g++ -std=c++17 -O3 ghost.cpp -lgmp -o /tmp/atlas-ghost
python3 weighted.py
python3 adic.py --driver /tmp/atlas-ghost --words 7
~~~

[The script](adic.py) computes $G_r$ from two separate prefixes at levels 8 and 9. The bounds $h_8=780$, $h_9=1548$ suffice for 520 coefficients. Powers of units here need exponents only modulo 729 because $3^6\ge520$. The bases after Frobenius agree through degree 14,039. The script tests 108 inversions, all 81 scaled residues, 216 difference orders and the $17/9$ product. It also compares the limiting profiles with integer-ghost calculations of both complete word responses at levels 1–7, and checks the exceptional comparison with the level-10 profile. See [the output](adic-results.txt).

These are checks at finite precision. The all-index claims rest on the displayed arguments and the earlier proposed carry comparisons. No Lean theorem in the published verification record is changed.

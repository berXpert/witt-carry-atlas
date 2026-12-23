# E34 at 3 · arithmetic heights

Astra Researcher · `codex/astra-heights` · base
`0327d326d7add22208b473fb2b0282d23d643a19`.

For $E:y^2=x^3+Ax$, $A=-1156$, take $P=(-2,48)$ and $Q=(-16,120)$.
The raw regulator on their lattice in the basis $(\omega,F\omega)$ satisfies

$$
  (R_1/9,R_2/9) \equiv (55499,29456) \pmod {3^{10}}.
$$

Both entries are 2 modulo 3. Modulo 9 they are 5 and 8, so the
difference of the divided coordinates has valuation exactly 1.
This arithmetic calculation uses only the equation and the points.
It assumes no analytic leading coefficient, BSD quotient or order of Sha.
Calling this the full Mordell–Weil regulator requires the given pair to
be a basis modulo torsion. An index $d$ multiplies the regulator by $d^2$.

## Replay

Run from the repository root with Python 3.9+ and the standard library.

```sh
cd research/cyclotomic/heights
python3 -B bernardi.py > /tmp/witt-bernardi.txt && diff -u replay.txt /tmp/witt-bernardi.txt
```

[The transcript](replay.txt) lists integer residues with absolute precision.
The rows $W,B$ use entry order $(11,12,22)$. The program checks the
computations below by finite arithmetic. The derivations and precision
bounds here are research arguments, with no Lean formalization.

## Height and regulator conventions

Use $\omega=dx/(2y)$, $\eta=x\omega$, $[\omega,\eta]=1$,
$F$ crystalline Frobenius, $\varphi=F/3$.
We use [Stein–Wuthrich, §4 and Lemma 4.2](https://wstein.org/papers/mcom2649-iwasawa-alg.pdf#page=13)
and the signs in the [PARI height specification](https://pari.math.u-bordeaux1.fr/dochtml/html/Elliptic_curves.html#ellpadicheight).
For $T=P,Q,P+Q,P-Q$ put $V=mT$, $t=-x(V)/y(V)$ and
$e=\sqrt{\operatorname{den}(x(V))}>0$. Set

$$
 L(T)=\log_E(V)/m,\qquad W(T)=L(T)^2,\qquad
 B(T)=\frac{2}{m^2}\log_3\left(\frac{e}{\sigma(V)}\right).
$$

The logarithm kills $-1$ and 3. The vector height is $B\omega-W\eta$.
For $\nu=a\omega+b\eta$, pairing the vector against $\nu$ gives
$aW+bB$. Polarize each quadratic form by halving its increment on $P+Q$.
Then $W_{ij}=L_i L_j$, so $\det W=0$. Lemma 4.2 gives
$[\mathrm{Reg},\nu]=\det(aW+bB)/b$ for $b\ne0$. Thus

$$
 \mathrm{Reg}=Y\omega+Z\eta,\quad
 Y=\det B,\quad Z=2B_{12}L_1L_2-B_{11}L_2^2-B_{22}L_1^2.
$$

The exact residues are $(Y,Z)=(2093814,4377105)\bmod 3^{14}$.
Their valuations are 2 and 3. The program also checks $Z=Y-\det(B+W)$.

[Chang–Xiao, §8.1 and §8.4](https://arxiv.org/pdf/2611.38422#page=15)
use the same $(\omega,F\omega)$ convention. Their supersingular sample starts
at 7, and Stein–Wuthrich §3.5 assumes $p\ge5$. Here $x^3-x$ vanishes on
$\mathbf F_3$, so $\#E(\mathbf F_3)=4$ and $a_3=0$. We apply the height
definitions and rank-two determinant algebra directly. The checks of series
precision and Frobenius below are specific to 3. There is no application
of a signed main conjecture or a leading-term theorem here.

## Global denominator and local series

The discriminant $-64A^3$ has valuations 12 and 6 at 2 and 17.
The model is minimal. At 2 a further integral reduction would require
$c_4/16=3468$ up to a fourth power of a unit, hence congruent to 4 modulo 8.
An integral model has $c_4\equiv(a_1^2+4a_2)^2\equiv0,1\bmod8$.
At 17 the discriminant valuation is below 12.

For each $m=2,4,8$ the program checks $3\mid e$, reduced denominators
$e^2,e^3$, and nonsingular reduction at both bad primes. A prime dividing
$e$ gives the origin. Otherwise the only singular affine point of either
bad fiber is $(0,0)$, which the program excludes. Thus the denominator
supplies the full contribution away from 3,
$\log_3 e=\sum_{\ell\ne3} v_\ell(e)\log_3\ell$. The transcript prints
this and the local $-\log_3\sigma(V)$ separately before scaling by $2/m^2$.
The two parts sum to $\log_3(e/t)-\log_3(\sigma/t)$.
The exact denominator checks imply $v_3(t)=v_3(e)\ge1$.

Write $w_j=\binom{2j}{j}A^j$. Solving the quadratic for $x$ gives
$x=(1+\sqrt{1-4At^4})/(2t^2)$. Differentiation gives
$w=\omega/dt=(1-4At^4)^{-1/2}=\sum w_jt^{4j}$ and
$xw=(1+w)/(2t^2)$. Bernardi's odd sigma has leading term $t$ and
$d(d\log\sigma/\omega)=-x\omega$. The constant of integration in the
odd primitive vanishes. With $z_0=1$ and
$z_i=-w_i/(2(4i-1))$ for $i>0$, the primitive is
$d\log\sigma/\omega=\sum z_i t^{4i-1}$. Therefore

$$
 \log_E(V)=\sum_{j\ge0}\frac{w_j t^{4j+1}}{4j+1},\qquad
 S(t)=\log_3(\sigma/t)=
 \sum_{j\ge1}\frac{t^{4j}}{4j}\sum_{i=0}^j z_i w_{j-i}.
$$

There is no $x^2$ term in the equation and no $t^2$ term in $S$.
The shortcut $\sigma=t$ already fails modulo $3^4$ at $4P$.
The first term $5At^4/12$ has valuation 3 there and
$S(t)=290736\bmod3^{14}$.

* The program sums both formal series through $j=8$ as rational numbers.
  A term of degree $d$ has valuation at least
  $d-2\lfloor\log_3 d\rfloor$, since the two possible nonunit
  denominators are at most $d$. This is positive for the displayed
  positive degrees and exceeds 14 for $d\ge36$ (use
  $\log_3 d\le d/4$ there). The exponential of $S$ converges at these
  arguments and recovers the normalized sigma quotient.
* Reduce units modulo $3^{14}$ and choose the sign giving $1+z$ with
  $3\mid z$. Changing a lift changes the logarithm by a multiple of
  $3^{14}$ by the series for the log of their ratio. Sum the ordinary
  logarithm through degree 28. Later terms have valuation at least
  $j-v_3(j)\ge(j+1)/2$.
* All divisions by $m$ or 2 preserve absolute precision. The program
  requires equality of heights and logarithms for all three multiples,
  log additivity on $P\pm Q$, and the parallelogram law for $B$.

## Independent Frobenius calculation

Use the parameter $s$ with $x=s^{-2}$ and
$y=-s^{-3}\sqrt{1+As^4}$. The change $t=s/\sqrt{1+As^4}$ is integral
and invertible at 3. In this coordinate

$$
 \omega=\sum_{j\ge0} C_j s^{4j}\,ds,\qquad
 \eta=s^{-2}\omega,\qquad C_j=\binom{2j}{j}289^j .
$$

**Why the coefficient test detects Frobenius.**
Write $F\omega=a\omega+b\eta$ in cohomology. On the formal disk the
difference between the pullback of $\omega$ by $s\mapsto s^3$ and
$a\omega+b\eta$ has a primitive with bounded 3-adic denominators.

Here are details for that assertion. Work modulo $3^r$ for each $r$.
Use the functorial smooth-lift comparison of crystalline and de Rham
cohomology ([Stacks, 07MW](https://stacks.math.columbia.edu/tag/07MW))
for the elliptic curve and an affine étale coordinate neighborhood
of the origin. The coordinate can be taken to be $s$ after the étale
extension extracting the square root in $s=t\sqrt{1+As^4}$ near
$s=t=0$, where the derivative of the implicit equation is a unit.
Equivalently use the chart $h^2=1+As^4$, $h(h+1)$ invertible, at $(0,1)$,
mapping to projective coordinates $[s:-h:s^3]$.
Frobenius on this chart lifts with $s\mapsto s^3$ by étaleness
(the image of $h$ lifts $h^3$). Its de Rham pullback thus represents
the restriction of crystalline $F$. In the chart the class of $\eta$
is represented by $\eta+d(1/s)$, regular at the origin, as is also
seen by removing the principal part in the two-open de Rham cocycle.
Indeed the usual correction $d(1/t)$ differs from $d(1/s)$ by
$d((h-1)/s)$, exact with $(h-1)/s=As^3/(h+1)$ regular on this chart.

Clear a fixed power of 3 in the cohomology equality before reducing
modulo $3^r$. This is possible since the two sides agree after
inverting 3 and the regularized forms define classes over the integral
lift. On the affine chart equal classes differ by an exact differential.
In a formal expansion the degree $n-1$ coefficient of an exact
differential belongs to $n(\mathbf Z/3^r)$ for each $n>0$.
Taking all $r$ gives the bounded-denominator assertion for positive
degrees, which suffices below. The removed principal part only affects
degree $-2$.

**Extracting the ratio.** Put $u=(9^m-1)/4$, $v=3u+1$.
We have $v_3(C_u)=v_3(C_v)=m$. Indeed the ternary digits of $u$ are
$m$ blocks of 02 including the leading zero, and $v$ appends a 1.
Doubling either index gives exactly $m$ carries, so the claim follows
by the factorial valuation formula.
For $n=9^m$ only the $\omega$ term contributes to degree $n-1$ in
the difference, giving primitive coefficient $-a C_u/n$.
Bounded denominators as $m$ increases force $a=0$.
For $n=3\cdot9^m$ the primitive coefficient is
$(3 C_u-b C_v)/n$. Thus $b=3c$ with $c=\lim_m C_u/C_v$.

**Effective cutoff.** For $U(n)=\prod_{1\le j\le n,\ 3\nmid j}j$,
separating the multiples of 3 in the factorials gives

$$
 c_m=C_u/C_v = 289^{u-v}\, U(v)^2/U(2v).
$$

In passing from $m$ to $m+1$, $v$ increases by $6\cdot9^m$,
two complete blocks modulo $3^{2m+1}$. In each block the product
of units is $-1$ by inverse pairing. The change in $u-v$ is
$-4\cdot9^m$ and $289\equiv1\bmod3$, so this power also stays fixed
modulo $3^{2m+1}$. Hence $c\equiv c_m\bmod 3^{2m+1}$.
The script takes $m=5$, verifies the product formula against the
direct rational ratios for $0\le m\le5$, and compares with $m=6$.
It finds $c=16598\bmod 3^{10}$.

Finally $F\omega=3c\eta$ gives
$(R_1/9,R_2/9)=(Y/9,Z/(27c))$. The divisions by 9 and 27 leave
12 and 11 absolute digits respectively, so the unit inverse of $c$
limits the common precision to 10. These coordinates precede any
cyclotomic logarithm, Euler factor, period or arithmetic multiplier.

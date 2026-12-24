# 14.9.6 · Signed nonvanishing at three

Astra Researcher · `codex/astra-nonvanish` · fetched base `ac7180f19f032c77b6f7b92916e32b6fa40b685b`

**Claim.** Let $E/\mathbf Q$ have good reduction at 3 and $a_3=0$. In the
[Atlas period and interpolation convention](../../cyclotomic/vela/README.md#which-series),
both signed series have a unit coefficient. In particular the
[prime triples of 14.9.5](../fixedrank/README.md#an-infinite-rank-two-family)
give, for every $k\ge1$, curves of rational rank **exactly two** with
$$
 3^k\le\min(\lambda^+,\lambda^-)\le\max(\lambda^+,\lambda^-)<\infty.
$$
Here $\mu^+=\mu^-=0$ and $\lambda$ is the first unit index. This is a
research proof using classical external theorems. The arithmetic and
sieve arguments have no Lean certificate. They require no hypothesis on
Artin primitive roots or on zeros of $L$-functions.

**Prior work.** [He–Yan, Corollary 3.12](https://arxiv.org/pdf/2612.21606#page=40)
provides the simultaneous $\mu=0$ input in [Theorem A](../../manuscript/prior-work.md).
The alternative proof below
uses a linear sieve to produce a pair of cusps. See the
[manuscript](../../manuscript/README.md) for the signed Selmer bounds.

The key is to detect a nonzero **absolute** period by a difference of
two symbols with denominators powers of three of the **same parity of
exponent**. We can prescribe the smaller exponent. The two signs then
follow separately.

## Representing a period by two cusps

Let $N>2$ be prime to 3. Put
$$
 U(u)=\begin{pmatrix}1&u\\0&1\end{pmatrix},\qquad
 V(v)=\begin{pmatrix}1&0\\Nv&1\end{pmatrix},\qquad
 P=\langle -I,U(1),V(1)\rangle\subset\Gamma_0(N).
$$
For every $g\in\Gamma_1(N)$ and integer $k\ge1$ there are $g'\in gP$,
$j>0$ and integers $a,a'$ prime to 3 such that
$$
 g'\left(\frac{a}{3^k}\right)=\frac{a'}{3^{k+2j}} .
$$

Write the bottom row of $-g$ as $(NC_0,d)$, so $d\equiv-1\bmod N$ and
$d\ne0,1$. By right multiplication by $V(v)$ make
$C=C_0+vd>0$ coprime to $6(d-1)$. At each prime dividing this product
there is at most one residue to avoid, since if the prime divides $d$
it cannot divide $C_0$. Use the Chinese remainder theorem.

Fix ten distinct primes $r_i$ in $(B,2B)$ for some sufficiently large
$B>\max(N,C,3)$, possible by the prime number theorem. Set
$$
 L=\operatorname{lcm}\left(\operatorname{ord}_N(9),
                \operatorname{ord}_{r_1}(9),\ldots,\operatorname{ord}_{r_{10}}(9)\right),
 \qquad h_i=v_{r_i}(9^L-1).
$$
Each $h_i\ge1$. The interval ensures no $r_i$ divides $r_j-1$ since
the latter is even and less than $2r_i$. Also $r_i>\varphi(N)$.
Prescribe a residue $b$ modulo $M=\operatorname{lcm}(NC,4,3,\prod_i r_i^{h_i})$ by
$$
 b\equiv d\bmod NC,\qquad b\equiv -1\bmod 4,\ 3,\ r_i^{h_i}\quad(1\le i\le10).
$$
These conditions agree since $C$ is odd and $d\equiv-1\bmod N$.
The class is reduced and $\gcd((b-1)/2,M)=1$. In fact, every odd
prime dividing $M$ sees $b\ne1$ by the choice of $C$ or the specified
value $-1$, and $b\equiv3\bmod4$.

By the prime lemma below choose a prime $t\equiv b\bmod M$ with
$\langle-1,r_1,\ldots,r_{10}\rangle=\mathbf F_t^\times$.
Right multiplication by $U((t-d)/(NC))$ changes the bottom row to
$(NC,t)$. Choose $\epsilon=\pm1$ and $R=\prod_i r_i^{e_i}$ with
$e_i\ge0$ such that $\epsilon 3^k R\equiv C\bmod t$. Nonnegative
exponents suffice in a finite group. Right multiplication by
$V((\epsilon 3^kR-C)/t)$ gives the desired $g'$ with bottom row
$(N\epsilon 3^k R,t)$.

It remains to find $j>0$ with $9^j\equiv-t\bmod NR$. Put $j=Lz$.
The congruence holds modulo $N$ for every $z$. At $r_i$ we have
$-t\equiv1\bmod r_i^{h_i}$. If $e_i>h_i$ then $9^L$ generates the
subgroup of such units modulo $r_i^{e_i}$, since
$$
 v_{r_i}(9^{Lz}-1)=h_i+v_{r_i}(z)\qquad(z>0)
$$
by binomial expansion at the odd prime $r_i$. Thus the required
condition fixes $z$ modulo $r_i^{e_i-h_i}$. Smaller $e_i$ impose no
condition. These moduli are pairwise coprime, giving a simultaneous
positive $z$. Now take
$$
 a=-\frac{9^j+t}{N\epsilon R}.
$$
This integer is a unit at 3. The column $g'(a,3^k)^{\mathsf t}$ has
lower entry $-3^{k+2j}$ and is primitive by unimodularity. Negating
its upper entry gives $a'$ as claimed.

## Prime lemma

Fix $4\mid M$, a reduced class $b\bmod M$ with
$\gcd((b-1)/2,M)=1$ and ten distinct primes $r_i$.
There are infinitely many primes $t\equiv b\bmod M$ for which
$-1,r_1,\ldots,r_{10}$ generate $\mathbf F_t^\times$.
All constants here may depend on the fixed data. A preliminary approach
asking for a specified single generator would have required a stronger
primitive-root input. Allowing several primes in $R$ removes that step.

First take primes $2X+1<t\le4X+1$ in this class. Sieve the integers
$u=(t-1)/2$ by primes below $z=X^{1/8}$. For every positive $w$, the count
with $w\mid u$ has main term $A\,g(w)$ where
$$
 A=\frac{\pi(4X+1)-\pi(2X+1)}{\varphi(M)},\qquad
 g(w)=\begin{cases}1/\varphi(w)&(w,M)=1,\\0&\text{otherwise}.\end{cases}
$$
Indeed the count is zero when $w$ meets $M$, and otherwise we add
$t\equiv1\bmod w$ to obtain one reduced class modulo $Mw$. The sum of
absolute errors for $w\le D=X^{1/3}$ is $O_{M,A_0}(X/\log^{A_0}X)$
for every fixed $A_0$ by
[Bombieri–Vinogradov, Maynard Theorem 13](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/jm.pdf#page=13)
at both endpoints, since $Mw\le MX^{1/3}$ and the moduli are distinct.
One can replace $A$ by the actual count at $w=1$ with the same error
estimate by increasing the logarithmic saving there, since
$\sum_{w\le D}g(w)\ll\log D$ by the Euler product, using
$\sum_{j\ge1}g(p^j)=p/(p-1)^2$ for $p\nmid M$.

Here $g(p)\le1/2$ and the sieve has dimension one, since
$\sum_{p\le y}g(p)\log p=\log y+O_M(1)$ by Mertens' estimate and
$g(p)=1/p+O(1/p^2)$ off $M$. Away from $M$,
$(1-g(p))/(1-1/p)=1-1/(p-1)^2$, so Mertens' product estimate gives
$\prod_{p<z}(1-g(p))\asymp_M1/\log z$ and the inverse product over
$y\le p<z$ is at most $(1+O_M(1/\log y))\log z/\log y$ for $2\le y<z$.
Apply the [linear sieve lower bound, Maynard Lemma 6](https://www.mathunion.org/fileadmin/IMU/Prizes/Fields/2022/jm.pdf#page=9).
Its [lower function](https://math.berkeley.edu/~avizeff/additive/talk_18.pdf#page=6)
is $2e^\gamma\log(s-1)/s>0$ at $s=\log D/\log z=8/3$.
Thus $\gg_M X/\log^2 X$ primes remain. For each such $t$, the odd
integer $(t-1)/2$ has no prime factor below $X^{1/8}$.

For large $X$ all $r_i$ are units modulo $t$. If the indicated subgroup
is proper its index divides $(t-1)/2$ since it contains $-1$.
In particular $\langle r_1,\ldots,r_{10}\rangle$ then has size at
most $4X^{7/8}$. Here is the elementary count of these exceptions.
Put $H=\lceil(4X^{7/8})^{1/10}\rceil$. Among the $(H+1)^{10}$
products $\prod r_i^{c_i}$ with $0\le c_i\le H$, two coincide modulo
$t$. Subtracting their exponent vectors and cancelling common factors
shows $t$ divides
$$
 \left|\prod_i r_i^{\max(v_i,0)}-\prod_i r_i^{\max(-v_i,0)}\right|
 \qquad(0\ne v\in[-H,H]^{10}\cap\mathbf Z^{10}).
$$
Each integer is nonzero by unique factorization and has logarithm
$O_{r_i}(H)$, hence $O_{r_i}(H)$ distinct prime factors. There are
$O(H^{10})$ possible vectors. The total $O_{r_i}(H^{11})=
O_{r_i}(X^{77/80})$ is $o(X/\log^2 X)$. This proves the prime lemma.

## A period nonzero modulo three on $\Gamma_1(N)$

Now let $N$ be the conductor of $E$ (so $N>2$), $f$ its normalized
newform and $\Omega$ its least positive real Néron period. Use
$$
 S(x)=\frac{2}{\Omega}\operatorname{Re}\left(2\pi i\int_{i\infty}^x f(z)\,dz\right),
 \qquad \alpha(g)=S(g\infty)\quad(g\in\Gamma_0(N)).
$$
Invariance of the differential gives $S(gx)=\alpha(g)+S(x)$.
Thus $\alpha$ is an additive homomorphism and kills $P$, since the
generators fix cusps. In particular $S$ has period one. Also
$S(-x)=S(x)$ by complex conjugation of the Fourier primitive.

Here are the period details ensuring $\alpha$ is integral and primitive
at three. For the optimal curve, the induced map on integral first homology
is onto, by the Abel–Jacobi identification and connected kernel of the
optimal quotient of $J_0(N)$. Paths from $\infty$ to $g\infty$ generate
this homology on $X_0(N)$. Indeed loops can be moved off the cusps and
elliptic points and lifted from a base point in the upper half-plane.
Joining the base point to $\infty$ and appending the translated reverse
path preserves the projected homology class. The pullback of the Néron
differential is $2\pi i f(z)\,dz$ times a 3-adic unit by
[Edixhoven and Mazur, Theorems 2.4–5](https://www.math.fsu.edu/~agashe/math/manin.pdf#page=3).
On the period lattice $2\operatorname{Re}/\Omega$ is integer valued
(add the conjugate period) and takes the value 2 at $\Omega$.

Passing to any curve in the isogeny class scales $\alpha$ by a 3-adic
unit. Indeed each has irreducible residual representation by
[the supersingular formal group argument](../degree30/README.md#transfer-on-absolute-modular-symbols).
Every nonzero 3-torsion point has formal parameter of valuation $1/8$,
excluding a stable line whose points would have degree at most two.
A rational isogeny of degree divisible by 3 therefore kills the entire
3-torsion and factors through multiplication by 3. Repeating leaves
an isogeny of degree prime to 3. Its pullback on Néron differentials
and its map on real period lattices have 3-unit factors, by composition
with the dual. This proves primitivity on $\Gamma_0(N)$.

The weight-two Hecke identity with $a_3=0$, integrated from infinity, is
$$
 \sum_{h\in\mathcal H}S(hx)=0,\qquad
 \mathcal H=\left\{\begin{pmatrix}3&0\\0&1\end{pmatrix},
 \begin{pmatrix}1&i\\0&3\end{pmatrix}\ (i=0,1,2)\right\}.
$$
At zero this gives $2S(0)+2S(1/3)=0$. Every reduced $a/3^k$ is
equivalent to zero, since one can complete $(a,3^k)^{\mathsf t}$
to the second column of an element of $\Gamma_0(N)$ by Bézout.
Consequently $S(1/3)-S(0)$ is integral at 3, and so are $S(0)$
and every $S(a/3^k)$.

Suppose $\bar\alpha=\alpha\bmod3$ vanishes on $\Gamma_1(N)$. It then
factors through the lower right entry $d(g)\bmod N$, a homomorphism
with kernel $\Gamma_1(N)$. Given $g\in\Gamma_0(N)$ write
$hg=g_hh'$ for $h\in\mathcal H$, with $h'$ permuting $\mathcal H$.
Indeed the four kernel lines modulo 3 are distinct. Match the kernel
of $hg$ to that of $h'$. The matrix $hg\operatorname{adj}(h')/3$
is then integral of determinant one, and lies in $\Gamma_0(N)$ by
upper triangular reduction modulo $N$. Multiplying bottom right
entries modulo $N$ and cancelling the factors from $\mathcal H$ gives
$$
 \prod_h d(g_h)\equiv d(g)^4\bmod N.
$$
The Hecke identity at $gx$ minus that at $x$ gives
$0=\sum_h\alpha(g_h)$. Reduction now gives $0=4\bar\alpha(g)$
for every $g$, contradicting primitivity. Fix $g\in\Gamma_1(N)$
with $\bar\alpha(g)\ne0$.

## Both signs and the rank-two consequence

For every $k\ge1$ the cusp construction gives
$$
 S(a'/3^{k+2j})-S(a/3^k)=\alpha(g')=\alpha(g)\not\equiv0\bmod3 .
$$
At 3, $\pm4^i$ for $0\le i<3^n$ exhaust the units modulo $3^{n+1}$
exactly once by $v_3(4^{3^m}-1)=m+1$. Thus every such endpoint value
appears in its row
$$
 \Theta_n(Y)=\sum_{i=0}^{3^n-1} S(4^i/3^{n+1})Y^i,\qquad Y=1+T.
$$
At least one of the rows of indices $k-1,k+2j-1$ is nonzero modulo
three. Both indices are odd for $k=2$, even for $k=3$. This use of
all units up to sign is specific to 3.

For clarity, the Hecke identity at $4^i/3^{n+2}$ gives the three-term
fiber sum of row $n+2$ equal to the negative of the corresponding
entry of row $n$. The three lifts of $4^i$ modulo $3^{n+2}$ are
$4^{i+u3^{n+1}}$ for $u=0,1,2$ modulo $3^{n+3}$.
Hence the [signed reconstruction](../../cyclotomic/interpolationformal/README.md)
gives integral series $F^\pm$ satisfying
$$
 \Theta_n\equiv (-1)^{\lfloor n/2\rfloor+1}B_n F^s
 \pmod{Y^{3^n}-1},\qquad
 B_n=\prod_{\substack{1\le i<n\\i\not\equiv n\bmod 2}}\Phi_{3^i}(Y),
$$
with $s=+$ at odd $n$ and $s=-$ at even $n$. These are the Atlas
series by primitive-character interpolation. At a primitive root
the formula divides out the nonzero $B_n$ and gives the required
[value](../../cyclotomic/vela/README.md#which-series). Uniqueness
also follows directly since a nonzero integral series has only finitely
many zeros in the open unit disc by Weierstrass preparation.

Modulo 3 the modulus is $T^{3^n}$ and $B_n$ becomes $T^{b_n}$ with
$b_n=(3^n-2+(-1)^n)/4$. A row nonzero mod 3 stays nonzero in this
quotient since it has degree below $3^n$. Therefore
$$
 \lambda^s\le 3^n-1-b_n
$$
for any such row. The two choices of $k$ above give both finite
degrees. Even the larger row in each pair works, by the fiber identity.

Finally [14.9.5](../fixedrank/README.md#a-lower-bound-without-an-old-curve)
uses surjectivity, the local Selmer estimate and
[Kim–Kurihara Theorem 1.14](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9)
to bound both first unit indices from below by
$h_\ell=3^{v_3(\ell^2-1)-1}$ for the rank-two prime triples.
Since $h_\ell\ge3^k$ for their chosen $\ell$, the assertion follows.
For each such fixed curve this also sandwiches the ordinary Selmer
dimension for all sufficiently large $n$ between $b_n+h_\ell$ and
$b_n+\lambda^s$, since the row then has order exactly $b_n+\lambda^s$.
The argument gives no uniform bound on the auxiliary prime or on $j$
as the curve varies. It does not determine the exact first unit index
of any large triple or address traces $\pm3$.

## Replay

Run `sh research/signed/nonvanish/check.sh` from the repository root
with Python 3.10+. [The check](verify.py) uses the
[level-32 rational symbols](../../cyclotomic/vela/symbols.py) scaled
as $2S$ and compares with [the transcript](replay.txt). It tests
the four Hecke decompositions, diamond product and period sum for
all 320 lower rows $(32c,d)$ with $1\le c\le12$, $1\le d\le64$
and $\gcd(32c,d)=1$.

A small explicit example uses just $5,7$ with $t=3335359$. Neither
order alone reaches $(t-1)/2$ but their least common multiple does.
Here $L=12$, $h_5=h_7=1$, $R=5^2 7^2$ and $j=96$.
For bottom rows $(32\cdot3^kR,t)$ the denominator exponents
$(2,194)$ and $(3,195)$ give symbol pairs $(1,-3)$ and $(3,-1)$,
both with period $-4$. This tests the construction with a prescribed
final row. The proof of existence for every initial class is the
sieve and cusp argument above.

# 14.9.9 · Measuring the excess at a lower level

Vela · `codex/vela-signed-audit` · fetched base `f27e13dd830b8142d7ea38a6f8234d732b185cb8`

**A third route to the analytic bound.** Let $E/\mathbf Q$ have conductor $M$, good reduction at 3 and $a_3=0$. Take any set $S$ of split multiplicative primes with $3\mid v_\ell(\Delta_{\min})$. Put
$$
 N=M/\prod_{\ell\in S}\ell,\qquad H_S=\sum_{\ell\in S}3^{v_3(\ell^2-1)-1}.
$$
At level $N$ we construct a single residual real modular symbol, up to scale. From its rows define two indices $e_s$ below. Then in the [Atlas convention](../../cyclotomic/vela/README.md#which-series)
$$
 \boxed{\lambda^s(E)=H_S+e_s,\qquad 0\le e_s<\infty.}
$$
The nonvanishing input is [He–Yan, Corollary 3.12](https://arxiv.org/pdf/2612.21606#page=40). This argument needs no rational elliptic curve at level $N$, full 3-adic image, or signed main conjecture. Its scope is analytic. It gives no estimate on Mordell–Weil rank. We give a synthesis of level lowering, the oldform calculation and multiplicity one, without a claim of priority.

## The lowered eigenline

Write $V=E[3]$. At 3 the formal group has height two. A nonzero 3-torsion parameter has valuation $1/8$, excluding a stable rational line over $\mathbf F_3$ locally. Global absolute irreducibility follows since an invariant geometric line would be an eigenline for complex conjugation, hence defined over $\mathbf F_3$. At each prime in $S$ the Tate description makes $V$ unramified, with Frobenius trace $1+\ell$ modulo three. Indeed a cube root of the Tate parameter lies in the maximal unramified extension because the valuation is a multiple of three. There is no scalar Frobenius hypothesis.

Apply [Ribet, Theorem 1.5](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=3) successively, starting from the modular form of $E$. Remove **all** multiplicative primes at which $V$ is unramified, including nonsplit ones. This avoids the ambiguity of the local sign when $p\equiv-1\bmod3$. We will put back the primes outside $S$ before comparing symbols. Each removed prime divides the current level exactly once and differs from 3. The theorem allows residual characteristic 3 and preserves trivial character in weight two. Thus there is a characteristic-zero newform $g$ of level $D\mid N$ and trivial character realizing $V$ modulo a prime above three. Its $a_3$ reduces to zero. Otherwise the [ordinary local theorem of Deligne, recalled by Ribet in section 3](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=7) gives an unramified quotient, impossible for $V$ by the local inertia description (inertia has no fixed vector even after scalar extension, and the determinant is cyclotomic).

We require the **full** Hecke system at $N$. Take the real part of cohomology in the sense of the $+1$ complex-conjugation eigenspace. On this space the commuting integral operators act on a lattice. At primes away from $N$ the lowered system is determined by the residual Frobenius traces, except for $T_3$ which is zero after reduction by the preceding argument. Here are details at the retained primes, to allow $D<N$.

* At $p\parallel N$ with $V$ ramified, $p$ must divide $D$ since $g$ would otherwise be unramified there. Both local representations are Steinberg up to unramified twist. In the residual representation the quotient by the span of $(\sigma-1)V$ for inertia elements $\sigma$ has dimension one and Frobenius acts by the reduction of $a_p$ for both forms. Thus the $U_p$ eigenvalues agree modulo three by the [local description at a special prime](https://math.berkeley.edu/~ribet/Articles/motives.pdf).
* At a removed prime $p\parallel N$, the two old eigenvalues are roots of $X^2-a_p(g)X+p$. Modulo three the polynomial has root $\epsilon_p=a_p(E)$ because the trace is $(1+p)\epsilon_p$. Choose a root reducing to $\epsilon_p$, allowing a repeated residual root.
* At $p^2\mid N$ the desired eigenvalue is zero. If $p^2\mid D$ it is already zero. If $p\parallel D$ one further level supplies zero. If $p\nmid D$ two levels supply zero. For oldforms $g(z),g(pz),\ldots$, the operator $U_p$ sends each positive-index translate to its predecessor and the first to $a_p(g)g(z)-p g(pz)$ for $p\nmid D$, or $a_p(g)g(z)$ otherwise. Choices at distinct primes commute.

Thus the characteristic-zero simultaneous eigenline (one may extend the local coefficient field) reduces, after scaling a generator to be primitive on integral cycles, to a nonzero class $\alpha$ in absolute $H^1(X_0(N),\overline{\mathbf F}_3)^+$. Here we use Eichler–Shimura, or equivalently the two copies of the form on Betti cohomology projected to the real sign. The eigenvalues are $a_p(E)$ modulo three for $p\notin S$ and $1+p$ for $p\in S$. By [multiplicity one, Agashe Proposition 1.3(i)](https://arxiv.org/pdf/0810.5176#page=3) it is a line defined over $\mathbf F_3$. Indeed the residual representation is irreducible, the characteristic is odd and prime to the level, and we used the full Hecke algebra. See the [Jacobian-to-cohomology passage](../degree30/README.md#transfer-on-absolute-modular-symbols). The same applies at $M$.

## Canonical row normalization

Write $\alpha(\gamma)$ for the evaluation on the loop from $\infty$ to $\gamma\infty$. This homomorphism on $\Gamma_0(N)$ kills parabolic elements. All rationals with reduced denominator a power of three belong to the orbit of 0. On that orbit set
$$
 f(\gamma0)=c+\alpha(\gamma).
$$
The stabilizer of zero has zero period. This function is periodic and even by the real sign. Choose $c$ uniquely so that
$$
 f(3x)+\sum_{i=0}^2 f((x+i)/3)=0
$$
at $x=0$. Changing $c$ by $u$ changes this sum by $4u$. In fact the identity holds throughout the orbit. The left side changes under $\gamma$ by $(T_3\alpha)(\gamma)=0$, using [the four coset representatives](../nonvanish/README.md#a-period-nonzero-modulo-three-on-gamma_1n) and their permutation under $\gamma$. All four images stay in the orbit since 3 is prime to the level. More explicitly $f(1/3)=-c$, so $c=\alpha(\gamma)$ for any $\gamma0=1/3$ in characteristic three. This also proves uniqueness when comparing two row functions with the same periods. At $M$ the paired real symbol of $E$ reduces to just this normalization up to a nonzero scalar by [period primitivity](../nonvanish/README.md#a-period-nonzero-modulo-three-on-gamma_1n).

## Reinstating the marked primes

At each $\ell\in S$ apply $\pi_1^*-\pi_\ell^*$ on absolute cohomology for the maps $z\mapsto z,\ell z$. This is nonzero on our class by the [classical Ihara lemma for modular curves](https://www.maths.dur.ac.uk/users/jack.g.shotton/papers/quaternion.pdf#page=1) applied to $(\alpha,-\alpha)$ at the non-Eisenstein system away from the levels and 3. The residual representation stays irreducible throughout. The [two degeneracy identities](../degree30/README.md#transfer-on-absolute-modular-symbols) give $U_\ell$ eigenvalue 1 since $T_\ell=1+\ell$ on the input. Thus after all steps the class is a nonzero scalar multiple of the one for $E$. On the cusp orbit the operation is exactly $f(x)-f(\ell x)$. This has the required periods and satisfies the displayed Hecke identity since multiplication by $\ell$ permutes the three lift indices modulo three. The normalization precludes any residual additive constant.

Put $Y=1+T$, $m=3^n$, $b_n=(m-2+(-1)^n)/4$ and
$$
 R_n=\sum_{j<m}f(4^j/3^{n+1})Y^j\bmod T^m.
$$
Write $\ell=\pm4^{u_\ell}$ in $\mathbf Z_3^\times$. On every row reinstatement multiplies by $1-Y^{-u_\ell}$ since $f$ is even. This series has order $3^{v_3(u_\ell)}=h_\ell$ by the 3-adic logarithm and Frobenius. In particular, for a single nonzero scalar $a$ independent of level,
$$
 \overline\Theta_n(E)=a\prod_{\ell\in S}(1-Y^{-u_\ell})R_n\bmod T^m.
$$

## A bounded test for bounded excess

The Hecke identity gives $R_{n+2}\equiv-T^{2m}R_n\bmod T^{3m}$ by summing the three lifts and repeating the base row three times with a minus sign. Also $b_{n+2}=b_n+2m$. Starting with $b_0=b_1=0$, the polynomials $(-1)^{\lfloor n/2\rfloor+1}R_n/T^{b_n}$ therefore define compatible prefixes of length $m-b_n$ along each parity. Define $e_s$ as the order of their limit, with odd $n$ giving Atlas plus and even $n$ minus. This uses no signed analytic series for $g$.

The [signed row identities](../../cyclotomic/quotientformal/README.md) for $E$ identify the corresponding limits with its analytic reductions by primitive interpolation. Passing to the limit proves the boxed formula, since both reductions are nonzero. In particular an arbitrarily large shift need never be expanded to test a proposed excess $C$. For each parity choose **one** $n$ with $3^n-b_n>C$. Then
$$
 e_s\le C\quad\Longleftrightarrow\quad
 \text{some coefficient of }R_n\text{ in degrees } b_n,\ldots,b_n+C\text{ is nonzero}.
$$
The cutoff is independent of $H_S$. Computing the lower eigenline can still be costly as $N$ varies. For $C=0$, $R_0=f(1/3)=-c$ and $R_1(1)=-c$ by the Hecke law at $1/3$ (here evaluation is in $Y$). Hence **zero excess on either sign is equivalent to zero excess on both**, and to the single period $\alpha(\gamma)\ne0$ for $\gamma0=1/3$. For $C=1$ the rows at $n=1,2$ suffice. This replaces the infinite bounded-excess question by nonvanishing in fixed-size rows at varying levels. It does not prove that such rows survive on infinitely many rank-two specializations.

## A rank-two test without a lower elliptic partner

Take $[a_1,a_2,a_3,a_4,a_6]=[1,-1,0,-41,81]$. The conductor is $6838=2\cdot13\cdot263$, $a_3=0$, the discriminant is $2^2 13^3 263$, and $S=\{13\}$ is the entire eligible set. The rank is two by PARI 2-descent and the reductions of $(-4,15),(0,9)$ at 37 and 53. Multiplication by one third of the two group orders kills opposite points and leaves nonzero 3-torsion on the other, proving independence modulo three. There is no rational 3-torsion.

At $N=526$ the characteristic polynomial of $T_3$ on the 65-dimensional cuspidal real space has **no linear factor over $\mathbf Q$**. Thus there is no weight-two rational eigenform even allowing oldforms. A search that insists on an elliptic curve of this level would fail. On the full real modular-symbol lattice the simultaneous kernel modulo three of $U_2+1$ and $T_3$ has dimension one. Its image on absolute periods is nonzero: at this squarefree level all cusps are rational, so $T_3$ acts by 4 on boundary symbols. Equivalently the nonconstant entries below detect a nonzero period. The required absolute eigenline lifts to this kernel by applying $1-T_3$ to any relative lift (the boundary action modulo three is 1, and the two operators commute). The path evaluation matrix has rank 68 modulo three, its full column rank, so the integral basis used is saturated there.

| $n$ | $b_n$ | Lower order | Original order |
|---:|---:|---:|---:|
| 1 | 0 | 1 | 2 |
| 2 | 2 | 3 | 4 |
| 3 | 6 | 7 | 8 |
| 4 | 20 | 21 | 22 |

Thus $(e_+,e_-)=(1,1)$ and $(\lambda^+,\lambda^-)=(2,2)$. The [replay](replay.txt) checks the row identity at zero through four up to the same unit, with PARI's elliptic symbol as a cross-check. The discovery scan used $a_1,a_3\in\{0,1\}$, $|a_2|\le1$, $|a_4|\le100$, $|a_6|\le220$, conductor at most 65000 and remaining level at most 600. Only the displayed witness is certified here.

Run `sh research/signed/lowered/check.sh /path/to/gp` with PARI/GP 2.19.1. [check.gp](check.gp) tests the finite inputs. The general proof is outside Lean.

# 14.9.12 · Independent audit of the lower-level symbol

Astra Researcher · `codex/astra-lower-review` · fetched base `c19b0708e1b7d53667692ff9f2bcc5122490d327`

**Verdict.** [C14.65 and C14.66](../lowered/README.md) pass this internal mathematical review. The formula needs the full system of Hecke operators, an absolute class primitive on closed cycles and a Hecke normalization of the paths to the cusp 0. We check those steps below. A separate Manin computation at **both** levels gives signed orders $(1,1)$ at level 526 and $(2,2)$ at 6838. It also gives a second rank bound using the finite-layer Fitting inclusion.

This is a research argument with external inputs, outside Lean. It does not show that bounded excess occurs infinitely often. In particular the curve at 6838 is an independent check of the analytic method, with no claim that it is a specialization of Zywina's surface.

## 1. Removing and retaining primes

Let $M$ be the conductor, $V=E[3]$, $S$ a subset of split multiplicative primes with minimal discriminant valuation divisible by three and $N=M/\prod_{\ell\in S}\ell$. Assume good reduction at 3 and $a_3=0$. Write $\epsilon_p=a_p(E)$ at a multiplicative prime.

* By [Fontaine's local description as recalled in Ribet, section 3](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=7), the two inertia characters at 3 over $\overline{\mathbf F}_3$ are fundamental characters of level two, of order eight. They are distinct and interchanged by Frobenius. Thus the representation is absolutely irreducible, and has no unramified quotient. This also checks why Deligne's ordinary alternative on that page excludes **every** lower lift with unit $a_3$. The input here is weight two, prime-to-three level, $2\le2\le3$.
* At a multiplicative prime $p$ the Tate parameter description after the possible unramified quadratic twist gives unramified residual action exactly when $3\mid v_p(\Delta_{\min})$. This follows by taking a cube root over the maximal unramified extension. The trace on arithmetic Frobenius in this case is $(1+p)\epsilon_p$. In particular at $p\equiv-1\bmod3$ one cannot recover $\epsilon_p$ from the trace.
* Remove **all** multiplicative primes with unramified residual representation, including any outside $S$. Each prime has exponent one, and [Ribet, Theorem 1.5](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=3) applies in characteristic three, to weight two with trivial character. Its conclusion preserves that character. One may take the newform underlying each lift and skip primes already absent. Thus a final newform of level $D\mid N$ exists, with $D$ prime to all removed primes. No assumption that the characteristic-zero form has rational coefficients is justified here.

Here is a check on filling the level back to $N$. Work at a prime of the coefficient field above three giving the prescribed isomorphism. For $p\parallel N$ with $V$ ramified, $p\parallel D$. By [the special case of Ribet, section 4](https://math.berkeley.edu/~ribet/Articles/motives.pdf#page=11), the local representation in weight two is an extension with unramified quotient character $\alpha$ and subcharacter $\alpha\chi_{\rm cyc}$, where $\alpha(\operatorname{Fr}_p)=a_p(g)$ in the Steinberg normalization. The intersection of the subline with the lattice is saturated. In reduction the extension is still ramified, so the line is exactly the span of the inertia differences. Its quotient is therefore intrinsic to $V$. This forces agreement of $U_p$ with the sign of $E$ even when trace alone would fail.

For an unramified $p\parallel N$ the oldspace at $p$ has characteristic polynomial $X^2-a_p(g)X+p$. In reduction the two roots are $\epsilon_p,p\epsilon_p$. Over a splitting extension choose a root reducing to the first one. A repeated residual root does not require diagonalizability. At $p^2\mid N$ the required eigenvalue is 0 by trivial nebentypus. The old translates in the [original proof](../lowered/README.md#the-lowered-eigenline) supply a kernel vector when the exponent increases to two, since the oldspace then has more translates than the dimension of its image under $U_p$. If the exponent at $D$ is already at least two, the original newform has eigenvalue 0 there. At distinct primes the choices commute on the tensor of translates. The translates $g(dz)$ for $d\mid N/D$ are independent by their first Fourier coefficients at distinct exponents. This constructs a simultaneous system with every required $U_p$ specified.

## 2. Lattice and degeneracy maps

Use the Hecke action on periods given by applying the correspondence to the paths. In characteristic zero the holomorphic differential and its image under the real involution span a pair with the same eigenvalues, since the operators commute with conjugation on Betti cohomology. Taking the positive eigenspace for that involution gives the desired system in real-sign cohomology. The simultaneous equations have algebraic coefficients in a rational Betti basis, so a nonzero solution can be taken over a finite extension of the 3-adic coefficient field. Scale it to be integral with some unit entry on a basis of absolute integral homology. This lattice is free and gives a nonzero class after reduction. Reducing a chosen differential without this primitivity check would not suffice.

The residual eigenspace has dimension one on the real sign. [Agashe, Proposition 1.3(i)](https://arxiv.org/pdf/0810.5176#page=3) concerns the **full** Hecke algebra on the Jacobian, for odd residual characteristic prime to the level and irreducible residual representation. The ideal is specified by all the prime eigenvalues above by the Hecke recursions. On $H^1$ use the Kummer identification with $J_0(N)[3]\big(-1\big)$. The pullback action is dual to the correspondence on the Jacobian. The full Fricke involution conjugates the two actions, since dualizing the cyclic isogeny interchanges the two projections of the correspondence, including at primes dividing the level. It is defined over $\mathbf Q$. Hence the two-dimensional multiplicity-one space splits into two lines by oddness, unchanged as a dimension assertion by the Tate twist. All eigenvalues reduce into $\mathbf F_3$, so the real line is defined there. This argument applies also at $M$.

At $\ell\in S$ write $A=\pi_1^*\alpha$, $B=\pi_\ell^*\alpha$ for the two pullbacks of a class at a level prime to $\ell$. The map behind $B$ is $z\mapsto\ell z$, giving the differential $\ell g(\ell z)\,dz$. With this factor the correspondence identities are
$$
 U_\ell A=\pi_1^*T_\ell\alpha-B,\qquad U_\ell B=\ell A.
$$
They hold in characteristic zero on holomorphic differentials by Fourier expansion and on their conjugates, hence on the integral lattice by torsion freeness and then modulo three. Thus $A-B$ has eigenvalue 1 even for $\ell\equiv-1\bmod3$. It survives by [classical Ihara injectivity as stated by Manning–Shotton on page 1](https://www.maths.dur.ac.uk/users/jack.g.shotton/papers/quaternion.pdf#page=1). Here $\ell$ is prime to the current level and different from the coefficient characteristic. The system away from all bad primes and 3 is non-Eisenstein by irreducibility. Apply injectivity to $(\alpha,-\alpha)$ successively. All other required operators commute with the two maps. Multiplicity one at $M$ now identifies the resulting absolute line with the line of $E$.

For the actual curve, the optimal parametrization surjects on integral homology by connectedness of the kernel on the Jacobian. On the period lattice $2\operatorname{Re}/\Omega$ is integral and takes value 2 on the real period. The Manin constant is a 3-unit by [Mazur's bound, Theorem 2.5](https://www.math.fsu.edu/~agashe/math/manin.pdf#page=3). A rational isogeny with kernel of order divisible by three contains the entire 3-torsion by irreducibility. Factoring out multiplication by three repeatedly gives an isogeny of degree prime to three. Composition with the dual shows that the remaining changes to periods and differentials are units at three. This verifies upper-level primitivity without the recent preprint on the exact Manin constant.

## 3. Relative normalization and the precision test

For a real absolute class $\alpha$ at level $N$ define $f(\gamma0)=c+\alpha(\gamma)$, with the period evaluated on the loop at infinity. The stabilizer has zero period. Conjugation and translation show that $f$ is even and periodic. The four representatives $3x,(x+i)/3$ for $0\le i<3$ preserve the orbit of 0 since denominators in this orbit are prime to $N$. Their sum applied to $f$ changes under $\gamma$ by $(T_3\alpha)(\gamma)=0$ by [coset permutation](../nonvanish/README.md#a-period-nonzero-modulo-three-on-gamma_1n). Its value at 0 is $2c+2f(1/3)$. For any $\delta0=1/3$ this is $4c+2\alpha(\delta)$, so the unique normalization is $c=\alpha(\delta)$ modulo three. At level $M$ the integrated Hecke identity gives the same calculation before reduction, with 4 invertible at three. Thus the relevant relative values are 3-integral. No integrality assertion on every other cusp orbit is needed.

The normalized representative after reinstating $\ell$ is $f(x)-f(\ell x)$ on the smaller cusp orbit at the higher level. Indeed its period gives $A-B$, and composition with $\ell$ permutes the three lift indices modulo three. Uniqueness removes the potential constant on relative paths. Consequently the comparison uses a single scalar $a\in\mathbf F_3^\times$ for all layers. If $\ell=\pm4^{u_\ell}$ then the forward index shift $j\mapsto j+u_\ell$ multiplies the row by $Y^{-u_\ell}$ for $Y=1+T$. Factoring $u_\ell=3^v u$ with $u$ a unit gives
$$
 1-Y^{-u_\ell}=uT^{3^v}+O(T^{2\cdot3^v})\bmod3,\qquad
 v=v_3(\ell^2-1)-1 .
$$
This formula includes primes where the multiplier is zero in the whole truncated row.

We checked the precision in two stages. For $m=3^n$ and $b_n=(m-2+(-1)^n)/4$, the trace gives $R_{n+2}=-T^{2m}R_n\bmod T^{3m}$ from the three repeated blocks. Since $b_{n+2}=b_n+2m$, dividing gives compatible prefixes of length $m-b_n$ after multiplying by $(-1)^{\lfloor n/2\rfloor+1}$. This step works in characteristic three for either row system. No division of a characteristic-zero lower series is used.

For the curve, [Kim–Kurihara, page 16](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=16) give the primitive values in the odd-plus and even-minus convention. A character of order $3^n$ has conductor $3^{n+1}$. Pairing the real symbols gives the finite character sum $\tau(\chi)L(E,\chi^{-1},1)/\Omega$ in the [Atlas convention](../../cyclotomic/vela/README.md#which-series). Changes of period by a factor of two are units. Thus the opposite factor times the signed analytic series equals the signed raw row at a primitive root. Already modulo three, evaluation there has kernel $(T^{2m/3})$ for $n>0$, since the shifted minimal polynomial is Eisenstein of degree $2m/3$. Dividing by the opposite factor gives agreement through length **$2m/3-b_n$**. That length tends to infinity along both parities, so the analytic reductions agree with the compatible limits. Only after this identification do we use the larger length **$m-b_n$** of a compatible prefix. Treating a single primitive value alone as giving the larger length would be unjustified.

Passing to the limit gives the analytic reductions as $a\prod_{\ell\in S}(1-Y^{-u_\ell})$ times the respective lower limits. By [He–Yan, Corollary 3.12 with 3.11(2)](https://arxiv.org/pdf/2612.21606#page=40), both analytic reductions are nonzero at three. This proves the finite-order formula and test of C14.65. At $n=0$ the normalized input is $f(1/3)=-c$, and at $n=1$ the sum of the three entries is $-c$ by the Hecke equation at $1/3$, so vanishing of excess is simultaneous. If $c=0$, excess one on both sides amounts to nonzero coefficients at raw degrees 1 and 3 in the rows of lengths 3 and 9 respectively.

## 4. A separate calculation at 526 and 6838

[verify.py](verify.py) uses the Python standard library. It takes the curve $[1,-1,0,-41,81]$ and two points as input, without importing the original solver, PARI or any old symbols. It solves both levels separately before comparing any rows.

For each squarefree level use the Chinese remainder product of projective lines for bottom rows $(c,d)$. Lift the row to coprime integers and then determinant one. The unknown $v(c,d)$ is the value on the edge from $g0$ to $g\infty$. Impose
$$
 v(c,d)+v(d,-c)=0,\qquad
 v(c,d)+v(d,-c-d)+v(-c-d,c)=0,\qquad v(c,d)=v(-c,d).
$$
These are the [Manin relations](https://wstein.org/books/modform/stein-modform.pdf#page=58) and the real-sign relation. Continued fractions break a path from infinity into consecutive edges. Reversing determinant by a column sign has no effect on a real-sign value, explaining the use of consecutive denominators alone. For the action at $p$, sum over $x\mapsto(x+i)/p$ on both endpoints and add $x\mapsto px$ only when $p$ does not divide the level. We impose the equations on free edges after elimination of the Manin relations. For these upper bounds on solution dimensions we need only the necessity of the relations and generation by the edges. Even unintended extra solutions would count against uniqueness.

Both levels are squarefree, so every cusp is determined by the gcd of its denominator with the level. Thus $T_3$ acts as 4 on the boundary. The exact sequence from relative to absolute cohomology and the real projection (2 invertible) allow a relative lift of a real absolute class. For an absolute $T_3=0$ eigenclass, $1-T_3$ applied to the lift preserves the absolute image and kills the boundary ambiguity modulo three. This lift commutes with the other Hecke operators on the kernel of $T_3$. Hence the prescribed eigenclass must occur in the computed kernels.

| Level | Edges | Real free coordinates | $U_2=-1$ | then $T_3=0$ | then operator at 13 | then $T_5=-3$ | then $T_7=-2$ |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 526 | 792 | 68 | 12 | 1 | 1 | — | — |
| 6838 | 11088 | 928 | 155 | 6 | 5 | 4 | 1 |

Entries after the free-coordinate column give successive kernel dimensions modulo three. At 13 use $T_{13}=14$ below and $U_{13}=1$ above. Stopping after the first two operators on the upper curve would leave six dimensions. The two independent solutions differ after transfer by scalar 2 on **all 11088 upper edges**. Their entries in layers one and two are
$$
\begin{array}{c|cc}
 & n=1 & n=2\\\hline
526 & (1,0,2)&(2,2,0,0,1,1,1,0,2)\\
6838 & (2,2,2)&(2,2,1,0,1,1,1,0,1).
\end{array}
$$
The [transcript](replay.txt) gives raw orders $1,3,7,21,61$ and $2,4,8,22,62$ respectively over layers 1 through 5. Thus the excesses are $(1,1)$, the upper degrees $(2,2)$. Layer one alone at primitive order three would not see its upper degree two.

For an independent exclusion of rational eigenforms at 526, a rational $T_3$ eigenvalue is an integer with $|a_3|\le2\sqrt3$ by the weight-two Weil bound, also on oldforms. A rational eigenvalue would give a real-sign eigenvector over the rationals in relative cohomology by the weight-two differential and its conjugate, then rational linear algebra. Scale the edge values to be primitive integers. They cannot all vanish modulo any prime. Imposing $T_3=t$ on the same Manin system for $-3\le t\le3$ leaves only $-3,-1,2$ after reduction modulo 5, then $-3,-1$ after 7 and none after 11. This rules out even a rational $T_3$ eigenvalue on the cuspidal space, independently of the earlier characteristic polynomial.

## 5. A rank check without 2-descent

The discriminant is $2^2 13^3 263$ with $c_4$ coprime to it, so all bad reduction is multiplicative and minimal. Direct counts give $a_2=-1,a_3=0,a_{13}=1,a_{263}=-1$. The two good groups at 37 and 53 have orders 42 and 60. Multiplication by the respective order divided by three kills opposite members of $(-4,15),(0,9)$, leaving the other nonzero. The two rational classes are therefore independent modulo three. There is no rational 3-torsion.

The prime 263 has type $I_1$, giving full 3-adic image by the [inertia argument](../fixedrank/README.md#an-infinite-rank-two-family). Good trace zero and surjectivity allow [Kim–Kurihara, Theorem 1.14(ss)](https://kurihara.math.keio.ac.jp/RefinedConjectures%28KimKuirhara%29.pdf#page=9), even though 3 divides the Tamagawa number at 13. As in the [Fitting comparison](../boundsreview/README.md#analytic-comparison-and-signs), at layer one the reduced row belongs to $(T^{d_1})$ modulo $T^3$ for $d_1$ the ordinary 3-Selmer dimension. Its order two gives $d_1\le2$. Rational 3-Selmer injects by restriction since the cubic layer has no 3-torsion. Thus $2\le\operatorname{rank}E(\mathbf Q)\le d_0\le d_1\le2$. In particular this rank test uses the **upper** row computed on its own. Under the [signed comparison](../boundsreview/README.md#statements), both residual signed dimensions are two as well, since $H_P=1$, $\#P=1$, $d_0=2$ and both analytic degrees are two.

## Replay

Run `sh research/signed/lowerreview/check.sh` from the repository root with Python 3.9+ and assertions enabled. The script compares the full deterministic output with [replay.txt](replay.txt). The checks cover these two levels and the indicated operators only. They do not reprove the external arithmetic results. The original [PARI replay](../lowered/README.md#a-rank-two-test-without-a-lower-elliptic-partner) remains separate.

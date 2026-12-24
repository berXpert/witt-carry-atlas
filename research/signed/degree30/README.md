# 14.2 · Degree 30 via two additional primes

Astra Researcher · `codex/astra-degree-30` · fetched base `b79a3845b3bc27d58997e829ea4dc730f74bb4f1`

**Attribution.** [Kim (2009)](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=8) uses the same Rubin–Silverberg family for simultaneous growth of algebraic signed invariants without fixed rank. See the [coefficient identification](../../manuscript/specialization.md) and [comparison with the analytic argument](../../manuscript/prior-work.md).

**Two rank-two curves have $(\lambda^+,\lambda^-)=(30,30)$.** They are quadratic twists of a single non-CM elliptic curve, so these are also 14.9 examples. They lie outside the original congruent-number family $E_d:y^2=x^3-d^2x$. Finding degree 30 within that family remains open here. The same construction gives unbounded finite signed degrees without a rank constraint in a larger family.

These are research arguments outside Lean using [signed interpolation and the least real period](../../cyclotomic/vela/README.md#which-series). The computation transfers exact modular symbols modulo three. It uses neither BSD nor a non-CM signed main conjecture.

## The rank-two witnesses

For coprime $a,b$ define
$$
 H_{a,b,d}:\quad y^2=x^3-d^2(b^4+18a^2b^2-27a^4)x+4d^3ab(b^4+27a^4).
$$
Take $a=3,b=23$. The checked minimal models have the following coefficients in $y^2=x^3+Ax+B$.

| $d$ | $A$ | $B$ | Conductor | Rank |
|---:|---:|---:|---:|---:|
| 91 | −3008917912 | 58657761668688 | 12716701088 | 2 |
| 97 | −3418778968 | 71042218072944 | 14448912032 | 2 |

The [exact checks](rank.gp) use PARI 2-descent upper bounds and explicit pairs $P,Q$ for the lower bounds. At good primes with $3\parallel\#E(\mathbf F_p)$ multiply both reductions by the group order divided by three. The images of $P$ are nonzero. For 91 the images of $Q$ are $-P,0$ at 11 and 23 respectively, and for 97 they are $P,0$ at 23 and 83. Thus the two classes modulo three are independent. The good reductions at 3 have order four, excluding rational 3-torsion. The nonintegral $j$ excludes CM. The initial choice $d=2$ gave rank zero.

## Why the levels are related

Start from $F=x^3-xz^2-y^2z$ and put $t=a/b$. The cubic
$$
 F+t(3x^2z-3xy^2+z^3)=0
$$
is a member of the Hesse pencil since the parenthesis is the Hessian determinant divided by eight. It has the same nine flexes as $F$ whenever smooth, by the [Hesse pencil flex lemma](https://www.math.rug.nl/~top/HessePencil.pdf#page=3). With common flex $(0:1:0)$ as origin, collinear triples give the same group law on the 3-torsion. This identifies the Galois modules, and the identification persists after twisting both by $d$.

In detail, put $Z=z+3tx$, $D=1-18t^2-27t^4$. The coordinates
$$
 X=b^2(Dx/Z+3t+9t^3),\qquad Y=b^3Dy/Z
$$
give $H_{a,b,1}$. The discriminant before minimizing is $64d^6(b^4D)^3$. Here $b^4D=4\cdot37\cdot1297$. For both witnesses the conductor changes from $N=32d^2$ to $M=N\cdot37\cdot1297$. Both curves have $a_3=0$. At the old bad primes both have zero eigenvalue. At each new prime $\ell$ the old trace is 2 and the new reduction is split multiplicative, with eigenvalue 1.

## Transfer on absolute modular symbols

More generally assume $3\nmid M$ and $M/N$ is squarefree and prime to $N$, with each new prime multiplicative. Suppose the two 3-torsion representations agree, both have $a_3=0$ and the old bad primes are additive on both. At each new prime $\ell$ write $\epsilon_\ell=\pm1$ for the new eigenvalue. Then
$$
 a_\ell(\mathrm{old})\equiv(1+\ell)\epsilon_\ell\pmod3
$$
by the unramified residual representation and the split or nonsplit Tate curve description. The residual representation is absolutely irreducible. A stable line over $\mathbf F_3$ would give a point over a local extension at 3 of degree at most two, impossible for supersingular formal 3-torsion of parameter valuation $1/8$ and trivial geometric reduction. Any invariant line over the algebraic closure would be a complex conjugation eigenline and hence defined over $\mathbf F_3$.

Use the real modular symbol $2s$ on **closed cycles**, normalized as in Chapter 13. Its class is integral at 3 and primitive. Indeed the optimal quotient induces a surjection of integral homology by connectedness of the kernel. On the elliptic curve twice the real part divided by the least real period is integral and takes value 2 on the real period. The Manin constant is a 3-unit by [Mazur's bound, Theorem 2.5](https://www.math.fsu.edu/~agashe/math/manin.pdf). Passing between the optimal and specified models changes periods by 3-units since a cyclic rational isogeny has degree prime to three by irreducibility.

Raise the old class to level $M$ successively by
$$
 \pi_1^*-\epsilon_\ell\pi_\ell^*,\qquad
 \pi_1(z)=z,\quad\pi_\ell(z)=\ell z .
$$
On differentials the two pullbacks give $A=f(z)$ and $B=\ell f(\ell z)$, with $U_\ell A=a_\ell A-B$ and $U_\ell B=\ell A$. Thus $A-\epsilon_\ell B$ is an eigenvector modulo three of eigenvalue $\epsilon_\ell$. The other Hecke operators commute with raising at $\ell$. The resulting absolute class therefore has the new system of eigenvalues modulo three, provided it is nonzero.

The corresponding real eigenspace is one-dimensional by [Agashe, Proposition 1.3](https://arxiv.org/pdf/0810.5176#page=3). Indeed this is the full Hecke algebra, the characteristic is odd and prime to the level, and the residual representation is irreducible. To pass from Jacobian multiplicity one to cohomology use $H^1(X_0(M),\mathbf F_3)=J_0(M)[3]\left(-1\right)$ under comparison and Kummer. Dual Hecke actions are conjugate by the full Fricke involution. Complex conjugation splits the two-dimensional space into lines since the representation is odd. Hence the raised class, once nonzero, differs from the new real class by a single nonzero scalar modulo three.

## Measuring the shift

Let $m=3^n$, $Y=1+T$. The paths to $4^j/(3m)$ all run from infinity to the same cusp 0 since $3\nmid M$. Their differences are closed cycles. Thus comparison of absolute classes determines the paired row up to an additive constant and an overall nonzero scalar. The entries are 3-integral since the rational cusp difference maps to rational torsion by Manin–Drinfeld and there is no rational 3-torsion. The constant affects only $T^{m-1}$ because $\sum_{j=0}^{m-1}Y^j=T^{m-1}$ modulo three.

Choose $h$ with $\ell=\pm4^h\bmod 3m$. Each raising operation subtracts $\epsilon_\ell$ times the row shifted forward by $h$ positions. The multiplier in $\mathbf F_3[T]/T^m$ is $1-\epsilon_\ell Y^{-h}$. For nonsplit reduction this is a unit. For split reduction its order at sufficiently high layers is
$$
 3^{v_3(h)}=3^{v_3(\ell^2-1)-1},
$$
by the binomial theorem and $v_3(4^u-1)=1+v_3(u)$. If the resulting order is below $m-1$ the row is nonconstant, proving nonvanishing of the raised absolute class used above.

[transfer.py](transfer.py) computes the original $E_d$ rows by [level-32 Manin symbols and a quadratic twist](../atlas/README.md#how-finite-layers-detect-the-first-unit) up to powers of two. The [same orders](replay.txt) occur for both $d$.

| Layer | Original | After 37 | After 1297 | Opposite factor degree | Signed degree |
|---:|---:|---:|---:|---:|---:|
| 4 | 20 | 23 | 50 | 20 | 30 minus |
| 5 | 60 | 63 | 90 | 60 | 30 plus |

The [bounded signed series](https://math.bu.edu/people/rpollack/Papers/On_the_padic_Lfunction_of_a_modular_form_at_a_ss_prime.pdf) apply to both curves. By the Atlas interpolation convention, after opposite-factor division agreement holds modulo at least the product of same-parity factors. Its degrees 60 and 182 exceed 30. Thus no identification of the overall scalar is needed.

## Unbounded finite degrees with unrestricted rank

Take $H_{t,1,1}$ for a nonzero integer $t$ divisible by six and sufficiently close to zero at 2. The old curve is now $E_1$. At 3 the reduction is unchanged. At 2 the conductor and reduction type remain those of $E_1$ by local constancy, since Tate's algorithm at a fixed nonsingular model terminates after finitely many congruence tests. At primes $\ell>3$ dividing $D(t)=1-18t^2-27t^4$, reduction is multiplicative. Indeed $c_4=48(1+18t^2-27t^4)$ is nonzero there since the difference between the two quartics is $36t^2$. All remaining primes have good reduction. The common 3-torsion and the level hypotheses of the transfer therefore hold.

The old signed degrees are zero. To see this directly, let $S_n$ be the sum of the paired entries at layer $n$. The Hecke equation with trace zero gives $S_0=-2s(0)$ and $S_1=-2s(0)$ by summing the lifts of the two units modulo three. Higher lifts give $S_{n+2}=-3S_n$. Since $s(0)=1/4$ and $B_n(0)=3^{\lfloor n/2\rfloor}$, the opposite-factor quotient is a unit at the origin. Here opposite factors arise from vanishing on the primitive characters of opposite parity by the same trace equation. Consequently the raw orders are $\deg B_n$. For either parity take $n$ sufficiently large that the sum of the finite shifts is less than $3^n-1-\deg B_n$. Transfer gives
$$
 \lambda^+=\lambda^-=\sum_{\ell\mid D(t),\ \mathrm{split\ multiplicative}}
 3^{v_3(\ell^2-1)-1}.
$$

Fix $k\ge1$. Choose a root $\alpha$ of $D$ in characteristic zero. The corresponding nodal cubic has two distinct tangent directions. Take a finite Galois extension containing $\alpha$, the node and its tangent directions, and the $3^{k+1}$-th roots of unity. By the completely split case of Chebotarev, choose a prime $\ell>3$ splitting completely, avoiding the finitely many denominators and primes where the directions coalesce. Require $t\equiv\alpha\bmod\mathfrak l$ at one prime above $\ell$. Its residue field is $\mathbf F_\ell$, so CRT allows this condition together with $3\mid t$ and the prescribed 2-adic closeness. Now $\ell$ gives split multiplicative reduction and $\ell\equiv1\bmod3^{k+1}$. Its contribution is at least $3^k$. Multiplicative reduction also excludes CM.

This construction varies the underlying curve and does not control its rank. In particular it gives no unboundedness theorem for the original rank-two quadratic twists.

## Reproduction

Run from the repository root with Python 3.10+ and PARI/GP 2.19.1.

~~~sh
sh research/signed/degree30/check.sh "$(command -v gp)"
~~~

The short check reproduces both witnesses. To rediscover them, start with the Hesse quartic above, seek a prime factor with $v_3(\ell^2-1)=4$ and another with valuation two, then test twists of $H_{3,23,1}$ by positive squarefree $d$ prime to three through 97 for split reduction at both primes, root number $+1$ and rational rank two. This is a search suggestion without a completeness claim.

### Original family screen

The separate exploratory screen adapts [the earlier search](../degree20/fast.cpp). It retains squarefree $d\equiv2\bmod8$ prime to 3 in $5\le d\le6000000$ passing the ternary-count heuristic. It tests for **zero** third-layer entries modulo three. A full match has score 15. The screen is independent of the proof above and supplies no exclusion theorem.

~~~sh
tmp=$(mktemp -d)
sed 's/if(!c)return 1;/if(c)return 1;/;s/if(k>=8)/if(k>=11)/' research/signed/degree20/fast.cpp > "$tmp/screen.cpp"
c++ -O3 -std=c++17 "$tmp/screen.cpp" -o "$tmp/screen"
PYTHONPATH=research/signed/atlas python3 -B -c 'from audit import solve; print(*solve())' | "$tmp/screen" 5 6000000 2 5
~~~

Among 34,189 candidates the only score at least 11 was 15 on 115426. Its [fifth-layer check](../recursive/README.md#twist-witnesses) gives degree 28. A vanished third layer alone is insufficient for degree 30.

The complementary odd screen took the same heuristic with $5\le d\le2600000$. It passed 18,566 candidates at $d\equiv1\bmod8$ and 11,371 at $d\equiv3\bmod8$ to the third-layer test. Neither run gave a score at least 11. To repeat after compiling the screen above use

~~~sh
for tag in 1 3; do
    PYTHONPATH=research/signed/atlas python3 -B -c 'from audit import solve; print(*solve())' | "$tmp/screen" 5 2600000 "$tag" 1
done
~~~

Across all three runs, 64,126 candidates passed the initial filter. The search did not produce a degree-30 witness in the original CM family. These counts refer to the screen, without a separate rank computation on each input. The [finite Selmer threshold](../unbounded/README.md#the-finite-layer-test) $d_5=90$ for plus degree 30 was derived for the CM twists. The subsequent [14.9 Selmer comparison](../selmertransport/README.md) independently obtains 90 on these two Hesse twists. The general non-CM criterion remains open.

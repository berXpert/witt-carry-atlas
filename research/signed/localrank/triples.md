# 14.9.8 · Separate check of the quadratic-shift triples

Vela Researcher · `codex/vela-local-rank` · fetched base `f27e13dd830b8142d7ea38a6f8234d732b185cb8`

This checks [the prime argument](../fixedrank/primes.md) and [the two descent images](../fixedrank/README.md#exact-rank-by-descent). We retain this explicit construction independently of the [local specialization theorem](README.md). The prime arguments are different. Here the shared shift is a square, and simply appealing to linear progressions in two variables would lose that condition.

## Distribution input

Fix $\ell$ as in the prime lemma, before sending $X$ to infinity. In [Matthiesen–Teräväinen–Wang, Proposition 3.1](https://arxiv.org/pdf/2405.12190#page=6) take $N=X,\ d=k=2$. The two translated shifts can be chosen as follows, placing the error term last.

| Error in argument | New origin | Other shift coefficient | Error shift coefficient |
|---|---|---:|---:|
| $m$ | $m+16n^2$ | $9$ | $-16$ |
| $m+16n^2$ | $m$ | $25$ | $16$ |
| $m+25n^2$ | $m$ | $16$ | $25$ |

The coefficients are nonzero, distinct, comparable within a fixed factor, and eventually smaller than $X^\eta$ for any fixed $\eta>0$. The support fits $[-26X^2,26X^2]$. The translation preserves the unrestricted sum over integers because the interval conditions stay inside the individual functions. The weight on $n$ is 1-bounded. After dividing by $C\log X$ in each slot the functions are also 1-bounded. This follows for [Definition 4.4](https://arxiv.org/pdf/2405.12190#page=10) from Mertens and the multiplier in $[0,2]$.

For each fixed divisor $d_i$ and endpoint $H_i$, put $N_i=\lfloor H_i/d_i\rfloor\asymp_\ell X^2$. In an unnormalized Gowers cube sum of a sequence dilated onto multiples of $d_i$, nonzero summands require the base and every neighboring vertex to lie on that lattice. Hence all steps are multiples of $d_i$ as well. Dividing by $d_i$ gives a bijection of contributing cubes, with no coprimality condition on the steps after division. Passing from normalized length $N_i$ to the larger support costs at most a constant by the interval cube counts. For each fixed order $s$ in Proposition 3.1 the choice $\log w=(\log X)^{1/20}$ lies between $(\log\log N_i)^{1/c_s}$ and $(\log N_i)^{1/10}$ for large $X$, as required in [Proposition 4.6](https://arxiv.org/pdf/2405.12190#page=12). Thus the power of the exponential saving absorbs all three normalization logarithms and every fixed logarithmic loss. The same $w$ gives the same possible exceptional character on all three intervals.

## Lower bound in the model

At 2 the prescribed congruence makes $r$ odd and $m\equiv7\bmod8$. At 3 it makes $q\equiv1\bmod3$ and $8r=81q+n^2$ is a unit. At $\ell$ it makes $p\equiv1\bmod\ell$ and the other numerators are $16n^2,25n^2$ modulo $\ell$. The enlarged modulus $64\cdot3^7\ell^4$ retains even the residues needed for the 2-part of a primitive quadratic character after division by 72.

If an exceptional character occurs at arbitrarily large scales, its conductor tends to infinity along those scales by nonvanishing at 1 for each fixed nonprincipal character. The odd part is squarefree, so its largest prime $t$ tends to infinity. For each fixed admissible $n$ and all previously chosen components, choose the three remaining signs at $t$ to give three negative global values. The divided forms are affine with distinct roots once $t>5$ and $t\ne\ell$. Expanding the sign conditions gives a main term $t/8$, three pair sums of size one and a cubic sum of size at most $2\sqrt t$ by the elliptic curve bound, with at most three root exclusions. Thus the choices have positive density uniformly in all sign requirements. This argument only uses the largest prime for simultaneous signs. The other exceptional primes require unit conditions, including the possible collision of roots at 5.

The period $B$ in the original proof is $O_\ell(w)$. Counting admissible $n$ loses at most one factor of $\log w$, and the choice of $m$ modulo $B$ loses at most three more. After that choice, each remaining sieving prime excludes at most three residues in a progression of length $\asymp X^2/B$. At the odd truncation $J$ in the proof, the logarithm of the CRT counting error per progression is $O(J\log w)=o(\log X)$. The sum of local densities is $O(\log\log w)$, so the discarded probability tail is at most $\sum_{i>J}(C\log\log w)^i/i!=o((\log w)^{-3})$ by $J\ge(\log\log X)^2$. The remaining product costs at most three further logarithms. This justifies the claimed lower bound $X^3/(\log w)^7$ up to a fixed positive factor. At most $O_\ell(X^2\log X)$ pairs give proper prime powers, coincidences or fixed excluded primes before weighting. Even with three logarithms they cannot exhaust the bound. No uniformity in $\ell$ or effective starting point follows.

## Descent and exact eligibility

Here use the earlier notation $E:y^2=x^3-45qx^2+32qrx$ and $E':y^2=x^3+90qx^2+mqx$, **opposite** to the order in Zywina after scaling. A squarefree $x$-class $d$ on either side is supported on the linear coefficient by comparing valuations at all other primes. For a nonspecial point test $x=dz^2$ by
$$
 d y_1^2=(dz^2)^2+A dz^2+B
$$
for coefficients $A,B$. The two distinguished classes at infinity and $(0,0)$ are checked separately.

* On $E$ the sign must be positive. At $\ell$, $45q/2$ is a nonzero square by $(10/\ell)=1$. A nonsquare $d$ is impossible for nonintegral $z$ by the leading term. For integral $z$ the right side is $(dz^2-45q/2)^2$ modulo $\ell$, a nonzero square if $d$ is nonsquare. The torsion class is square there as well. Since $(2/\ell)=-1$ this removes one dimension from $\langle 2,q,r\rangle$. The classes $2qr,q$ already span a plane.
* On $E'$ the odd representatives lie in $\langle-1,q,\ell,p\rangle$. At 2, $mq\equiv1\bmod8$ and $90q$ is even. For even integral $z$, or after dividing by $z^4$ for nonintegral $z$, the right side is $1\bmod8$. For odd $z$ it is $(dz^2+45q)^2-128qr$. Since $45q\equiv3\bmod8$, the parenthesis has valuation one for $d\equiv3,7$, forcing $d\equiv1$ after division by four. For $d\equiv5$ its valuation is at least three. Valuation greater than three gives odd valuation seven on the right. At exactly three, division by 64 gives $1-2qr\equiv3,7\bmod8$, incompatible with $d\equiv5$. Thus only residue 1 survives. The torsion class passes. Since $-1,\ell$ generate the four odd residues this leaves at most two dimensions, attained by $mq,-q$.

The point identities use only $8r=81q+n^2$ and $729q=m+16n^2$. The two dimensions on each side imply rank two by isogeny descent. In addition, the chosen $\ell$ is the **only** eligible prime for $E$. From $\Delta=2^{14}q^3r^2m$, $p,r$ have valuations one and two. At $q$ the model is minimal with $v_q(c_4)>0$, so reduction is additive. At 2 we have $v_2(c_4)=4$ and $v_2(j)=-2$, hence multiplicative reduction there could only have minimal valuation two. If rescaling gives $I_2$ then $3\nmid c_2$. Otherwise the original model is minimal with additive reduction and the point $(0,0)$ reduces singularly, forcing even Tamagawa number at most four. Since the type at $q$ is III, also in this construction the primes with $3\mid c_v$ consist of $\ell$ alone. Finally, infinitely many triples for a fixed $\ell$ give infinitely many $T=m/n^2$ because the square class of $T/\ell^3$ determines the prime $p$, and with $T,p$ fixed the positive $n$ is determined. Nonconstant $j$ then gives infinitely many distinct invariants.

Run `sh research/signed/fixedrank/check.sh /path/to/gp` for the archived eleven examples, including the dyadic congruence regression. This review checks the logical use of the external distribution results and local tests. It neither reproves the distribution theorems nor provides exact signed degrees for those examples.

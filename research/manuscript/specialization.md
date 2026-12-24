# Two known families and a local specialization theorem

[Prior work](prior-work.md) · [Theorem A](README.md#3-fixed-rank-and-a-second-proof-via-signed-selmer-groups) · [Prime-triple construction](../signed/fixedrank/README.md)

Here $T$ is a rational parameter, independent of the cyclotomic variable. We distinguish the following changes of variables from the question of rank under local restrictions.

## Kim's comparison pencil

In the [last construction of Kim's paper](https://homepages.ecs.vuw.ac.nz/~bdkim/Lambda.pdf#page=8), write the coefficients as
$$
 A(t)=-(1+18t^2-27t^4),\qquad B(t)=4t(1+27t^4).
$$
For $b\ne0$ take $t=a/b$ and $(X,Y)=(b^2x,b^3y)$. The resulting short equation has coefficients
$$
 b^4A(t)=-(b^4+18a^2b^2-27a^4),\qquad b^6B(t)=4ab(b^4+27a^4).
$$
These are exactly those of [the Hesse model](../signed/degree30/README.md) $H_{a,b,1}$. Multiplying them by $d^2,d^3$ gives its quadratic twist $H_{a,b,d}$. The parametrization of [two rational sections](../signed/hessepair/README.md) is a further restriction on $t$.

## Zywina's rank-two model

Use $E'_T$ of [Zywina, §6.3](https://arxiv.org/pdf/2602.10865#page=20),
$$
 y'^2=x'^3-20(T+16)x'^2+64(T+16)(T+25)x',\qquad
 \Delta'=2^{20}3^2T(T+16)^3(T+25)^2 .
$$
Put $T=m/n^2$, $729q=m+16n^2$, $72r=m+25n^2$, with $n\ne0$. Substituting $(x',y')=((18/n)^2x,(18/n)^3y)$ divides the two coefficients by $(18/n)^2,(18/n)^4$ respectively. Hence
$$
 y^2=x^3-45qx^2+32qrx,\qquad
 \Delta=(n/18)^{12}\Delta'=2^{14}q^3r^2m.
$$
This proves the identification over $\mathbf Q$ on smooth fibres. The [prime lemma](../signed/fixedrank/primes.md) chooses $m=\ell^3p$ with $p,q,r$ prime and additional residue conditions. The change of variables alone says nothing about ranks.

## Local conditions sufficient for a second route

Fix a nonempty finite set $S$ of primes $\ell>5$ with $10$ square modulo $\ell$. Choose positive integers $d_\ell$ and an auxiliary prime $p>5$ outside $S$. Consider these open conditions in the original parameter.

* **At 3**, take $T+16=3^6c$ with $c\in\mathbf Z_3^\times$. Then $T+25=9(81c+1)$. Dividing the coordinates by $18^2,18^3$ gives coefficients $-45c$ and $4c(81c+1)$. Modulo 3 the equation is $y^2=x^3+\bar c x$. Its cubic has constant nonzero derivative, and the quadratic character sums cancel under $x\mapsto-x$. Thus reduction is good with $a_3=0$.
* **At each $\ell\in S$**, impose $v_\ell(T)=3d_\ell$. The reduced cubic is $x(x-160)^2$ and the tangent slopes at the node have square $160=16\cdot10$. Since $c_4$ is a unit and $v_\ell(\Delta')=3d_\ell$, the model is minimal of split type $I_{3d_\ell}$.
* **At $p$**, impose $v_p(T)=1$. The same node gives type $I_1$ regardless of splitting. The pole of $j$ excludes CM. The [Tate inertia and residual irreducibility argument](../signed/fixedrank/README.md#an-infinite-rank-two-family) then gives full 3-adic image.

For just one large contribution choose $\ell\equiv1\bmod 40\cdot3^{k+1}$ by Dirichlet. Then 10 is a square and $h_\ell\ge3^k$. Weak approximation realizes the local conditions alone. The [local rank proof](../signed/localrank/README.md) now supplies infinitely many distinct $j$ at exact rank two, with the marked set precisely the primes whose Tamagawa numbers are divisible by three.

## Can the prime-triple argument be replaced?

**Yes over $\mathbf Q$.** The [symmetric descent proof](../signed/localrank/README.md#4-simultaneous-descent-bounds) gives infinitely many distinct $j$ even for several marks. It uses the two fibres in the order established by the [local image table](../signed/localrank/README.md#1-fibres-and-the-two-descent-maps), correcting an apparent interchange in the linked preprint. The [separate audit of the explicit triples](../signed/localrank/triples.md) preserves that construction as an independent source of examples.

[Theorem 4.1](https://arxiv.org/pdf/2602.10865) gives an existence result. The following checklist records the original questions about its **proof**. The new argument uses two auxiliary primes and four affine forms over $\mathbf Q$, and removes the restriction on the 2-adic center.

1. Move the four bad parameters $0,-25,-16,\infty$ to $-442,-17,-26,0$ by $u=442/(T-1)$. The new infinity is good. Transport open sets on the projective line and shrink away from the finite exceptional parameters of the model and sections. Add the prescribed odd places to $S_0$ before choosing auxiliary primes.
2. In [Lemma 5.5](https://arxiv.org/pdf/2602.10865#page=12) the centers at odd places can be taken in these opens and shrunk to fix the isogeny images. Keep the nonintegrality condition at 2 in the **new** coordinate. Check the global square-class isomorphism for these choices. Weak approximation adds $S_1$ to obtain surjectivity onto the original quotients. The Chebotarev primes $S_2$ detect a basis of the kernel. The required images are full at $S_1$ and trivial at $S_2$. The paragraph for $M'$ repeats $S_1$ at its start in the linked text. Read it with $S_2$ as required by the definition of $\Phi_v$ and its conclusion. Lemma 5.3 uses the transformed $M$ and $M'$ fibres respectively.
3. Verify that the auxiliary choices in Lemmas 5.6–5.8 and the simultaneous prime values in [Proposition 5.9](https://arxiv.org/pdf/2602.10865#page=15) still work for **every** enlarged $S_0$ and shrunk set of neighborhoods. The parameter in this step is a ratio in the transformed coordinate. The Atlas parametrization $m/n^2$ is unnecessary here.
4. Check both isogeny Selmer bounds in Lemmas 5.10–5.14 with those same local images and retain independent sections. Apply the finite exclusions in §5.4 and use nonconstancy of $j$ for distinct curves. Record any compatibility requirement that restricts the proposed opens.

For the passage to both analytic degrees see [the residual symbol proof](../signed/lowered/README.md) and the [two Selmer comparisons](../signed/boundsreview/README.md).

## Reproduction and limits

Run `python3 research/manuscript/models.py` at the repository root. The check uses exact rational arithmetic on the archived examples and both local residue classes at 3. It tests scaling direction, discriminants and local reductions. It cannot verify specialization with a rank constraint, prime distribution, Selmer control or priority.

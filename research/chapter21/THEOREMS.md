# What must a representation remember?

[Chapter 21](README.md) · [Executable examples](check.py) · [Research plan](ROADMAP.md)

These are mathematical arguments. The [formal record](../chapter20/lean/README.md) covers specific earlier arithmetic statements. Each claim below has its own hypotheses.

## A test for forgetting

Fix observable context $c$ and a set $Q$ of permitted questions. A summary $E$ is sufficient if some decoder returns $F(c,h,q)$ from $(c,E(h),q)$ for every allowed hidden state $h$ and every $q\in Q$. Then

$$
E(h)=E(k) \quad\Longrightarrow\quad F(c,h,q)=F(c,k,q)\quad\text{for every }q\in Q.
$$

Conversely, if the implication holds, define the decoder on a code by taking the response of any representative. This proves existence on the image. Computing a representative cheaply is a further problem. For multi-step sufficiency one can take questions to be entire permitted input sequences. To update just the code online, equal codes must also give equal successor codes for each permitted input.

In [Chapter 20](../chapter20/README.md), two factors agree on scaling through a finite horizon. An ordinary product with 17 tells them apart. Here we change the permitted questions twice, first to contractions over a common index, then to the next optimizer update.

## C21.1 · Multiplication through a joint count

For finite address sets let $U_X[i,a]=[X(i)=a]$ and similarly for $Y,Z,W$. Work over the reals or a commutative ring. Suppose $A=U_X F U_Y^T$ and $B=U_Z G U_W^T$ with $Y,Z$ labeling the same middle indices. Then

$$
AB=U_X F H G U_W^T,\qquad H_{ab}=\#\{j:Y(j)=a,\ Z(j)=b\}.
$$

**Proof.** Expand the two indicators in $U_Y^TU_Z$. They multiply at the same $j$, giving exactly $H$ in the coefficient ring. The remaining assertion is associativity. Repeated rows and columns need only be expanded if the caller asks for them.

**Sharp example.** Let the two outer maps be identities, $F=G=I_2$ and $Y=(0,1)$. Choosing $Z=(0,1)$ or $(1,0)$ gives identical marginal counts $(1,1)$ in both cases. The products are the identity and the swap. Thus marginals alone cannot answer even the top-left entry. Allowing identity cores and outer maps lets a query return the entire joint table. Fixed cores can discard more information through their kernels.

Let $E_i$ test equality of prefixes of length $i$ on ternary words of length $m$. The two constraints on a middle word are compatible exactly when the outer words agree to $\min(i,j)$. The longer prefix fixes $\max(i,j)$ letters. Hence

$$
E_i E_j=3^{m-\max(i,j)}E_{\min(i,j)}.
$$

Over the integers every compatible extension counts. Modulo three every proper free suffix makes this product zero. The coefficient ring belongs in the question.

### Two special families

* [Sign blocks](../chapter20/implicit/operators/collapse.md) use the same word forward and backward for the middle keys. For the specified four maps on slopes through degree $m\ge1$, put $q$ equal to the smallest power of three strictly above $2m^2$. If $h\ge1$ and $q3^{h-1}\mid L$, every power $K_L^s$ with $s\ge2$ equals $\mathbf1_Z\mathbf1_Z^T$ modulo $3^h$, where $Z$ consists of length-$L$ words fixing zero. This is a sufficient period. At $m=9,L=243$ the rank over $\mathbb F_3$ drops from 19,683 to one. The linked proof supplies the extra period argument. Joint counting alone does not force collapse.
* [Unit multipliers](../chapter20/common-basis/UNIT.md) give a different shortcut. Set $A_k[i,j]=f(kij\bmod 3^m)$ for a real table, $m\ge1$, $A=A_1$, $P e_j=e_{2j}$ with indices reduced modulo $3^m$. Then $A_2=AP=P^T A$ and $A^2$ commutes with $P$. The support projector $S=A^\dagger A$ of the symmetric $A$ therefore commutes with $P$. From $AS=A$ we get $(AP^t)(A^\dagger A_2)=AP^{t+1}$. Even for singular $A$, iterating from $A$ generates every unit multiplier in powers-of-two order. An exact common orthogonal block decomposition of the first two also reduces the pseudoinverse and every iterate. The linked study gives the order of two, the splitting into lines and planes, and numerical tolerances. Nonunits require another argument.

## C21.2 · Changing execution coordinates during training

Take a real differentiable computation that uses trainable factors $U,D$ only through $UD$. Let $S$ be positive diagonal, chosen from history and held fixed during differentiation. Evaluate with $\widetilde U=US$ and $\widetilde D=S^{-1}D$. If a loss uses the individual factors separately, keep those uses canonical or prove their invariance separately.

**Claim.** In exact arithmetic this evaluation followed by gradient pullback preserves the entire canonical deterministic training trajectory. Start both paths with identical canonical parameters and optimizer state, including both moments and counters. Match batches, randomness, clipping, schedules, decay, bias corrections, $\varepsilon$ and all other state transitions. Scales may change between steps.

**Proof.** The forward product is identical by cancellation. With $G$ the derivative with respect to that product, the derivatives in execution coordinates are
$G D^T S^{-1}$ and $S U^T G$. Pull them back through the two substitutions. Right multiplication by $S$ and left multiplication by $S^{-1}$ give $G D^T$ and $U^T G$. The rest of the graph sees the same product and derivatives. Hence the complete canonical gradient agrees **before** global norm clipping. The same deterministic clip gives the same result, including the zero-norm case. The optimizer receives identical inputs and state, so all successor components agree. Induction proves the claim.

**Choosing scales.** Let $A,B\ge0$ be the sums of the canonical second moments in a column of $U$ and the matching row of $D$. Historical squared gradients expressed in one fixed candidate frame cost $J(s)=A/s^2+B s^2$ for $s>0$. From

$$
J(s)-2\sqrt{AB}=(\sqrt A/s-\sqrt B\,s)^2
$$

the unique minimizer for positive $A,B$ is $(A/B)^{1/4}$. Both zero makes every scale optimal. Exactly one zero gives unattained infimum zero. With $A=16,B=1$, scaling by two changes the score from 17 to 8. The [implementation](../chapter20/optim-dynamics/wittdyn/frame.py) compares reversible powers $2^{-6},\ldots,2^6$ including the identity. This optimizes a proxy on a grid. Floating-point reassociation and range limits still matter.

**Why pull back?** Start $U=D=1$ and use scalar loss $UD$. A first AdamW update from zero moments with learning rate $1/2$, $\varepsilon=1$, no decay and no clipping leaves product $(3/4)^2=9/16$. In the equally valid coordinates $(2,1/2)$ the gradients are $(1/2,2)$. Updating directly there gives product $(2-1/6)(1/2-1/3)=11/36$. The forward function agreed before this update.

## C21.3 · Two opposite gradients recover both AdamW moments

Fix the current visible parameter vector $x$, known next step $t\ge1$, and known hyperparameters. Work over the reals with decoupled decay $\lambda$, $\eta>0$, $0<\beta_1,\beta_2<1$, $\varepsilon>0$ outside the square root and $v\ge0$ coordinatewise. Use ordinary bias-corrected AdamW. Put $a=1-\beta_1^t$ and $b=1-\beta_2^t$.

**Theorem.** Suppose both $+g$ and $-g$ are permitted gradient inputs after clipping, with every component nonzero. Observe the exact next parameters $y_+,y_-$ from **two copies of the same state**. This one fixed pair of queries determines all of $(m,v)$. Every persistent summary permitting those responses must distinguish all admissible moment pairs at fixed context.

**Proof.** Work in one coordinate. The second-moment denominator is common to both probes. Write

$$
D=\sqrt{\frac{\beta_2v+(1-\beta_2)g^2}{b}}+\varepsilon,\qquad
r_\pm=\frac{a}{\eta}((1-\eta\lambda)x-y_\pm)
=\frac{\beta_1m\pm(1-\beta_1)g}{D}.
$$

The difference $r_+-r_-=2(1-\beta_1)g/D$ is nonzero. Subtraction recovers the denominator and addition recovers the first moment. The second moment follows by squaring the nonnegative root.

$$
D=\frac{2(1-\beta_1)g}{r_+-r_-},\qquad
m=\frac{D(r_++r_-)}{2\beta_1},\qquad
v=\frac{b(D-\varepsilon)^2-(1-\beta_2)g^2}{\beta_2}.
$$

Apply these formulas to every coordinate. Equal summaries would yield identical pairs of responses and hence identical moments. This implication counts all information available to the decoder, including any side storage.

**Example.** Use $\beta_1=\beta_2=1/2$, $\eta=1$, $\varepsilon=1/2$, $\lambda=0$. From zero moments and $x_0=1/2$, gradient $1/2$ gives $x=0,m=1/4,v=1/8$. At $t=2$ probe $\pm1/2$. The outputs are $-1/2$ and $1/6$. Thus $r_+=3/8$, $r_-=-1/8$ and $D=1$. Substitution returns $1/4,1/8$. Two successive training steps would use different states and would not constitute this experiment.

**Scope.** For a specified finite family of $M$ distinct possible pairs, a fixed-length binary summary needs at least $\lceil\log_2 M\rceil$ bits by counting. Injectivity alone gives no general byte bound or bound on the number of real coordinates. At $\beta_1=0$ or $\beta_2=0$ one old moment disappears. A zero probe component defeats this inverse there. Rounding may erase differences. A model and corpus may never generate both probes. AMSGrad and other update laws require their own tests.

### A way to save state under a restriction

Suppose a known partition groups coordinates with common $\beta_2$, equal initial second moments and equal **squared** post-clip gradients within each group at every update, with a shared update clock. One second moment per group suffices. Indeed the recurrence $v'=\beta_2v+(1-\beta_2)g^2$ preserves the equality. Keep first moments individual. For gradients $(u,-u)$ the signs can differ forever. With $d$ coordinates and $k$ groups the two moment arrays then need $d+k$ scalar entries plus the partition. If one step supplies $(u,2u)$ with $u\ne0$, the second moments separate by $3(1-\beta_2)u^2$. The [research plan](ROADMAP.md) asks how often such a restriction is useful.

## C21.6 · What if both signs are unavailable?

For the scalar problem above, **any three distinct positive gradients** suffice, even when we cannot reverse the sign. Two fixed positive gradients cannot guarantee separation on the unrestricted domain $m\in\mathbb R,v\ge0$. This is a statement about fixed probes and arbitrary moment inputs. Reachable states can form a smaller set.

**Proof.** Divide $r$ from C21.3 by the known positive factor $(1-\beta_1)\sqrt{b/(1-\beta_2)}$. With $p=\beta_1m/(1-\beta_1)$, $q=\beta_2v/(1-\beta_2)$ and $e=\varepsilon\sqrt{b/(1-\beta_2)}$, the observation becomes

$$
f_{p,q}(g)=\frac{p+g}{\sqrt{q+g^2}+e}.
$$

Suppose $(p,q)$ and $(u,w)$ give equal observations. If $q=w$, one observation gives $p=u$. Otherwise exchange the states to arrange $q>w$. Subtracting and rationalizing gives the equivalent condition

$$
(p-u)H(g)=(q-w)(u+g),\qquad
H(g)=(\sqrt{w+g^2}+e)(\sqrt{q+g^2}+\sqrt{w+g^2}).
$$

For positive $g$, $H$ is strictly increasing and strictly convex. Its expansion includes $w+g^2$, two convex square-root terms of the form $e\Vert(g,\sqrt q)\Vert_2$ and the term

$$
\sqrt{(q+g^2)(w+g^2)}=\Vert(g^2,\sqrt{q+w}\,g,\sqrt{qw})\Vert_2.
$$

The last term is convex by convexity of $g^2$, monotonicity of the norm in its nonnegative first coordinate and the triangle inequality. The explicit $g^2$ term makes the sum strictly convex. For $p=u$ equality requires $g=-u$. Otherwise $H$ would have to coincide with an affine function at three distinct points, contradicting strict convexity at the middle point.

Conversely fix $0<g_1<g_2$ and any $q>w\ge0$. Put $d=(q-w)(g_2-g_1)/(H(g_2)-H(g_1))$, $u=dH(g_1)/(q-w)-g_1$ and $p=u+d$. Both equalities hold and the states differ. This proves sharpness on the specified domain. Three distinct positive multiples of a strictly positive vector work coordinatewise whenever they are allowed.

**Rational witness.** With $e=1$ take $(p,q)=(29/11,144)$ and $(u,w)=(-19/11,0)$. At 5 and 9 the two responses agree. At 16 they differ. The three roots on the first side are 13, 15 and 20. This example permits a nonzero first moment with zero second moment, so it belongs to the unrestricted statement. The construction above also permits strictly positive $w$.

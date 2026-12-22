# A sparse classification in terms of two boundary sequences

This research argument uses the [inclusive local corrections](../g4-g5/endpoint.md) and the [sub-boundary recurrence](../two-run-excess/README.md#8-reconciliation-with-the-older-endpoint-calculation) from the integrated base. The [separate word computation](arithmetic.md) does not use the classification or the inclusive placement law.

## Statement

Write $A_w$ for the origin polynomial, $w_{M,H}=1^{6H-1}2\,1^{6(M-H)+3}2$, $q=3^{3M+1}$ and $N=3^{M+2H}$. For $1\le H<J\le M$ put
$$
 e_H=[t^{5q+N}](A_{w_{M,J}}-A_{w_{M,H}}).
$$
The inclusive law implies independence of $M,J$. Define two ordinary run-boundary samples with $r_h=3^{3h-1}$,
$$
 a_h=[t^{6r_h}]A_{1^{6h-1}2},\qquad
 b_h=[t^{18r_h}]A_{1^{6h+2}}.
$$
Let $\mathcal R=\{(3^j-1)/2:j\ge0\}=\{0,1,4,13,40,\ldots\}$. In $\mathbb F_3$ define
$$
 d_H=\#\{i\in\mathcal R:i\le H-2\}
      -\#\{(i,j)\in\mathcal R^2:i+j\le H-1\}.
$$
Then the vanishing criterion, also giving both nonzero signs, is
$$
 \boxed{e_H=d_H+\sum_{0<i<H,\ i\in\mathcal R}a_{H-i}
      +\sum_{i+j\le H-2,\ i,j\in\mathcal R} b_{H-1-i-j}.} \tag{1}
$$
Pairs are **ordered**. Vanishing is equivalent to this sum being zero modulo three. Only $O(\log^2(H+1))$ input trits are needed, all from shorter words, the longest of length $6H-4$ for $H\ge2$. This is a classification conditional on computable boundary data. It does not give a congruence test on $H$ alone or a polylogarithmic algorithm for computing those data.

For example $e_5=-4+a_4+a_1+b_4+2b_3+b_2$ and $e_6=-5+a_5+a_2+b_5+2b_4+b_3+2b_1$. In particular both newest inputs $a_{H-1},b_{H-1}$ have coefficient one for every $H\ge2$.

## Proof via the sampled coefficients

Use the [S and D steps](../two-run-excess/README.md#4-two-ways-to-advance) on the common all-positive path. Put $r=r_h$,
$$
 T_h=t^{-5r}A_{1^{6h-1}2},\quad S_h=t^{-15r}A_{1^{6h+2}},
 \qquad c_h=T_h(0).
$$
Here $S_h(0)=0$ and $c_h^2=\delta_h=\mathbf1_{h=1}$. The all-positive step S followed by D gives $T_{h+1}$, with the last negative digit provisional. The respective odd units $P,Q$ have scales $r,9r$ at pair indices $3h,3h+2$. Write
$$
 U(k,s)=\sum_{\ell=0}^k(-1)^{\ell+1}\binom k\ell t^{s-s/3^\ell}.
$$
Through their own scales $P=U(h,r)$ and $Q=U(h+1,9r)$. Indeed the odd sub-boundary polynomial changes by $u\mapsto1+(1-z)u$ each positive triple, starting at zero. The value after the second pair of the triple already gives the next odd sub-boundary polynomial. Expanding the geometric sum gives these binomial coefficients. The odd coefficient at the exact scale is zero by the endpoint recurrence there. Since the first positive shift is at least two thirds of the scale, $U^5=-1-(U+1)$ and $-U^{16}=U$ through that scale.

Use finite polynomials $F_h(z),G_h(z)$ with coefficients
$$
 f_i=[t^{r/3^{i+1}}]T_h,\qquad
 g_i=[t^{r/3^i}]S_h\quad(i\ge0)
$$
and zero when the exponent is nonintegral. The seed gives $F_1=1$ (shifts 3 and 1). Write
$$
 L_k(V)=\sum_{i=0}^k(-1)^i\binom ki [z^i]V.
$$
The inclusive product for the placement difference now reads
$$
 e_h=1-\delta_h-L_h(F_h). \tag{2}
$$
Indeed the product needs $[t^r]PT_h^3$, and for the $\ell$th odd term the required sample is $f_\ell$.

The two individual inclusive updates are
$$
 S_h=T_h^3+P^5T_h+(\delta_h-1)t^r\quad\text{through }r,\qquad
 T_{h+1}=S_h^9+Q^5S_h^3+t^{9r}\quad\text{through }9r.
$$
At $i\ge1$ they give $g_i=f_i-f_{i-1}$ and $[z^i]F_{h+1}=g_i-g_{i-1}$. At $i=0$ the two negative constant multipliers require $a_h$ and $b_h$. The odd corrections use the samples with index **$\ell-1$**, one place earlier than (2). Consequently, with
$$
 D_k V=(1-z)V+\sum_{\ell=1}^k(-1)^\ell\binom k\ell[z^{\ell-1}]V,
$$
we have
$$
 G_h=D_hF_h+\alpha_h,\quad F_{h+1}=D_{h+1}G_h+\beta_h,\quad
 \alpha_h=\delta_h-1-a_h,\quad \beta_h=1-b_h. \tag{3}
$$
The constants outside $D_k$ affect just the first sample. Confusing the two index conventions gives a wrong forecast already for $F_2$.

## Removing the intervening levels

For $k\ge h$, the binomial identity
$$
 L_k(D_h V)=\sum_{i=h}^k L_i(V)
$$
holds on every polynomial. On $V=(1-z)^n$, Vandermonde gives $\binom{n+k+1}{k}-\binom{n+h}{h-1}$ on the left, which telescopes on the right. These test polynomials form a basis.

Set $V_h(x)=\sum_{n\ge0}L_{h+n}(F_h)x^n$ and use $W_h$ for the same transform of $G_h$. Thus $V_1=1/(1-x)$ and
$$
 W_h=\frac{V_h+\alpha_h}{1-x},\qquad
 V_{h+1}=\frac{(W_h-W_h(0))/x+\beta_h}{1-x}.
$$
Write $V=\sum_{h\ge1}V_h(x)y^{h-1}$ and $V_0=V(0,y)$. Use the same generating convention for $\alpha,\beta,a,b,e$. Elimination gives
$$
 (x(1-x)^2-y)V=x(1-x)+y\big(-(1-x)V_0+x\alpha+x(1-x)\beta\big).
$$
Let $C=1+yC^3$ be the unique series with constant one. At $x=yC^2$ we have $1-x=1/C$. Substitution is legitimate since $x$ has zero constant. The left side vanishes, giving
$$
 V_0=C^2+(C-1)\alpha+yC^2\beta .
$$
By (2) and (3),
$$
 e(y)=\frac{yC-C^2}{1-y}+(C-1)a(y)+yC^2 b(y).
$$
In characteristic three, $C=1+yC(y^3)$, so $C=\sum_{i\in\mathcal R}y^i$. Taking $[y^{H-1}]$ proves (1).

## What remains unknown

The sparse rule isolates the remaining arithmetic in two sequences of single coefficients. Even complete knowledge of the lower levels of (3) cannot predict the next sign for freely specified inputs, since changing $b_{H-1}$ shifts $e_H$ by the same amount. Genuine Witt inputs are constrained. This observation does not rule out a simpler index law for them. The next useful target is a relation for $a_h+b_h$ or a way to compute the two inputs by selective extraction at their upper boundaries.

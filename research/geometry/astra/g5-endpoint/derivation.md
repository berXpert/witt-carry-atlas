# Recomputing the endpoint from the individual rows

I use the [origin notation and strict windows (1)–(4)](../two-run-excess/README.md#2-the-two-prefix-updates-at-zero). The main change from [the earlier extension](../g4-g5/endpoint.md) is to evaluate the last coefficients in each row **before** relating consecutive rows. In particular the weight-18 calculation here does not assume the first discrepancy of scalar tripling.

## Separate scalar endpoint calculations

Put $p=3^\ell$, $b=\pm1$. The new coefficients needed to close (2) are
$$
 [Z^{10p/3}]D_{2\ell}(b,Z)\equiv-b\quad(\ell\ge1),\qquad
 [Z^{6p}]D_{2\ell+1}(b,Z)\equiv b/3\quad(\ell\ge0).
$$
Here equivalence is modulo the additive subgroup $3\mathbb Z_{(3)}$. The last value is not a field coefficient. For the even case use the [product formula](../../../../exploration/scalar-bounds.md#avoid-negative-exponents) at $N=p^2$. In the difference of the products for $3N$ and $N$ only the factor indexed by $3p$ matters modulo $p$. Its difference $-2p/3$ multiplied by $-b/(10p/3)$ gives $b/5\equiv-b$.

For the odd case take $N=3p^2$ and $\ell\ge1$. Before multiplying by $-b/(6p)$ we need the product difference modulo $9p$. Among $N/i$ for $1\le i<6p$, only $i=3p$ has valuation $\ell$. All others have valuation at least $\ell+1$. Products using at least two distinct indices therefore have valuation at least $2\ell+1\ge\ell+2$. In the linear part the four indices $p,2p,4p,5p$ cancel modulo $9p$ by $1+1/2+1/4+1/5\equiv0$ in the field. The rest apart from $3p$ are individually negligible. Thus the difference is $-2p$ modulo $9p$, proving the claim. At $\ell=0$ the actual coefficient $28b/3$ has the same residue.

## The old row at weight 18

Consider any sequence of pairs $(1,x_i)$ for $x_i=\pm1$. Write $X_i=O_i$, $Y_i=E_i$, $r_i=3^{i-1}$ and $r=r_j$ with $j\ge3$. Orders are at least $2r_i,4r_i$ respectively, and $X_i$ has sign negative. Use signed lifts compatible with these boundaries. Let $U_j,V_j$ denote the two explicit polynomial right sides in (3), omitting the error symbols. For clarity they are
$$
\begin{aligned}
 U_j&=-t^{2r}+\sum_{i<j}(x_iX_i^4-Y_i^2)^{r/(3r_i)},\\
 V_j&=t^{4r}-\sum_{i\le j}x_i(X_i^2)^{r/r_i}
                +\sum_{i<j}(Y_i^4)^{r/(3r_i)} .
\end{aligned}
$$
My calculation gives
$$
 X_j=U_j+(2-j)t^{10r/3}\ \text{through }10r/3,\qquad
 Y_j=V_j+(2-j)t^{6r}\ \text{through }6r. \tag{A}
$$
These are corrections to polynomials. The explicit sums themselves need not vanish at their endpoints.

* In $X_j$, substituting $u_1=-t-t^2$ into $-D_{2j-2}(1,u_1)$ gives one new positive term at $10r/3$. The $2r,3r$ powers of $u_1$ have no term there. Each of the $j-1$ older odd rows contributes its fifth-power boundary with sign negative. The next powers of even rows cost at least $4r$, and the direct terms cost at least $4r$. The total is $1-(j-1)$.
* In $Y_j$ at $6r$, the direct unit gives $-1$ and the zero-base monomial is later. In $-D_{2j-1}(1,u_1)$ the fourth, fifth and sixth powers at scale $r$ contribute $0,+1,-1/3$ respectively. Indeed their integer multipliers from the first two powers are $6,-5$. This leaves $-1/3$ after including the direct unit. In the sum over $X_i$ the next power is cubic at scale $r/r_i$. Since the odd leading coefficient is $-1$, the contributions for $i=j,j-1,i\le j-2$ are respectively $+1/3,0,-1$ per row. The middle zero is the missing degree nine in $D_2$. The fractions cancel. Higher terms of old even rows start at $20r/3$. The correction is thus $-(j-2)$.

The explicit sums cube into their successors with just the newest split terms added. The corrections in (A) each drop by one. Using $X=X_j,Y=Y_j,x=x_j$, primes for the next pair, this proves
$$
\begin{aligned}
 X'&=X^3+xX^4-Y^2-t^{10r} &&\text{through }10r,\\
 Y'&=Y^3+Y^4-x'(X')^2-t^{18r} &&\text{through }18r. \tag{B}
\end{aligned}
$$
In the second line it is $X'$ itself that is squared. The $-1$ at weight 18 arises because what was the exceptional scalar row with index two is now an ordinary row with index four. This accounts for the older odd contribution without inserting it as a hypothesis.

## From weight 18 to weight 48

At the last common provisional negative sibling set $j=3H$, $R=E_j^-$, $P=t^{-2r}X=-1+p$, $T=t^{-5r}R$, $c=T(0)$. The [signed switch](../two-run-excess/README.md#4-two-ways-to-advance) gives $o(R)\ge5r$ and $o(p)\ge2r/3$. Here $c=-1$ at $H=1$, zero later.

For $x=+1$, $Y=\sigma X^2+R$ and $x'=\sigma$, expand both squares in (B). Through weight ten,
$$
 X'-X^3=\sigma X^2 R-R^2-t^{10r}.
$$
Its order is at least $9r$. At weight 16 the correction to $R^3+X^5R$ in $Y'$ is
$$
 [t^{16r}]\left(Y^4-\sigma X^3 R^2-\sigma X^3t^{10r}\right)
 =1+\sigma c^2+\sigma .
$$
Here $2=-1$ and $X$ starts negative. The omitted square starts at weight 18. This yields the single-step correction $c^2-1$.

For the double step the current choice is $x=-1,Y=R,x'=1$. By (B) the intermediate $Y'+(X')^2$ equals $R^3-t^{18r}$ through weight 18. At the next pair the signed expansion just proved applies with $\sigma=-1$ in units of $3r$. It contributes $-c^2$ at weight 48. The mixed product $(X')^5(-t^{18r})$ contributes **positive one** there because $X'$ starts negative at six. The error in the cube cannot arrive until weight 54. Thus the double-step correction is $1-c^2$.

## Direct normalized subtraction

Let $S,D$ be the two normalized outputs at scales $3r,9r$. The retained-path odd unit $Q=t^{-6r}X'$ is $-1+p^3-t^{2r}(1-p)$ through $3r$ by (B). Since $p^2$ is beyond degree $r$, we obtain
$$
\begin{aligned}
 S &= T^3-(1+p)T+(c^2-1)t^r &&\text{through }r,\\
 D &= T^9-(1+p^3)T^3+t^{2r}(1-p)T^3+(1-c^2)t^{3r}
       &&\text{through }3r .
\end{aligned}
$$
Subtracting directly gives $S^3-D=t^{2r}PT^3+(1-c^2)t^{3r}$ through $3r$.

For $1\le H<J\le M$ let $q=3^{3M+1}$, $G=3^{M-H+1}$, $r=3^{3H-1}$. Write $\Delta=t^{-5q}(A_J-A_H)$. The common prefix has $H-1$ SD blocks. After the split, both paths have $2(M-H)$ remaining steps. By [the reviewed error bound](../g4-g5/README.md#same-input-and-sufficient-precision) all subsequent local errors reach degree at least $2rG$. The additive operators on $S$ and $D$ are respectively $F^{M-H+1}(F-1)^{2(M-H)}$ and $F^{M-H}(F-1)^{2(M-H)}$, where $F(Z)=Z^3$. Thus they act on $S^3-D$ by the second operator. Higher branches cost at least $2rG$, and the lowest has positive sign. We get
$$
 \boxed{\Delta=t^{2rG/3}(P T^3)^{G/3}+(1-c^2)t^{rG}
                  \quad\text{through }rG.} \tag{C}
$$
This is the proposed endpoint in a shorter form since $-P^{16}=P$ through $r$.

**Separate check of the second term.** Only the strict part of (C) is needed. At $H=1$ the seed gives $P=-1+t^6+O(t^7)$ and $T=-1+t^2+O(t^3)$. Hence $PT^3=1+t^6+O(t^7)$, with two negative contributions at six. This gives $+t^{6L},+t^{8L}$ for $L=3^M$. At $H>1$ the seed coefficients at shifts two and three are both positive. The [integer seed check](../two-run-excess/check.py) includes degree 48. Under each normalized update (9) the two exponents are both multiplied by $\gamma$ and their signs reversed. The other Frobenius branch starts at three times the smaller one and the initial error threshold is six. The ratios to the scale decrease at every step. Thus $T$ starts with positive terms at $2\cdot3^{H-1},3\cdot3^{H-1}$. In (C) the first correction of $P^{G/3}$ has shift at least $2rG/9>L$. With $B=2\cdot3^{M+2H-1}$ this gives $-t^{B+2L},-t^{B+3L}$. Both shifts are strictly below $rG$.

## A binomial test for the actual endpoint

From [the sub-boundary recurrence (8th section)](../two-run-excess/README.md#8-reconciliation-with-the-older-endpoint-calculation), the correction polynomial for the odd row at $3H$ is $1+(1-z)+\cdots+(1-z)^{H-1}$. Indeed the diagonal starts at zero, and each positive triple changes $u$ to $1+(1-z)u$. In the last triple this odd row is already fixed after its first two pairs. Its degree-$3r$ coefficient vanishes by the endpoint recurrence, including at $H=1$. Therefore
$$
 P=\sum_{i=0}^{H}(-1)^{i+1}\binom Hi t^{r(1-3^{-i})}
 \quad\text{through }r.
$$
Hence (C) requires just $H+1$ samples, fewer when binomial coefficients vanish.
$$
 [t^{rG}]\Delta=1-c^2+
 \sum_{i=0}^{H}(-1)^{i+1}\binom Hi [t^{r/3^{i+1}}]T. \tag{D}
$$
All exponents here are integers. This separates the contribution of the common prefix from the endpoint correction. The [finite data](README.md#the-endpoint-can-vanish) give the first cancellation at $H=5$.

# One more coefficient in the placement comparison

Research extension for review, independent of the verdict on G4 and G5. Use the [same notation](README.md#same-input-and-sufficient-precision) and put $c=T(0)$, so $c=-1$ for $H=1$ and zero otherwise. My inclusive comparison is
$$
\boxed{
 \Delta=-t^{2rG/3}P^{16G/3}T^G+(1-c^2)t^{rG}+O(t^{rG+1}).
}
$$
The extra summand is a correction to the product. The product itself can contribute at $rG$. No general assertion that its endpoint vanishes is needed. All coefficients in this interval are independent of $J>H$ at fixed $H,M$.

## Closing the strict windows

Work in weights of $r=3^{j-1}$, $j\ge3$, writing $O(>a)$ for weights strictly above $a$. Put $X=O_j$, $Y=E_j$, $X'=O_{j+1}$, $Y'=E_{j+1}$, $x=x_j$, $x'=x_{j+1}$. I obtain
$$
\begin{aligned}
 X'&=X^3+xX^4-Y^2+X^5+O(>10),\\
 Y'&=Y^3+Y^4-x'(X')^2-t^{18r}+O(>18).
\end{aligned}
$$

Here are the old terms responsible for the new precision. Subtract the lower ghost difference (1) evaluated at $t^3$ from the one two indices later. Use the [scalar tripling table](../../../../exploration/tripling.md) for $\delta_k=D_{k+2}(b,Z)-D_k(b,Z^3)$. Its first possible degrees are $L_0=9,L_1=21,L_2=27$ with $L_{k+3}=9L_k$. Thus $L_{2s}\ge9\cdot3^s$ with equality only for $s=0,1$, and $L_{2s+1}\ge21\cdot3^s$. An old term at index $i<n$ costs $L_{n-1-i}o(u_i)$ in the comparison from index $n$ to $n+2$. Use supported integer lifts throughout, and additive congruence modulo $3\mathbb Z_{(3)}$ before reduction.

* At $n=2j$ the old $O_i,E_i$ cost at least 14 and 12 in current weights, respectively, from $o(O_i)=2r_i$, $o(E_i)\ge4r_i$. The initial $u_1$ costs $L_{2j-2}/r\ge21$ for $j\ge3$. The direct unit has cost at least 21. The zero-base direct monomial costs at least $3^{2j-1}/r$. The new terms are $-D_1(x,X)-D_0(1,Y)$, which give the first line including the fifth power.
* At $n=2j+1$ the old $E_i$ cost at least 28. The direct terms and $u_1$ cost strictly more than 18. The $O_i$ cost at least 18 with a tie only for $i=j,j-1$. The current $-\delta_0(x,X)$ contributes $X^9/3$ through 18. It cancels the new $-(X')^3/3$ to this precision because $X'=X^3+O(8)$, choosing lifts with the same agreement. The preceding $-\delta_2(x_{j-1},O_{j-1})$ contributes $+O_{j-1}^{27}$ at 18, which is **negative** because that odd row starts negative. The new $-D_1(1,Y)$ contributes just $Y^4$ and $-D_0(x',X')$ supplies the square and the divided term. This explains the monomial in the second line.

## The two local endpoint errors

With $x=1$, $x'=\sigma=\pm1$ and $Y=\sigma X^2+R$, $o(R)\ge5r$, let $a=[t^{5r}]R$. The first update gives $X'-X^3=\sigma X^2R-R^2+X^5+O(>10)$. The second therefore yields
$$
 Y'=R^3+X^5R+(1+\sigma)X^8-\sigma X^3R^2+O(>16).
$$
Indeed the fourth power supplies $X^8$ and the square after subtraction supplies $\sigma X^8$. The weight-16 correction is $1+\sigma+\sigma a^2$.

* For S this is $c^2-1$, the error at normalized shift $r$.
* For D retain the negative digit at $j$ and put $x'=1$. The second update gives $V=E_{j+1}^++O_{j+1}^2=R^3-t^{18r}+O(>18)$ since the retained $Y=R$ starts at weight at least five. Apply the signed update at scale $3r$ with $\sigma=-1$ and remainder $V$. Its endpoint error is $-c^2$. Substitution of $R^3$ for $V$ in the mixed term would miss $+1$ at weight 48, since $O_{j+1}^5$ starts negative at weight 30. In the cube the substitution costs at least 54. The normalized error at $3r$ is therefore $1-c^2$.

These errors keep their signs under the remaining even number of steps. Their difference is $2(c^2-1)=1-c^2$. All later errors and nonminimal transport choices cost at least $2rG$, as in the review. The substitution of $P^3-t^{2r}P^4$ for $Q$ is still valid through $3r$ before raising to $G/3$. This proves the inclusive comparison.

The [finite check](placement.txt) gives endpoint trits $2,1,1$ for $H=1,2,3$ wherever both full placements were available. At $H=4$ the local rows give trit 1 for the predicted endpoint. The latter is a prediction for $M\ge5$ without a full later word. Dropping the old odd row would change the D error by one. Simply extending the strict product without its correction already fails at $(M,H,J)=(3,2,3)$.

# Computing the words without the placement formula

The [driver](rows.cpp) works for arbitrary signed pairs $(1,x_j)$ at the origin. It uses no sibling switches, normalized S or D updates, predicted leading orders above the run bound, or comparison between placements. Its inputs are individual rows of [the integer-ghost driver](../two-run-excess/direct.cpp) at a shorter prefix. All intervals in this note include their last degree.

## A slightly longer odd comparison

At scale $r=3^{j-1}$ take $X=O_j$, $Y=E_j$, and $\mu_j=1-\sum_{i\le j} x_i$ with the representative in $\{-1,0,1\}$. For $j\ge3$ I use
$$
\begin{aligned}
 X' &= X^3+x_jX^4-Y^2+X^5+C_j t^{12r} &&\text{through }12r,\\
 Y' &= Y^3+Y^4-x_{j+1}(X')^2-t^{18r} &&\text{through }18r,\\
 C_j &= \mu_{j-2}+\frac{\mu_{j-1}-\mu_j-x_j}{3}\pmod3 .
\end{aligned}
$$
The division in $C_j$ is exact in the integers on the specified representatives. The even formula follows from the separate row count in [(A) and (B)](derivation.md#the-old-row-at-weight-18). For the odd formula the fifth power is needed as a polynomial.

Here I use the [scalar tripling table](../../../../exploration/tripling.md) for the **odd** comparison. Subtract (1) at $t^3$, with lower index $n=2j$, from (1) at index $n+2$. The old responses $O_i$ cost at least $14r$ because $L_{2s+1}\ge21\cdot3^s$. The $E_i$ cost at least $12r$ because $L_{2s}\ge9\cdot3^s$, with equality only at $s=0,1$. The terms at $u_1$ cost at least $21r$ since $L_{2j-2}/r\ge21$ for $j\ge3$. The direct terms cost at least $21r$ as well. Thus the only old terms through $12r$ are $+Y_{j-1}^9/3$ and $+Y_{j-2}^{27}$ at that endpoint. Here $Y_i=E_i$. Use lifts with the balanced leading coefficients at all run boundaries, including zero when a boundary cancels.

Expansion of the new terms $-D_1(x_j,X)-D_0(1,Y)$ gives
$$
 x_jX^4+X^5-Y^2-\frac{28x_j}{3}X^6-\frac{Y^3}{3}
$$
through the endpoint in additive congruence modulo $3\mathbb Z_{(3)}$. Combining the last two terms with the two old contributions gives $C_j$ since $28\equiv1\bmod9$. In particular the next raw odd row cannot in general be extended by simply keeping the fifth power.

## Precision invariant

Let $p=t^{-2r}X$, $u=t^{-4r}Y$. The full rows below their respective boundaries vanish by the run law. Fix an absolute nonnegative integer $B\le3r_{\rm start}$. Given both normalized rows through degree $r+B$, form the following through degree $3r+B$.
$$
\begin{aligned}
 p'&=p^3+t^{2r}(x_j p^4-u^2)+t^{4r}p^5+C_j t^{6r},\\
 u'&=u^3+t^{4r}u^4-x_{j+1}(p')^2-t^{6r}.
\end{aligned}
$$
This target is at most $6r$, so the displayed scalar windows suffice. Cubes read through $r+\lfloor B/3\rfloor$. The terms shifted by $2r$ use at most $r+B$, and those shifted by $4r$ need at most $B-r$ when present. The new square is taken only after computing $p'$ through the target. The same invariant now holds at scale $3r$, without needing high unknown coefficients in later steps. This is why increasing the starting precision by a **fixed absolute** number of degrees works over several updates.

For $M=2,3,4,5$ we start at $j=3M-2$, four pairs short of $m=3M+2$. Take $q=3^{m-1}$ and $B=q/27=3r_{\rm start}$. The shorter words have lengths $2j-1,2j$ with inclusive integer-ghost cutoffs $6r_{\rm start},8r_{\rm start}$. The final polynomial is determined from degree zero to $5q+B$ inclusive. The stored raw row begins at $4q$. Every coefficient from $4q$ through $5q-1$ is checked for vanishing. The discarded lower range is justified by the run law. At $M=5$ the inputs have lengths 25 and 26 and cutoffs 3,188,646 and 4,251,528. This computes each of the five 34-digit words through degree 216,827,928 without constructing the high-degree integer ghosts.

## Arithmetic and independence

Rows use one byte per trit. Cubes use exponent tripling. Products are exact GMP convolutions after removing constant terms and skipping known leading zeros. A convolution with $n$ retained positions has nonnegative packed coefficients bounded by $4n$. The driver asserts $n<2^{30}$ before using 32-bit slots. No carry can enter the retained range. Constant cross terms are handled separately. The parameter guard $m\le17$ is the tested limit of this implementation.

The full-word replay is independent of the profile formula as a computation. It shares the raw pair identities, particularly the weight-18 coefficient. Consequently a match does not independently prove that coefficient. The separate scalar count, integer-ghost controls for both updates, and previously stored full ghost rows through total 26 test that dependency. The 34-digit run is a hybrid exact calculation with these mathematical inputs. It is not a second implementation of the full integer-ghost calculation at that length.

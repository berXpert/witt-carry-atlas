# Where the six comes from in ternary Witt addition

## Result

Read the interior word $w$ from low to high index, with $2=-1$. Write $U(w)$ for the last coordinate in $(1,w,0)+[t]$ over $\mathbb F_3[t]$, keeping $t$ formal. Set
$$
A=U(w),\quad B=U(w0)-U(w),\quad d=\operatorname{ord}_t A,\quad e=\operatorname{ord}_t B .
$$
The [06.3 results](../../lean/STATUS.md#milestone-063-results) include exact tests for the exceptional step. [Milestone 07](../../lean/STATUS.md#milestone-07-results) verifies the analytic reduction by the [shorter proof route and tie witnesses](../../exploration/tie-spectrum.md). The original stronger family estimates below are not required by that proof. The finite certificate remains a separate task for 08.

**Analytic reduction.** Call a step exceptional for this note if a word $w$ ending in a nonzero digit has
$$
 d(w)=e(w)=h,\qquad d(w0)\ge 3h/2.
$$
Up to but excluding the first such step, every prefix satisfies $e<2d\Rightarrow 6\mid e$. At the first such step, $h=3p$ where $p$ is even and the word immediately before $w$ ends in a nonzero digit with pair $(p,2p)$. From the step onward every second order is at least $3h$.

**Finite consequence for words of arbitrary length.** Combining this with the order graph through 243 and a short polynomial calculation gives
$$
 e<2d,\quad e<756 \quad\Longrightarrow\quad 6\mid e.
$$
The endpoint 756 itself is a multiple of 6. It is a lower bound on the size of the remaining problem, not a predicted failure. We do not prove that every exceptional step is impossible.

For instance, the path $101\to1011\to10110\to101101$ has pairs $(4,8),(12,12),(13,36),(26,36)$. The zero raises 12 to 13, below the critical value 18. The 36 comes from tripling 12. Reading either unit at the last word transfers 36 into the first order.

## 1. A carry estimate with a larger range of agreement

Here are details of the analytic reduction. They also explain why a rise on a zero cannot be ignored.

Write $P_i(z)=z^{3^i}/3^i$, $F_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i$, and $f_{b,i}=F_{i+1}(b,z)-F_i(b,z)$. We compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. In particular a coefficient of negative 3-adic valuation must be retained. Powers are evaluated on integral lifts, never on arbitrary classes of fractions.

If $n$ is the next index, the normalized ghost residual is
$$
 R_j=P_{n+j}(t)-\sum_{i<n} F_{n+j-i}(b_i,U_i)
$$
where $b_i$ is the old digit, $U_i$ the change, and $b_0=1,U_0=t$. Put $a_0=R_0$ and $a_i=R_i-R_{i-1}$ for $i>0$. The ordinary Witt ghost equations give $a_0=A$ modulo 3. Changing an integer lift by $3z$ changes its $3^r$-th power by a multiple of $3^{r+1}$, so the formulas are independent of lifts. Initially $a_i=f_{0,i}(t)-f_{1,i}(t)$. Subtracting consecutive equations gives
$$
 a'_i=a_{i+1}-f_{b,i}(A),\qquad B=a_1-P_1(A),\qquad
 A'=\begin{cases}A+B&b=0,\\ B-bA^2&b=\pm1.\end{cases}
$$

Use two families of rows $X_k=a_{2k}$ and $Y_k=a_{2k+1}$. Divide orders by $3^k$ in each family. Let $x=d$ and $y=\operatorname{ord}a_1$. Since $P_1(A)$ has order $3x$, the comparisons of $y$ to $2x$ and to $3x/2$ agree with those for $e$, and $y=e$ below $3x$. Say a family agrees below $s$ when successive rows satisfy $Z_{k+1}(t)=Z_k(t^3)$ in degrees strictly below $3^{k+1}s$. A bound on a family is always in normalized degrees. “Positive evens” and “positive odds” mean the corresponding families restricted to $k\ge1$.

The shifted terms before corrections are $Y_k$ and $X_{k+1}$, with orders scaled respectively by 1 and 3. For a unit, the even and odd corrections start at $2x,4x$ with coefficients $-b,b$, respectively. They agree below $3x,6x$. For a zero the correction orders are $3^k x$ and $3^{k+1}x$, respectively.

**Verification of the unit estimate.** In the scalar variable $z$ set $N_{2k}=3\cdot3^k$, $N_{2k+1}=6\cdot3^k$. We claim
$$
 f_{b,j+2}(z)= f_{b,j}(z^3) \quad\text{in degrees below }3N_j.
$$
For $j=0$ this follows by expansion through degree 8. For $j\ge1$ the coefficient of $z^\ell$ in $F_j$ is
$$
 b^{3^j-\ell}\frac{(-1)^{\ell-1}}{\ell}
 \prod_{i=1}^{\ell-1}(1-3^j/i).
$$
For $\ell<N_j$ only the linear part of the difference of the products matters. Indeed the sum of the valuations of any three distinct denominators (including $\ell$) is at most $3k$ for $j=2k$ and $3k+1$ for $j=2k+1$. In the odd case only one can be a multiple of $3^{k+1}$. Subtracting these bounds from $2j$ gives at least 1, and each extra factor costs no negative valuation. This applies equally at $j+2$. The coefficient of the difference therefore equals the displayed prefactor times $-2\cdot3^j\sum_{i<\ell}1/i$ in our comparison. At the higher level the nonmultiples of 3 in the exponent vanish, since the largest denominator valuation in that sum is at most $k+2<j+2$. At exponent $3\ell$ the harmonic sum is one third of the old sum plus a 3-integral remainder, which vanishes after multiplication since $j+1>v_3(\ell)$. The signs match. This proves the claim. The leading orders now follow from $f_{b,0}$ and $f_{b,1}$ by tripling. Substitution uses $A(t)^3\equiv A(t^3)$ modulo 3 and lift invariance.

## 2. Induction before an exceptional step

We maintain four types. Agreement is always strict below the indicated bound, so no assertion is made at an endpoint.

* **R**, after a unit. Set $m=\min(x,2y/3)$, $n=\min(y,2x)$. Both families have lower bounds $m,n$ and agree below $3m/2,3n/2$, respectively. Thus if $x=m$ the entire even family starts at $x$ with the same coefficient. If $x>m$ the entire family starts strictly above $m$. The same statements hold for $y,n$ and the odd family.
* **C**, initially and after ordinary zeros. The positive evens have order at least $3x/2$ and agree below $2x$. All odds have order at least $3x$.
* **E**, after a zero from R with $y<3x_{\rm old}/2$. Put $h=y_{\rm old}$. Positive evens start at $h$ and agree below $3h/2$. All odds have order strictly above $2h$. All odds also have order at least $3\min(x,h)$. Here $x<3h/2$ until an exceptional step.
* **O**, after a further zero from E with $h<x<3h/2$. Positive evens have order at least $3h$. All odds start at $3h$ and agree below $3x$.

The initial state meets C by the scalar estimates. The following checks include the induction of the row estimates.

**Reading a unit from R.** If $y\ge2x$ the new first order is $2x$ unless the leading terms cancel, when it is higher. The new odd order is $3x$. If $3x/2\le y<2x$, the new orders are $y,3x$. If $y<3x/2$, the new orders are $y$ and strictly above $2y$, since the positive evens were strictly above $2y/3$. In these comparisons the even terms are compared at $2x$ and the odd terms at $4x$. In each case $m'\le n$ and $n'\le3m$, hence the old agreements pass to the shifted rows. The correction agreements suffice since $m'\le2x$ and $n'\le3x$. This gives R even at a cancellation.

**Reading a unit from C.** The orders are $2x,4x$. The old odds vanish below $3x$, and the shifted positive evens agree below $6x$. These are exactly the required comparison ranges.

**Reading a unit from E.** If $x\le h$ the new first order is $2x$. The odd order compares $3h$ to $4x$, with a possible increase at equality. Thus $m'=2x$ and $n'=\min(3h,4x)$. If $h<x<3h/2$, the new orders are $2x,3h$, with $m'=2h,n'=3h$. In both cases the old odds vanish below $3\min(x,h)$ and shifted positive evens agree below $9h/2$. The correction agreements suffice.

**Reading a unit from O.** The orders are $2x,4x$ because $3h>2x$ and $9h>4x$. The odd agreement below $3x$ and positive even lower bound $3h>2x$ give the needed comparisons.

**Reading a zero.** From R with $y\ge3x/2$, the first order stays $x$. The shifted positive evens have bound $n\ge3x/2$ with agreement below $3n/2\ge2x$. The shifted odds have bound $3x$. Positive even corrections start at or above $3x$, and odd corrections at or above $3x$, giving C. From C, a zero preserves C by the same bounds.

From R with $h=y<3x_{\rm old}/2$, the positive evens inherit the odd leading term at $h$ and agreement below $3h/2$, since $3x_{\rm old}>2h$. The old evens agree below $h$, so the shifted odds vanish below $3\min(x_{\rm old},h)$ and start strictly above $2h$. When $x_{\rm old}< h$, the new $x$ equals $x_{\rm old}$. When $x_{\rm old}\ge h$ the claimed $3h$ holds and $x\ge h$. The only way to have $x>h$ is $x_{\rm old}=h$ and cancellation. Stop the induction if $x\ge3h/2$.

From E with $x\le h$, a zero gives C with unchanged $x$, as shifted positive evens start strictly above $2h$ and odds at or above $3x$. From E with $h<x<3h/2$, a zero preserves $x$. Positive evens have bound $3h$. The shifted odds start at $3h$ and agree below $9h/2$, with the first correction at $3x$, giving O. A further zero gives C because $3h>2x$.

### The factors 2 and 3

Induct simultaneously on two assertions in R.

1. When $y\ge3x/2$, $x$ is even.
2. When $y<2x$, $6\mid y$.

In C, E and O we have $e>2x$, and in E and O the parameter $h$ is a multiple of six by assertion 2 at entry. From C or O a unit doubles the first order and produces a tie. From E the first order doubles, and any second order strictly below the new square threshold is $3h$. From R with $y<3x/2$ the new first order is $y$, divisible by six, and the second is above the threshold. In the remaining R cases the new second order is $3x$ with $x$ even. The first order either doubles, inherits a multiple of six, or jumps above $2x$. In this last case $3x$ is strictly below three halves of the new first order, so assertion 1 is not required there. This closes the induction.

An equality of first and second orders in R can only follow the last jump. Indeed the E transition gives $2x<3h$ when $x>h$ and the other noncancelling cases also give the second order strictly larger than the first. Hence the first exceptional step must be preceded by
$$
 (p,2p)\ \xrightarrow{\ b\ }\ (3p,3p)\ \xrightarrow{\ 0\ }\ (D,e'),\qquad D\ge9p/2,
$$
where $p$ is even and $b$ cancels. At the last word all positive rows have **actual**, unnormalized order at least $3h$ with $h=3p$, by the bounds just proved on entering E. This includes $a_2$ at degree $3h$. Every later first order stays at least $3h/2$, and every later positive row at least $3h$, by the shift and the scalar correction bounds. Thus every subsequent $e$ is at least $3h$ as well.

## 3. Checking the remaining finite cases

The earlier paired graph is supplied as pairs243.txt, with code for rebuilding it. Each row gives capped $d,e$ and three zero-based successor indices. Label 244 means strictly above 243. In particular, a pair of overflow labels does not certify equality. The graph tracks all finite words and is not a sample of short words.

The program audit.py considers every vertex accessible by a final unit. For equal orders $h\le243$ it finds
$$
 h\in\{12,24,36,48,60,72,96,108,120,144,156,168,180,192,216,240\}.
$$
Of 68 such vertices, 65 have the zero successor's first order recorded exactly. They all satisfy the strict bound, with maximum recorded ratio $125/96$. Three vertices have overflow on that successor. The program traces **all** incoming paths of five digits to these three. Every path ends in $0b0bb$ with the same unit $b$ throughout. There are no shorter paths to these vertices from the initial vertex.

Consequently the word including the final zero is $v0^g b0bb0$ for a word $v$ ending in a unit, $g\ge1$. There is no all-zero initial alternative. Put $m=d(v)$ and $r=e(v)/m$. The graph checks $h=12m$ and gives the following possibilities.

| Gap | Pairs at $v$ |
|---|---|
| $g=1$ | $(16,32),(18,36),(18,42),(18,45),(20,30),(20,36),(20,40)$ |
| $g\ge2$ | $(20,24),(20,30),(20,36),(20,40)$ |

For the longer gaps the code takes the full transitive closure of predecessor zero edges. For the one-zero case with $r=2$ the graph additionally certifies $d(v0bb0)<8m$ for each relevant predecessor and sign. No choice of a single representative word is used.

### Resolving overflow by a block identity

Assume we are considering the first exceptional step, so all earlier words meet section 2. Simultaneous sign reversal of the incoming rows and unit digits negates all responses. We may therefore write $b=1$ in the calculation. At $Z=v0^g$ write $x=A$, $j=B$, $u=a_2$, $v_3=a_3$. In this subsection $x$ is a series and $O_c$ denotes order at least $cm$. In all cases $\operatorname{ord}x=m$.

For $g=1$ the odd leading row of the original R gives $u$ of exact order $3rm$ for $r\le2$ and order strictly greater than $6m$ otherwise. This uses the zero correction of order $9m$ in row 2. The even agreement in R gives $a_2(v)=A(v)^3+O_{4.5}$ and $a_4(v)=A(v)^9+O_{13.5}$ in those ranges. Subtracting divided cubes in the zero update gives
$$
 j=x^3+O_{\min(4.5,2+r)},\qquad v_3=x^9+O_{\min(13.5,9r)}.
$$
Here cubing the difference between $x$ and $A(v)$ multiplies its degree by 3 in the field. The bound on row 4 at $Z$ is $\min(9r,18)m$ and on row 5 it is at least $27m$.

For $g\ge2$ the smallest input ratio is $6/5$. The old positive even orders in R are at least $0.8m$ in normalized units and the old odds at least $1.2m$. The first zero leaves $d=m$ and gives $e\ge2.4m$ by the shift. The second zero therefore gives $\operatorname{ord}j>3m$ by comparing the old row 3 of order at least $3.6m$ with the difference of divided cubes. At $Z$ the rows 2, 3, 4, 5 have bounds $7.2m,10.8m,21.6m,32.4m$ respectively by the two shifts. These bounds persist under further zeros since the higher old bounds increase and zero corrections in these rows begin at $9m,27m,81m,243m$. The same divided cube comparison preserves $\operatorname{ord}j>3m$.

Set $D_i(z)=f_{1,i}(z)$ and define
$$
 V=j-x^2,\quad c=u-D_1(x)-P_1(V),\quad X=V+c.
$$
These are the response after 1, its zero change, and the response after 10. Their orders are $2m,4m,2m$. After 10 the new zero change $J$ and row 2, denoted $U_2$, satisfy
$$
 J=v_3-D_2(x)+(V^3-X^3)/3+O_{12},\qquad
 U_2=a_4(Z)+x^{12}+x^{15}+O_{16}.
$$
The omitted $P_2(V)$ starts at $18m$. In particular $J=-x^6+O_8$, $U_2=O_{12}$ and row 3 after 10 starts at or above $18m$. Define
$$
 L(x,j,u)=u+x^5-x^7-x^4j-x^2j-j^2-x^6 .
$$
Expanding the response after 110 at $Z$ gives $L(x,j,u)+O_8$. Indeed the second unit gives $c-V^2$, then zero adds $v_3-D_2(x)-D_1(V)-P_1(c-V^2)$. At the state after 10 the corresponding result is
$$
 U(Z10110)=L(X,J,U_2)+O_{16}.
$$
The expansions combine fractional terms before reducing. For example the degree-six denominator in $D_1(x)$ cancels against the pure cube in $P_1(V)$, and $c^3/3$ in the formula for $J$ is beyond the needed range. The formulas also show integrality of $u$ below weight 8 and $v_3$ below weight 12, since $c,J$ are integral there. The polynomial checks are in blocks.py. In the following comparisons $a_4(Z)$ has order strictly higher than the degree needed.

* For $g\ge2$, the expansion below weight 14 is $x^{13}-v_3x^4-jx^{10}+j^3x^4$. Only $x^{13}$ contributes at weight 13.
* For $g=1$ and $r=3/2,9/5$, the weights for $u$ are $4.5,5.4$. Through weight $8+3r$ the expansion is $ux^8$ for the first case. For the second it is $ux^8+(x^3-j)x^{10}+(j^3-v_3)x^4$. The last two terms are higher by the agreement estimates. The order is $(8+3r)m$.
* For $g=1$ and $r\ge2$, $j=x^3+O_4$, $u=O_6$, $v_3=j^3+O_{12}$. The expansion is $(x^8-x^9)L(x,j,u)+O_{16}$. If $r=2$, the graph bound on $d(v0bb0)$ makes the order strictly below $16m$. For $r>2$, $j-x^3$ starts strictly above weight 4 and $u$ strictly above 6, so $L$ has leading term $-2x^6$ of weight 6, giving order $14m$.

Every case is strictly below $16m<18m=3h/2$. This closes the three overflow cases.

### Final bound

The first exceptional step would therefore have $h>243$. Since $h=3p$ and the graph has no unit-ending pair $(82,164)$ or $(83,166)$, it requires $p\ge84$, $h\ge252$. By section 2 any failure at that step or later must have $e\ge756$.

Consequently, the first time any odd order $N$ with $1<N<756$ appears along a path, it must be created by cancellation. A unit without cancellation can only double the old order or copy a smaller $e$, and a zero without cancellation can only keep the order or copy a smaller $e$. A copy giving $N$ would have $e=N<2d$, impossible in this range. The remaining options are a cancelling unit at $e=2d$ and a cancelling zero at $e=d$. The input order $d$ in either case is even, since it lies below $N$ and a previous exceptional step would already force $e\ge756$. For the unit case use assertion 1 in R, and for the zero case use assertion 2. This does not exclude an odd target created by a higher coefficient.

This leaves a concrete unrestricted question. At a unit-ending tie $(p,2p)$ with cancelling digit $b$, if $d(wb)=3p$, must $d(wb0)<9p/2$? A positive answer suffices. An example reaching that threshold alone would not disprove divisibility.

## 4. Reproduction

Run Python 3 with SymPy and assertions enabled in the extracted directory.

~~~sh
python3 audit.py
python3 blocks.py
python3 examples.py
~~~

The last script independently computes the small examples by the original integer ghost equations. To rebuild the earlier graph with GNU C++17 on Linux, run bash rebuild.sh with several GB of RAM. The rebuild is optional for verifying the new deductions against the supplied graph. The graph construction and the precision retained at each branch are described in graph-method.md. The compressed graph keeps all continuations under every digit, not just the list of observed order pairs.

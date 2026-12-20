# Insertion, the degree-16m coefficient and a period of three

[Follow-up on the two-unit family](two-units.md)

[Original question](insertion.md) · [07 dependencies](tie-spectrum.md) · [Symbolic check](insertion_identity.py) · [Signed scan](insertion_scan.cpp) · [Audit](insertion_audit.py) · [Laurent experiment](insertion_laurent.py)

**Research proof on paper, pending independent review.** This uses the verified results through 07. The conclusions below have not been formalized. The finite tests are independent of the argument. Safety means that no exceptional zero edge has yet been crossed. No assertion that all words are safe is needed here.

## Result and remaining question

Take a safe prefix Z, empty or ending in zero, and fix a unit $b=\pm1$. In $\mathbb F_3[X]$ write

$$
 x=A(Z),\quad Y=A(Zbb0),\quad T=A(Zb0bb0),\qquad m=o(x),\quad t=o(Y).
$$

The calculation gives the following **equivalence on safe inputs**.

$$
 \boxed{T\text{ and } Y^3+x^8Y\text{ have the same first term}
 \quad\Longleftrightarrow\quad t<8m.}
$$

For $t<8m$, the order is $\min(3t,8m+t)$. The sign of Y is preserved except at $t=4m$, where it reverses. For $t>6m$ there is more information, including the endpoint.

$$
 \boxed{T\equiv(x^8-bx^9)Y+bX^{16m}\pmod{X^{16m+1}}.}
$$

Thus an input with $t=8m$ would change the predicted coefficient by b, possibly cancelling it. An input with $t>8m$ would give order exactly $16m$. Neither kind of input has been found. Below we reduce a shortest safe failure to three possible histories, all with $6\mid m$.

## What happens under repetition

Set $Z'=Zb0$ and $x'=A(Z')$. Then $Z'$ is safe and $o(x')=2m$. Indeed [Safe.high](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) gives $d(Zb)=2m$. The unit scale update gives $Q(Zb)=P(Z)>2m$ by [zeroClass](../lean/WittCarryAtlas/Ternary/DivisibilityScales.lean), so $e(Zb)>2m$. The zero preserves depth and cannot be exceptional.

As long as $t<8m$, the ratio $r=t/m$ therefore evolves by
$$
 r' = \min(3r/2,4+r/2).
$$
It stays below 8. It reaches the upper branch in finitely many steps. From $r\ge4$ onward the integer deficit $8m-t$ is unchanged. From $r>7$ onward the Laurent series
$$
 L(Z)=\frac{Y}{x^8}
$$
has a fixed principal part and its constant coefficient advances by b at every step. In fact $x'=-bx^2+O(X^{3m})$ in this range. Writing $\delta=8m-t<m$, the relative error in $(x')^8/x^{16}$ starts at m, later than the pole of order $\delta$. Dividing the endpoint identity gives
$$
 L(Z')-L(Z)-b\in X\mathbb F_3[[X]].
$$
Here $x^{16}$ has coefficient 1 at $16m$. The constant coefficient has exact period three, even though the response orders keep growing. This calculation makes no assertion about the positive-degree coefficients.

**Two explicit families.** For the empty prefix $A=-X-X^2$ and $Y$ starts with $-X^5$ for either digit, by the [small witnesses](../lean/WittCarryAtlas/Examples/SmallWords.lean) and the zero rule, or direct ghosts for the other sign. Iterating gives, for every $i\ge0$,
$$
 d((b0)^i)=2^i,\qquad A((b0)^i bb0)=-X^{2^{i+3}-3}+\text{higher terms}.
$$
For a direct base check, the two integral-ghost evaluations at $i=2$ give the following Laurent expansions through exponent zero. The translation then determines every subsequent constant, since $m=4>3$ already.

| b | Fixed negative powers from $i=2$ | Constant at $i=2,3,4,5,6$ |
|---|---|---|
| 1 | $-X^{-3}-X^{-2}-X^{-1}$ | 2, 0, 1, 2, 0 |
| 2 | $-X^{-3}+X^{-2}-X^{-1}$ | 0, 2, 1, 0, 2 |

## Derivation

Normalize the chosen b to 1 by multiplying all input coordinates and appended digits by b. The normalized recurrences commute with this sign change. Undo it at the end. Use weights in units of m, so a subscript 4 indicates degree $4m$. The symbol $O_k$ includes weight k. Write $a_i$ for normalized difference ghosts, $P_i(f)=f^{3^i}/3^i$ for divided powers, and $D_i$ for the unit scalar difference. Comparisons of rational rows use the additive subgroup $3\mathbb Z_{(3)}$. Combine the divided powers before passing to the field. The expressions for B and C always denote actual Witt coordinates.

At Z let $j=B(Z),\ g=C(Z),\ v=a_3(Z),\ R=a_4(Z),\ S=a_5(Z)$. We use
$$
 a_1=j+P_1(x),\qquad a_2=g+P_1(j)+P_2(x).
$$
Integral lifts with the stated zero coefficients are available by 05.1. Use [the five comparisons](../lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean) with their **strict** limits. In particular when $P(Z)=4m,Q(Z)=2m$, the comparisons of rows 2 to 4 and 3 to 5 hold below weights 18 and 27 respectively. The operator in these comparisons is substitution $X\mapsto X^3$, denoted $\phi$. On an integral polynomial it reduces to cubing over the field.

### 1. Input bounds from the preceding word

Write $Z=w0$. Let $a=A(w), H=B(w)$ and $h=e(w)/m$. Then $x=a+H$ and
$$
 j=C(w)-aHx,\qquad
 a_i(Z)=a_{i+1}(w)+P_i(a)-P_{i+1}(a)
$$
in the row comparison. The empty Z is handled separately below.

**One zero after a unit, $q=3h\le4$.** Safety and the zero rule give $2<q$ and $o(a)/m\ge\min(1,h)$. The stem is in the low R range since $2e(w)<3d(w)$. By [stateR.zero](../lean/WittCarryAtlas/Ternary/CarryZeros.lean), Z has state E with parameter $e(w)$. This gives equal leading signs on rows 2 and 4 at weights q and $3q$, with v and S vanishing through $2q$ and $6q$. The stronger zero estimate gives j weight at least $\min(3,q)$. These are exactly the inputs of the [low and equality calculation](insertion.md#a-calculation-below-and-at-the-crossing). Thus $t/m=q$ and the sign of Y is that of H. The long sign is unchanged below 4 and reversed at 4. In particular this argument accepts a first-zero rise at Z as long as Z is safe.

**One zero after a unit, $q>4$.** Now $d(w)=m$, $P(w)/m=\min(3,2h)$ and $Q(w)/m=\min(2,h)$. Put $s=j-x^3$ and $f=v-j^3$. In the following estimates all orders are weights.
$$
\begin{aligned}
 o(s)&\ge\min(2+h,4.5),\quad o(g)\ge\min(q,9),\\
 o(f)&\ge\min(6+3h,13.5),\quad o(R)\ge\min(3q,18),\quad o(S)\ge27.
\end{aligned}
$$
For the first estimate, row 2 at w agrees with $\phi a$ below $\min(4.5,3h)$. Removing $P_1(H)$ and $P_2(a)$ respects this strict range. Now apply the displayed formula for j. For g, row 3 at w agrees with $\phi a_1(w)$ below $4.5\min(2,h)$. The term H gives $H^3$ and all the divided powers in this comparison and the zero shift start at or above weight 9. In particular g agrees with $H^3$ through weight 6. Row 4 at w agrees with $\phi a_2(w)$ below $4.5\min(3,2h)$, hence v agrees with $a^9$ below $\min(13.5,9h)$. Comparing with $j^3$ gives the stated bound on f. The bounds on R and S follow by the comparisons at Z.

**Another zero, so w is empty or ends in zero.** Here $d(w)=m,h>2$, $P(w)>2m$ and $Q(w)>4m/3$ by the safe zero classes. Thus $o(j)>2$, $o(g)>6$, $o(R)\ge18$, and $o(S)>18$. Indeed row 3 at w vanishes through 6 by the comparison with row 1. Row 4 at w agrees with $\phi a_2(w)$ below $4.5P(w)/m>9$. Up to and including weight 4, $a_2(w)$ agrees with j because $h>2$. In particular $o(f)>9$. If $o(j)\ge3$, then $P(w)\ge3m$. Otherwise the E alternative with $P(w)<3m$ would give row 2 exactly at $P(w)$, forcing j earlier. In that case $o(f)>12$ by the same comparison. These arguments give $o(v)>6$ and the claimed S bound by shifting from v.

**Empty Z.** The initial scalar formulas give $o(j)=4,o(g)=6,o(v)\ge12,o(R)\ge18,o(S)\ge27$. Thus $s$ has weight 3 and $o(f)>9$. For $Z=0$, $j$ starts later than 3 by the zero formula at the empty word. In both cases $t=5m$.

### 2. The transfer calculation for the upper branch

Here $q>4$ or Z is in the other two cases. We have $o(j)>2$, $o(g)>4$, $o(v)>6$, $o(R)\ge12$, $o(S)>18$. When $o(j)<3$, $o(g)>6$ and $o(R)\ge18$. Let $V=j-x^2$, $B_1=B(Z1)$ and $x'=V+B_1$. The [exact unit formula](../lean/WittCarryAtlas/Ternary/UnitResponse.lean) and two ghost shifts give
$$
\begin{aligned}
 B_1&=g+x^4+x^5-x^7-x^8+x^2j^2-x^4j,\\
 Y&=B_1-V^2+v-D_2(x)-D_1(V)-P_1(B_1-V^2),\\
 j'&=v-D_2(x)-V^2B_1-VB_1^2-P_1(B_1)-P_2(V),\\
 a_2(Z10)&=R-D_3(x)+P_2(V)-P_3(V),\\
 a_3(Z10)&=S-D_4(x)+P_3(V)-P_4(V).
\end{aligned}
$$
Here $j'=B(Z10)$ and $V,B_1$ have weights 2 and 4. The last two rows have weights at least 12 and 18. Since $o(j')\ge6$, $g'=C(Z10)$ agrees with $R+x^{12}+x^{15}$ through 16. The divided powers omitted here start at 18 or later.

Write $F(x,j,g)=g+x^5-x^7-x^4j-x^2j-j^2-x^6$. For $o(j)\ge3$ the short expansion through 8 is $Y=F+x^2j^2+O_{>8}$. In particular the $-x^8$ from $B_1$ cancels the leading term of $-D_1(V)$. For $2<o(j)<3$ we need only the leading term $-x^2j$. Apply the through-8 expansion at the doubled scale to get T through 16.

The [symbolic checker](insertion_identity.py) uses the following three truncations. The first two verify the earlier transfer in the ranges needed here. The third keeps the new endpoint.

* If $2<\lambda=o(j)<3$, then $v=j^3$ up to an error of weight $>9$ and its multiplier has weight at least 4. At base weights $(1,2,6,6)$ for $(x,j,g,v)$ the terms below 13 after substitution are $j^6+j^4x^4-jx^{10}$. Only the last survives first, at $10+\lambda$. Thus $t/m=2+\lambda$ and the leading sign transfers.
* If $o(j)\ge3$, write $\sigma=o(s), \nu=o(g), \tau=o(f), \rho=o(R)$. The [defect calculation](insertion.md#the-overflow-cases) remains valid with actual g down to weight 4. Below 16 the error $T-(x^8-x^9)Y$ has weight at least
$$
 \min(16,\rho,4+\tau,8+2\sigma,6+\sigma+\nu,12+\sigma,10+\nu).
$$
For $4<q<6$, $\sigma>q-2$, so g leads Y at q and this bound exceeds $8+q$. For $o(g)\ge6$ and $3\le\sigma<4$, $-x^2s$ leads at $2+\sigma$ and the bound exceeds $10+\sigma$. The remaining case is $\sigma\ge4,\nu\ge6,\tau\ge12,\rho\ge18$. Then $t\ge6m$ and the bound reaches 16.
* At this last boundary the full error **through** 16 is
$$
 s^2x^8-sgx^6-sx^{12}+gx^{10}-fx^4+x^{16}.
$$
In this expansion the degree-12 coefficient of $D_2$ is $1931540/3$. Combine it with $B_1^3/3$ using $B_1=x^4+O_5$ before reducing. Their sum at that degree contributes $1931541/3$ times $x^{12}$ before the minus sign. Reducing the separate fractions would be invalid.

Let $\alpha=s_4,\gamma=g_6,\epsilon=f_{12}$. The short coefficient at 6 and the error at 16 are respectively
$$
 1+\gamma-\alpha,\qquad
 \alpha^2-\alpha\gamma-\alpha+\gamma-\epsilon+1.
$$
When $t>6m$, $\gamma=\alpha-1$ and the second expression becomes $\alpha-\epsilon$. If w ends in a unit then $h\ge2$ and, with $\beta=H_2$, we have $\alpha=-\beta,\gamma=\beta,\epsilon=-\alpha$. The last equality follows from $v=a^9$ through 12 and $x^9=a^9$ through 12. A rise forces $\beta=1$, giving error 1. Otherwise $\gamma=\epsilon=0$, so $\alpha=1$ and the error is again 1. Undoing the sign normalization proves the displayed endpoint formula.

### 3. Tracing the possible failures

The short order itself has a simple test in the original signs.

* For $Z=w0$ with w unit-ending, $\min(t,6m)=\min(3e(w),6m)$. Below $6m$ the first sign is the sign of $B(w)$. At or above $6m$ the degree-$6m$ coefficient is $b-[X^{2m}]B(w)$, so $t>6m$ exactly when b is the cancelling digit at w.
* For $Z=v00$ with $D=d(v)$, $\min(t,6m)=\min(2m+3D,6m)$. Below $6m$ the first sign is that of $A(v)$. When $3D\ge4m$ the coefficient at 6m is b, plus the sign of $A(v)$ if $3D=4m$.

For the second test, write $w=v0$. If $D<m$ this is a first-zero rise, $e(v)=D$, and the E mark at w gives j weight $3D/m<3$. Otherwise $e(v)\ge m$ and $Q(v)\ge m$. Through weight 4, the comparison at v yields $C(w)=B(v)^3$ since the divided powers are later. Thus $j-x^3=-A(v)^3$ through 4. Substitution gives the test.

Now suppose $t\ge8m$. Whenever $Z=Pb0$ with P empty or zero-ending, strip the final b0. The shorter prefix must already have reached its own threshold, since the order formula below the threshold maps strictly below the next threshold. The depth halves. A shortest remaining case must have one of these origins.

| Form of Z | Necessary condition | Consequence |
|---|---|---|
| $pa0$, p unit-ending | $pa$ tied, hence $2e(p)=3d(p)$ by [the unit table](../lean/WittCarryAtlas/Ternary/RunTransitions.lean) | $m=e(p)$, so $6\mid m$ by [07](../lean/WittCarryAtlas/Ternary/SixDivides.lean) |
| $pa0$, p empty or zero-ending, $a=-b$ | $pa$ tied with trigger b. The leading contribution of $C(p)$ must occur at $4d(p)$ to change the trigger from a | $p=v0$, $3e(v)=4d(p)$, hence $18\mid m$ |
| $v00$ | $3d(v)=4m$ and the sign of $A(v)$ is $-b$ | $e(v)=m<2d(v)$, hence $6\mid m$ |

For the middle row, $d(pa)=2d(p)$ and $B(pa)=C(p)+aA(p)^4$ through degree $4d(p)$. The empty prefix has C order 6. For $p=v0$, a zero-ending v gives C order above $4d(p)$ by the zero bounds. A unit-ending v gives C order $3e(v)$ if this is at most $4d(p)$, and strictly above otherwise, by the same low E mark and higher comparisons as in step 1. Thus $e(v)=4d(p)/3>d(p)$ forces $d(v)=d(p)$ by the zero rule. Then $6\mid e(v)$ implies $9\mid d(p)$ and $m=2d(p)$. In the last row, $d(v0)=m$ since v0 is safe and its next zero preserves depth.

Reinserting b0 doubles m each time. Consequently **every safe prefix of depth not divisible by six satisfies the signed insertion law** by this argument. Divisibility by six is only a necessary condition for a failure. The three remaining histories and unsafe inputs are open.

## Reproduction

From the repository root, with Python 3, SymPy, GMP and a C++17 compiler, run the following. OpenMP is optional. The scan also runs serially without the OpenMP flag.

~~~sh
python3 exploration/insertion_identity.py
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/ghost-i
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/tree-i
g++ -O3 -std=c++17 -fopenmp exploration/insertion_scan.cpp -lgmp -o /tmp/scan-i
/tmp/tree-i 10 7 > /tmp/depth-i
python3 exploration/insertion_audit.py /tmp/depth-i > /tmp/seeds-i
OMP_NUM_THREADS=7 /tmp/scan-i < /tmp/seeds-i > /tmp/results-i
python3 exploration/insertion_audit.py /tmp/depth-i --results /tmp/results-i --ghost /tmp/ghost-i
python3 exploration/insertion_laurent.py --ghost /tmp/ghost-i
~~~

The original run reused the degree-2187 depth-12 tree through length 10. The scan recomputes each m, then calculates both signs through degree $16m$ by integral ghosts. It stops on overflow. The endpoint sign was recorded in a second pass over every prefix with a branch above $6m$. The command above combines those passes. Each output row gives Z, b, m, t, short sign, long order, long sign, first discrepancy from $Y^3+x^8Y$, first discrepancy after adding $b x^9Y$ to that difference, and the latter difference's degree-$16m$ coefficient. A discrepancy index $16m+1$ indicates overflow only.

| Test | Result |
|---|---:|
| Signed insertions on 29,525 prefixes | 59,050 |
| Below, at and above $4m$ | 4,696 / 984 / 53,370 |
| Refined agreement below $16m$ for $t\ge6m$ | 22,564 |
| Exact endpoint b for $t>6m$ | 9,122 |
| Short signs recomputed from earlier words, excluding base and $t>6m$ | 49,924 |
| Linked insertions with both prefixes in range | 6,562 |

All checks passed. The largest observed $t/m$ was $253/32$, with short word `1010101010110` among the maximizers. Among the 9,122 high probes, 5,938 were direct repeats, 3,132 came from two consecutive units and 52 from the opposite sign after a gap. No double-zero boundary was observed. A scan cannot exclude later failures.

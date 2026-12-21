# The signed collision at 8m/15 occurs

[Follow-up on the strict 17/9 inequality](ratio-seventeen.md) · [Checked entries](ratio_seventeen.csv)

[Entry comparison](entry-sources.md#the-next-survivor-when-both-series-vanish) · [Computed cases](signed_cancellation.csv) · [Reproduction](signed_cancellation.py) · [Large integer check](signed_ghost.cpp)

**Status.** [Lean 08.6](../lean/STATUS.md#milestone-086-results) verifies the signed collision, strict reduction, both witnesses, mixed returns and exact counts. The insertion comparison remains a separate paper argument. The large integer checks are experimental and the universal insertion bound remains open.

## A pair of words that isolates the sign

Use $o$ and $\operatorname{lc}$ for the degree and coefficient of the **lowest** nonzero term. The digit 2 represents $-1$. At a source v of depth m and ratio $e/m=6/5$, write $x=A(v),y=B(v),b=\operatorname{lc}y$. At the repeated entry $w=v0bb$ let

$$
 Q=y^5-b(x+y)^6,\quad \delta_2=o(Q)-6m,\quad
 k=d(w),\quad D=B(w)^3+A(w)^5,\quad J=o(D)-5k,\quad \rho=9J/k .
$$

The earlier comparison leaves a tie at $\delta_2=8m/15$. The two contributions to D cancel there exactly when $\operatorname{lc}Q=b$. Here are two examples with $b=-1$. In each row append `001222` to u for v and another `022` for w.

| u | Signs at u | $o(Q)$ | $\operatorname{lc}Q$ | $o(D)$ | $J$ | $\rho$ |
|---|---|---:|---:|---:|---:|---:|
| `10202111011` | $+,-$ | 21,168 | +1 | 63,504 | 5,184 | 4 |
| `10202111021` | $+,+$ | 21,168 | −1 | 63,585 | 5,265 | $65/16$ |

Both have $m=3240,\ \delta_2=1728,\ k=11664$. Changing just one digit removes the term at degree 63,504 and delays the response by **81 degrees**. The resulting opposite-sign crossing is `10202111021001222022`.

Appending either `02110110` or `01220220` to that crossing gives a first term of $-X^{460161}$ by direct integral computation. This agrees with $39k+J$. Here the insertion depth is $m_{\rm ins}=6k=69984$, distinct from m. The barrier $8m_{\rm ins}=559872$ is still 99,711 degrees away.

## Reduction to the ratio 17/9

Take any [safe](tie-spectrum.md) unit-ending u with $(d,e)=(\ell,17\ell/9)$. Write $a=A(u),h=B(u)$ and $\alpha=\operatorname{lc}a,\eta=\operatorname{lc}h$. Choose either unit b and put

$$
 Z=u00,\qquad z=A(Z),\qquad v=Z(-b)bbb,\qquad w=v0bb .
$$

Then $(d,e)(v)=(15\ell,18\ell)$ with second sign b, and $(d,e)(w)=(54\ell,90\ell)$ with signs $(b,-b)$. In this entire construction

$$
 \boxed{\delta_2=8\ell=\frac{8m}{15},\qquad \operatorname{lc}Q=b\alpha\eta.}
$$

Thus **equal signs at u** give the signed cancellation. Both signs of b work. The signs at w are opposite in either case.

Use $O_s$ for terms of order at least $s\ell$ throughout. The more precise identity is

$$
 R=h^9-a^{17},\qquad
 \boxed{D=b\left(z^{243}R^3+z^{279}R\right)+O_{297}.}
$$

Put $r=o(R)-17\ell$. The [highest-degree argument](../lean/WittCarryAtlas/Ternary/Reduction17.lean) rules out infinite order even for arbitrary words. The two displayed terms start at $294\ell+3r$ and $296\ell+r$. For $0\le r<\ell$ the first wins, so

$$
 J=24\ell+3r,\qquad \rho=4+\frac{r}{2\ell},\qquad
 \operatorname{lc}D=b\alpha\operatorname{lc}R .
$$

Opposite signs at u give $r=0$. Equal signs give $r>0$. At $r\ge\ell$ we obtain only $o(D)\ge297\ell$. The strict cutoff does not determine the endpoint.

## Derivation

### Two zeros and the next auxiliary coordinate

Work with $b=1$ first. Simultaneously multiplying the suffix vector and every appended digit by $-1$ negates the resulting coordinates, by Witt negation at the odd prime 3. This transports the calculation to the other choice without assuming that a negated starting row is itself a normalized word.

Write $U=A(u0)=a+h,\ j=B(Z),\ g=C(Z)$. The [07 comparisons](tie-spectrum.md) and [shift to C](scale-nine.md#1-two-reusable-coefficient-comparisons) give

$$
 B(u0)=a^3-ahU+O_{9/2},\quad C(u0)=h^3+O_{17/2},\quad g=O_9.
$$

Indeed the scale pair at u is $(3\ell,17\ell/9)$ and at $u0$ it is $(4\ell,2\ell)$. Using $z=U+B(u0)$ and $j=C(u0)-U B(u0)z$ gives

$$
 z=a+h+O_3,\quad j=h^3-a^5-a^4h+O_6,\qquad
 j+z^5=h^3+z^4h+O_6.
$$

Both zeros preserve depth and safety. At `Z2` put $s=A(Z2)=z^2+j$. The unit formula gives $B(Z2)=-z^4+O_5$, so it is a tie with trigger $-1$. We need two extra terms of $C(Z2)$.

Use the [normalized differences](two-units.md) $L_i=a_i-\phi a_{i-2}$ of the normalized ghosts, $\phi f=f(X^3)$, and $\psi_i(c,X)=D_i(c,X)-D_{i-2}(c,X^3)$. The two updates give

$$
 L_2(Z2)\equiv L_4(u0)-\psi_3(0,U)-\psi_2(-1,z).
$$

The index-4 comparison removes $L_4(u0)$ below $18\ell$. By the normalized binomial formula, coefficientwise modulo $3\mathbb Z_{(3)}$ below $12\ell$,

$$
 \psi_3(0,U)\equiv U^9/3,\qquad
 \psi_2(-1,z)\equiv-z^9/3+z^{10}-z^{11}.
$$

Indeed the degree 9, 10 and 11 coefficients of $D_2(-1,X)$ are $173586,-312455,482885$, and $D_0(-1,X^3)$ contributes $1/3$ at degree 9. Combine the divided terms **before** reduction. Choose compatible integral lifts with $z=U+B(u0)$ and $o(B(u0))=3\ell$. In $(z^9-U^9)/3$ the linear correction has coefficient 3 and higher corrections start at $13\ell$. The divided powers at `Z2` start at $12\ell$. Hence

$$
 C(Z2)=s^3-z^{10}+z^{11}+O_{12}.
$$

### The four units

Put $P=A(Z21),H=B(Z21),T=A(Z211)$. Declining the first tie gives orders $(4,6)$ in units of $\ell$, followed by $(6,12)$ with trigger 1. Using the [exact unit formulas](../lean/WittCarryAtlas/Ternary/UnitResponse.lean),

$$
\begin{aligned}
 P &=g-z^4+z^5-z^7+z^8-z^2j^2-z^4j-s^2\\
   &=z^4+z^5+jz^2-z^7+z^8+g-jz^4+O_{10},\\
 H &=s^3-z^{10}+z^{11}+s^4+s^5+O_{12}\\
   &=z^6+z^8+z^{11}+jz^6+O_{12},\\
 T &=H-P^2=z^6+z^9-z^{10}-jz^6+O_{12}.
\end{aligned}
$$

The auxiliary comparisons at `Z21` and `Z211` give $C=P^3+O_{18}$ and $C=T^3+O_{27}$ respectively. In $x=B(Z211)-T^2$ the $P^4$ terms cancel. Thus

$$
\begin{aligned}
 x&=P^3-H^2-P^2H+O_{18}=-z^{15}+z^{17}-jz^{12}+O_{18},\\
 y&=T^3+T^4+O_{27}=z^{18}+z^{24}+O_{27}.
\end{aligned}
$$

Restoring b leaves the polynomial for x unchanged and multiplies the displayed polynomial for y by b. This proves the source orders and signs, so the [entry classification](entry-sources.md#1-exact-source-classification) gives the claimed w. The final intervening zero preserves depth since $18>15$.

In the sixth power of $x+y$ the correction from y starts at relative weight 9 and can be omitted below 99. Expanding both powers gives

$$
 Q=b(z^{96}+z^{81}j^3)+O_{99}
   =b z^{81}(j+z^5)^3+O_{99}.
$$

The order of $h^3$ is $17\ell/3$, below that of $z^4h$ at $53\ell/9$. Thus Q starts at $98\ell$ with sign $b\alpha\eta$.

### What survives the tie

The [repeated entry comparison](entry-sources.md#the-next-survivor-when-both-series-vanish) gives
$$
 D=Q^3-y^{12}(x+y)^3xy+O_{297}=Q^3-x^4y^{13}+O_{297}.
$$
Here the earlier cutoff $99m/5$ is exactly $297\ell$. Use $j+z^5=h^3+z^4h+O_6$ to obtain

$$
\begin{aligned}
 x&=-z^{15}-z^{17}-z^{12}h^3-z^{16}h+O_{18},\\
 Q^3/b&=z^{243}h^{27}+z^{279}h^9+O_{297},\\
 x^4y^{13}/b&=z^{294}+z^{296}+z^{291}h^3+z^{295}h+O_{297}.
\end{aligned}
$$

Write $S=h^9-z^{17}=R+z^{16}h+O_{18}$ by expanding $a=z-h+O_3$. Subtraction gives
$$
 D/b=z^{243}S^3+z^{279}S-z^{291}h^3-z^{295}h+O_{297}.
$$
The correction $z^{16}h$ cancels both negative terms, once cubed and once directly. This gives the claimed formula in R. For the first signed example $r=27$, explaining the extra $3r=81$.

## A short certificate for the delay

The [degree-45 row](../lean/WittCarryAtlas/Ternary/Small17.lean) for **102021** gives the leading 22 coefficients of each response, starting at 16 and 24 respectively. Write P and H for these polynomials. At **10202111**, the two-unit comparison gives $A=P^3-H^2-P^2H$ below 72 and $B=(H-P^2)^3$ below 96. The [certified terms](../lean/WittCarryAtlas/Ternary/SeedWindows.lean) give $A^{18}-B^{17}=X^{1233}$ below 1234. The [pivot comparison](../lean/WittCarryAtlas/Ternary/Pivot17.lean) for the suffix **021** agrees with the cube of this difference below $48\cdot72+4\cdot68=3728$. It needs only the fourth-depth window. Thus $r=3699-17\cdot216=27$.

## Infinitely many signed cancellations

At an equal-sign u let $\lambda=r/\ell$. Two operations preserve the ratio $17/9$ and equality of signs.

**Append any pair of units $ic$.** The band rule triples both orders. The auxiliary bounds and unit formulas give
$$
 a'=a^3-ch^2-ic\,ha^2+O_4,\quad h'=h^3+O_6,\qquad
 R'=R^3+O_{51+7/9}.
$$
Indeed the first correction to $a^3$ has relative weight $7/9$ and the ninth power multiplies the relative precision of $h'$ by nine. Thus $r'=3r$ and $\lambda'=\lambda$ if $\lambda<7/27$.

**Append $0tt0ti$ for arbitrary units t and i.** At $p=u0tt$ put $X_0=A(p),Y=B(p)$. The [one-zero repeat comparison](scale-nine.md#3-one-zero-after-a-unit) gives
$$
 X_0=h^3+O_{53/9},\qquad Y=-t(a+h)^6+O_8.
$$
For Y use the cube approximation at the intermediate tie of depth $2\ell$, whose first unit correction starts at $8\ell$. Thus p has orders $(17\ell/3,6\ell)$. Its zero is safe. Applying the unit formula twice gives
$$
 a'=Y^3+O_{68/3},\qquad h'=-t(X_0+Y)^6+O_{136/3}.
$$
In detail, with $M=17\ell/3$ the shift gives $C(p0)=Y^3$ below $4M$, and $o(B(p0))=3M$. Hence $A(p0t)=B(p0)-t(X_0+Y)^2$ and $B(p0t)=Y^3$ below $4M$. At the band position $p0t$ the auxiliary comparison agrees with the cube below $8M$ and its unit correction begins at $8M$.

The new orders are $(18\ell,34\ell)$ with both signs $-t$. In $(X_0+Y)^{54}$ the relative error from replacing $X_0+Y$ by $h^3$ is at least $27(2/9)=6$. In $Y^{51}$ the relative error from replacing Y by $-t(a+h)^6$ is at least 6. Replacing $(a+h)^{306}$ by $a^{306}$ costs relative weight 8. Therefore
$$
 R'=(-t)(h^{54}-a^{102})^3+O_{306+14/3}
    =(-t)R^9(h^9+a^{17})^9+O_{306+14/3}.
$$
Equal signs ensure $o(h^9+a^{17})=17\ell$. Thus $r'=9r$ and $\lambda'=\lambda/2$ if $\lambda<14/27$.

Start with `10202111021`, where $(\ell,r)=(216,27)$. Apply any mixture of these operations **before** constructing v and w, with n six-digit returns. Both strict inequalities stay valid. The resulting entries have

$$
 \boxed{\rho_n=4+\frac{1}{16\cdot2^n}.}
$$

They approach 4 from above. Each six-digit return multiplies the absolute excess above the tied degree by nine. Since $J<k$, the [insertion comparison](opposite-stems.md) for both suffixes gives
$$
 t=39k+J,\qquad \frac{t}{m_{\rm ins}}=\frac{13}{2}+\frac{\rho_n}{54}<8 .
$$

[Unique decoding](../lean/WittCarryAtlas/Ternary/Counts17.lean) counts $\binom{m}{n}4^m$ words per final sign b at length $20+2m+4n$, where m here counts all operations and n counts the six-digit ones. The first coefficient of D is $b(-1)^n$.

This covers infinitely many genuine signed ties. Whether all such ties have this origin is open. Within the construction the next question is whether equal-sign reachable inputs at $17/9$ can attain $o(h^9-a^{17})\ge18\ell$.

## Reproduction

~~~sh
g++ -O3 -std=c++17 exploration/power_tree.cpp -lgmp -o /tmp/signed-tree
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/signed-rows
g++ -O3 -std=c++17 exploration/signed_ghost.cpp -lgmp -o /tmp/signed-direct
/tmp/signed-tree 12 7 > /tmp/signed-depth12.txt
python3 exploration/signed_cancellation.py /tmp/signed-depth12.txt /tmp/signed-rows \
  --jobs 6 --csv /tmp/signed.csv --large /tmp/signed-direct
cmp /tmp/signed.csv exploration/signed_cancellation.csv
~~~

* The depth-12 tree finds eight unit-ending $17/9$ inputs through length 11 by taking the smaller unit-child order. All eight have length 11. Both signs b give 16 ties in degree, eight of them with the cancelling sign. This is a search over u, not an exhaustive search at length 17 for v.
* The four equal-sign inputs pass all 32 pair and six-digit tests. An additional construction from 48 unit-ending $18/17$ words p through length 11 appends $0ii$ with $i=-\operatorname{lc}B(p)$. Checking R gives $\lambda=1/16,1/12,1/8,5/24,1/4,5/16$ with respective counts 4, 4, 16, 16, 4, 4.
* The CSV contains 16 original and two additional distinct cases. All 18 compare every coefficient of D below $297\ell$ against the reduction, with the known initial powers removed. The largest observed $\rho$ here is $133/32$ at `1020101222011001222022`. The column `predicted_t` uses the paper comparison.
* The optional `--large` check independently computes **both full insertion words for the first signed example only**. It uses balanced representatives, integral ghost division and packed GMP multiplication through degree 460,161 inclusive. Each cube increases the available 3-adic precision by one. Zero order in its output means no nonzero coefficient within the cutoff. The program limits the input to 28 interior digits and degree 550,000.

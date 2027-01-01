# Four ways to keep information through an interruption

This is a further computer-assisted research argument for 35 after 000. [deeper.py](deeper.py) retains the proof choices of [refinement.py](refinement.py). The extra choices below take place at the same arithmetic states. We use [the local notation and formulas](arithmetic.md), [the two-series calculation](coupled.md), [the sign-continuation theorem](continuation.md) and [the exact polynomial test](transverse.md). A letter other than 0 in a word always denotes a sign. Order comparisons made at both places use the common scale entering each calculation.

The four ideas are to keep the next term at a cancellation, use a finite set of exceptional orders, retain the parity of the signs between two exits, and follow the first correction of a power quotient. Each idea gives an infinite family of additional paths. [The last section](#counts) gives the graph checks. The arithmetic interpretation still requires review.

## 1. The correction at degree 21

Start just after sign 1 of an R return, reflecting first if needed. Thus $X=-z^2$, $J=X^2+u$, $u=gX^3+\Delta$. When used, $\kappa=\operatorname{ord}_X\Delta\in(3,4)$ is common. Write $B_1$ for slot one after a pair $1c$. We improve the [late reading](jet-tests.md) when $g=0$.

* For $3<\kappa<7/2$, $B_1=u^3+O_z(21)$.
* For $\kappa\ge7/2$ arising by changing or repeating an earlier R coefficient, we have
  $$
                         B_1=u^3+z^{21}+O_z(24).
  $$

Here is the precision calculation for the second statement. Use $Y,I$ immediately before the sign 1. We have $Y=z-z^2+O_z(3)$ and $I=Y^3+O_Y(4)$. At the **preceding** R the odd spread is at least 3. Thus after the intervening zero the positive even roots differ by $O_Y(3)$. The difference of their ninth powers does not contribute below 24 in the calculation of $V_1^3-V_0^3$.

The sign's slot-one scalar plus carry is $Y^4+Y^5+Y^7+O_Y(8)$ by the exact formula. The slot-three scalar is $Y^{12}+Y^{15}-Y^{22}-Y^{23}+O_Y(24)$. Its carry is $-Y^{21}+O_Y(24)$. Indeed the cheapest input is the slot-two scalar of order 6 and weight 9. With two copies, only the shifted slot-two input of order 9 can meet the remaining weight below cost 12. Its next correction costs at least 12 by the preceding odd-root bound $Y^3+O_Y(4)$. The coefficient is $-1$ from the carry in two adjacent slots. With at most one cheapest input, cost is at least $6+18$. Hence
$$
             V_1^3-V_0^3=Y^{21}-Y^{22}-Y^{23}+O_Y(24)
                          =z^{21}-z^{22}+O_z(24).
$$

In the next sign's slot two, the scalar is $-X^6+X^{10}+X^{11}+O_X(12)$. The carry is $-X^{10}+X^{11}+O_X(12)$, obtained as $-KS(K+S)$ with $K=X^3-X^5+O_X(6)$ and $S=X^4+X^5+O_X(7)$. Any slot-zero monomial costs at least 12. Together the scalar and carry supply $-X^6-X^{11}$ to this precision. The term $-X^{11}=z^{22}$ cancels the one just computed. The second sign's corrections cost at least 26 in $z$ units. This proves the formula. For the first statement it suffices to use $V_1-V_0=O_z(7)$ from the [original R inputs](jet-tests.md), and the same cancellation at order 10 in $X$.

A failed shortcut was to predict a surviving $z^{22}$ term by retaining the slot-two contribution without the degree-22 coefficient of the preceding slot-three scalar. The raw control 10101022222222 has final orders $(11430,9144)$. In the corrected calculation the old $\kappa_0=29/8$ gives formal order $8(120+12+3\kappa_0)=1143$. This tests the difference between the two predictions.

### Exact tests used in the graph

[deeper_jets.py](deeper_jets.py) lists the suffixes after 1. All earlier stops of a sign suffix used from a T are required separately by the base pair rules. Each input has the odd spread 3 and the even spread at least $5/3$ between indices at least two. Thus after at least two pairs the full strong spreads hold. Use the independent variables, exact seals and affine comparisons of [the earlier tests](jet-tests.md) and [the direct and square criteria](transverse.md). The lists use budget 249 in thirds, except DEEP which uses 489. Each additional input slot from index 5 on may use $U_i=X+z^3+O_z(10/3)$ and $V_i=J+O_z(6)$.

The following tests give the direct criterion $5/2<t<8/3$ and hence both early and D phase 2, except that SQUARE and DEEP give the square criterion and only D phase 2. In the table $h$ is the **extra** order of the distinguished variable in thirds of $z$. A strictly positive lower excess with no upper bound allows a zero series when the winning monomial is independent of the variable.

| Series used | $h$ | Suffixes |
|---|---:|---|
| $g=1$ or $g=-1$, use positive or minus | $(0,\infty)$ | FIRST and SQUARE |
| $g=1$ | $(0,\infty)$ | SECOND |
| $g=-1$ with known $\kappa$ | $(0,6)$ | SECOND |
| $g=0$, ordinary R input | $(0,\infty)$ | SECOND and SQUARE |
| any R, ordinary input | $[0,\infty)$ | DEEP |
| $g=0,\ \kappa<7/2$, substitute $u^3+O_z(21)$ | $(0,3)$ | FIRST |
| fresh or fit | $(0,3)$ | FRESH |

For fresh and fit, $u$ itself has order strictly between 5 and 6. As in the weak sign test, up through $i=3$ use $U_i=X+\epsilon_i z^3+z^{10/3}+O_z(11/3)$, and use the weaker bound at $i=4$. Indeed just before the sign, $Y-z=O_z(2)$, odd differences have order at least $11/3$ by the I or G exit, and positive even roots have order at least $5/3$. The preceding scalar and carry estimates apply even when the shifted even cube affects the discrepancy. The odd spread after the sign is at least 6 in $z$ units.

For the remaining FIRST tests, use the stronger even expansions of the late reading. At $\kappa>7/2$ write $B_1=z^{21}+w$. Then $w$ has order $6\kappa$ and $h=18\kappa-63$. At a change to $g=0$ from $g_0=\pm1$, formula (6) in [the local calculation](arithmetic.md) gives $u=g_0 y^7+y^4\Delta_0+O_y(8)$ with $y=z+O_z(2)$. Thus $B_1=(1+g_0)z^{21}+w$. The excess is positive, and when $3<\kappa_0<4$ is known, it equals $9(\kappa_0-3)$. Take $w$ as the distinguished variable of nominal weight 63.

| Input name | Constant coefficient at 21 | Suffixes and open ranges of $h$ |
|---|---:|---|
| late | 0 | FIRST on $(0,9)$ |
| left | 1 | FIRST on $(0,6)$ and $(6,9)$, LEFT on $(0,\infty)$ |
| right | $-1$ | FIRST on $(0,6)$, RIGHT on $(0,\infty)$ |

LEFT and RIGHT are the sublists in the verifier. In particular after repeating 0 from an old return with $\kappa_0<11/3$ the new excess is below 6, and from $\kappa_0\ge15/4$ it is above 6. A change from 1 with a regular test has $\kappa_0<7/2$. When the required comparison is unavailable we simply use fewer suffixes. No substitution changes another output slot of the pair.

### Two zeros with contact at order six

After any T followed by 00, use $Y,I$ for the Z coordinates. The first sign is again oriented to 1. Write $C=Y^5+(1+Y)I$. We have $I=-Y^5+O_Y(6)$, $C=O_Y(6)$ and $u-z^5=-Y^2 C+O_Y(9)$ by [the contact calculation](transverse.md). In the state Ztwo we additionally require $t>7/3$ at the original T. In that orientation, with old label $\beta$, the [two-zero formula](arithmetic.md) gives
$$
 C=(2\beta-1)Y^6+o_Y(19/3),\qquad
 u=z^5+(1-2\beta)z^8+o_z(25/3).
$$
Both signs have the earlier contact test. Take all three coefficients at degree eight separately. Use the prepared two-zero input with the displayed $u$, the improved bound $V_4=J+O_z(19/3)$ and $U_5=X+z^3+z^{10/3}+O_z(11/3)$. The same argument as for the preceding indices applies. [jets.py](jets.py) checks the odd scalar in slot 9 and the even scalar in slot 10 with the common cutoff below degree 2674. Below degree 891 the latter has support $486,729,810$ with coefficients $-1,1,1$. The first pair 22 uses the extra even term of [the prepared calculation](transverse.md).

The output scale is 1458 in thirds. SQUARE has square gap 162. TWO has discrepancy gap 27, 30, 81 or 90. All give D phase 2, and TWO gives early. TWOLONG has gap 243 or 246, giving early only. In particular $243/1458=1/6$ is an actual boundary and is excluded from this application of the continuation criterion.

## 2. A finite list of orders to avoid

Let ST mean T with $2<t<9/4$ outside the following set.
$$
 \mathcal B=\left\{\frac{81}{40},\frac{45}{22},\frac{41}{20},\frac{33}{16},
 \frac{23}{11},\frac{21}{10},\frac{36}{17},\frac{17}{8},\frac{15}{7},
 \frac{99}{46},\frac{24}{11},\frac{90}{41},\frac{11}{5},\frac{20}{9}\right\}.
$$
The pair rule preserves $t$. A tie and zero give SG with $e=t$, and a subsequent sign gives
$$
                              \phi(t)=9/(2t).
$$
A nontied sign and zero give SZ. Its L test is valid immediately since $t\ne20/9$. On a repeated sign $aa$, zero and sign $c$, the new order is
$$
                   \psi(t)=\begin{cases}1+t/2&t<20/9,\\19/9&t>20/9.\end{cases}
$$
These are the two readings of [the L test](arithmetic.md). In the latter case the first correction has gap $1/2$, in the former $9(t-2)/4$. In particular at the next T the label is $c-a$. Retaining only the immediate test on the first sign after SZ also works. Zero from SG or SZ gives outer.

The function exceptional begins at $20/9$ and closes backward under $\phi$ and under $v\mapsto 2v-2$ when $v<19/9$, keeping just $(2,9/4)$. It ends with exactly the 14 displayed numbers, excluding $19/9$. Therefore the indicated exits both return to ST. The pair rule, single zero, and 00 are inherited from the s test. This strictly local computation makes no assertion that all possible T orders avoid this set.

### Sharpening the direct flag

For $2<t<20/9$ let DirectNear mean that a nontied next sign and zero give the **direct** L test. This is valid after arbitrarily many intervening sign pairs, since they preserve $t$. It holds for $19/9\le t<20/9$ by the lower bound $1/4$ on the resulting $\eta=9(t-2)/4$. It also holds when $0<\eta<1/4$ and $\eta$ cannot equal
$$
              \tfrac14-\frac{1}{2\cdot3^i}
              \quad\text{or}\quad
              \tfrac14-\frac{1}{4\cdot3^i},\qquad i\ge1.             \tag{1}
$$
Indeed these are precisely the possible gaps from the two-series determinant proof in [coupled §1](coupled.md). The original correction survives with its known order, or a strictly earlier one wins. There is no possible collision. This argument also applies to the initial L obtained from a bridge at $e=3$.

ZLU is the immediate ZL exit with $\eta\in\{1/2,3/8,3/16\}$. As with SZ, take $aa0c$. It gives respectively $19/9,25/12,49/24$, all in ST and all in DirectNear. For the latter two, the next $\eta$ is $3/16$ or $3/32$, excluded from (1) by its denominator. The generator uses ZLU on a nontied sign and zero at every ordinary T or D with $t>20/9$ known, including C with no exact order, since the column gives at least $7/3$. At G with $e=3$ use the bridge formula
$$
  \eta=3(\kappa-3)/4\quad(\kappa<11/3),\qquad
  \eta=1/2\quad(\kappa>11/3).
$$
Thus the high, edge and top choices here give ZLU. An opposite-sign return from seven has $\kappa=19/6$ and gives $\eta=1/8$, also direct by (1). For the fixed test with zero label the following $0a$ has $g=1$, $\kappa=41/12$ and gives the direct test at $\eta=5/16$.

### Using both orientations of the same return

For a nonzero label $\beta$ with ordinary half and h test or any X flag the return $0a$ has $\kappa=13/4$. Also, at C with an interior $r_i$ for $i\ge2$, $\kappa=(4+t)/2\in(16/5,10/3)$ since $r_i\ge4/9$. When the column has no tied reading but does have the h test, the even difference wins at the same $13/4$. These facts justify the additional raised choices. An X return at zero label only needs regular.

Use the tie and zero immediately following the return.

* If $a=-\beta$ and $\kappa=13/4$, $e=3$. A sign and zero give ZLU at $3/16$. Two signs $cj$ give label $-c$ and order $25/12$, so DirectNear applies.
* If $a=\beta$ and $\kappa=13/4$, $e=13/4$. Two signs give order $13/6$. A sign, zero and sign give $27/13$. Both are in ST. The latter has $\eta=9/52$ on the nontied exit, excluded from (1), so DirectNear holds too. A zero and sign give $31/13$. The next single-zero return has $\kappa=83/26<16/5$, giving low.
* At L with $a=\beta$ the corresponding $e$ is $25/8$, so the two ST orders are $25/12$ and $54/25$. When the incoming $t$ instead ranges through L, mid or seven, a same-sign return has $25/8\le e\le19/6$. Hence $7/3<1+9/(2e)<22/9$ and $G0c$ gives the residue with coefficient 0. On a second same-sign return **before the tie**, L, far, mid and seven give $7/2<e<18/5$, so $G0c$ has mid.

The other ST entries use the same elementary comparisons. A far order on entry to G gives $\phi(t)\in(2,81/40)$ after a sign. A fast return with $g=-1$ repeated once gives $29/8<e\le147/40$ after the tie and zero. This is SpecialG. It borrows the later transitions with the following independent checks. The order $1+9/(2e)$ is in far and hence ST, $2e/3$ is in inter, $27/(4e)$ is in $(5/3,2)$, and $e<81/22$ gives finite on $c00$. The 00 exit gives outer. A fast G before the repeat gives $2e/3\in(2,9/4)$, and raised gives $19/9<2e/3<20/9$. At G with $e=3$ and $7/2\le\kappa<11/3$, two signs give $1+\kappa/3$ in DirectNear, also in ST at $\kappa=7/2$.

## 3. Two long-lived return tests

### The first phase of the sign continuation

We need the $0s$ exit at phase 1 of D. In [the sign proof](continuation.md), this phase is reached by a pair $a,c$ directly from a tested half-order start, or by the pair advancing a tested fresh or fit entry. Immediately before this pair we have
$$
 X=-\beta z^2,\quad U_1-X=O_X(5/3),\quad U_2-U_1=z^3+O_z(10/3),
 \qquad E/X^2=d z+q X^{2/3}+W .
$$
Here $\beta$ is a sign and $0<\epsilon=\operatorname{ord}_X W-1/2<5/18$, $\epsilon\ne1/6$. For the fresh or fit starts use $d=0$ and the indicated hypothesis of the continuation proof. The odd spread is at least 3. Write $b=\beta-a$, $\ell=a-cb^2$. By (2) of [the local proof](arithmetic.md),
$$
 X'=X^3+O_X(4),\qquad K'-(X')^3=z^{27}+O_z(30).
$$
If $b\ell\ne0$, $t'=7/3$ gives short by (4) there. Otherwise let $F'$ denote that formula at the new boundary.

For $b=0$, $E'=E^3+O_X(9)$ by the odd spread. Thus
$$
                 F'=X^{12}E^3-X^6 z^{27}+O_X(41/2).
$$
The coefficient at order $39/2$ in $X$ units is $d-1$ in the common $z^{39}$ units. If this vanishes, a nonzero $q$ gives the next candidate at gap $1/2$, and $W^3$ gives gap $3\epsilon<5/6$. They cannot tie. In all cases $3<\kappa<7/2$, as required for regular.

For $b\ne0,\ell=0$ we have $a=c=-\beta$, $E'=E^3+aX^5 E+O_X(8)$. This follows by squaring $X'$ in (2), with the incoming $K-X^3=O_X(5)$. Now
$$
              F'=X^{12}E^3+aX^{17}E-X^6 z^{27}+O_X(20).
$$
The coefficient at $z^{39}$ is $2d-1$. On cancellation the first correction comes from the linear term at gap $1/6$ if $q\ne0$ or at gap $\epsilon$, whichever is earlier and present. A cubed correction cannot win. Hence $3<\kappa<10/3$, giving short. This covers the first phase without assuming its even spread has already reached phase 2.

### Dyadic orders before the endpoint

Consider an R with $g=0$ and order $\kappa_0$. Switch to $-1$ using the same sign $\beta$ as its label and take a tie and zero. Write $y$ for the old first coordinate. By the [change-of-coefficient argument](coupled.md), the new first coordinate just after the return is $X=-\beta y^2+O_y(3)$ and after the tie and zero is
$$
               H=y^7+y^4\Delta_0+O_y(8).
$$
Take two signs $c,d$. Put $Y=X^9$, of order 18 in $y$. The resulting label is zero and
$$
        X'/Y=1+\beta Y^{1/3}+O_Y(1/2),\qquad
        E'=-c H^6+O_y(54).
$$
Indeed in $X'$ the cubed G positive even root gives $X^9+\beta X^{12}+O_X(27/2)$ and $H^4$ has order 28 in $y$. The stronger spreads are those of $e=7/2$ in [the G calculation](arithmetic.md). It matters that the reference is $X^9$ here. Replacing it by $X'$ inside a cube root could give an earlier correction.

Consequently $E'/Y^2=\delta Y^{1/3}+W$ for a known nonzero $\delta$ and
$$
                   \alpha=\operatorname{ord}_Y W
                          =1/3+(\kappa_0-3)/6 .
$$
The sixth power exposes the first correction at relative order $3(\kappa_0-3)<3$ in $y$, before the next term of $X^{21}$. Use either $15/4\le\kappa_0<35/9$ or $\kappa_0=4-2^{-m}$ for $m\ge2$. In the interval case $4/9<11/24\le\alpha<13/27$ lies between $r_2$ and $r_3$. In the dyadic case $1/2-\alpha=2^{-m}/6$ cannot be $3^{-i}/2$. In both cases $\alpha>5/11$.

In the linear two-series calculation of [coupled §1](coupled.md), start with the $Y^{r_i}$ terms just displayed and a second sequence $Y^{r_i}W^{1/3^i}$, cubing both references each time. The formula remains valid since the quadratic terms are beyond the cutoff. The orders in the second sequence are $1/2-(1/2-\alpha)/3^i$ and are disjoint from the first sequence. The unshifted coefficient of $W$ in the bottom row stays 1. Thus some term wins below the endpoint at every later pair, and its exponent is either an $r_i$ with $i\ge1$ or $\alpha$. Neither equals $5/11$, which excludes $t=27/11$ on the GD exit. This is enough for all uses of D phase 2.

DY stores the dyadic family. Repeating with the opposite sign increases $m$ by one by (6). The graph enters it at edge, or after a repeat from high. From earlier, later, high2 or hi one repeat gives $\kappa_0\in(15/4,31/8)$, within the interval case above.

## 4. The first correction at a half-order tie

At a T of order $5/2$, put $f=E^2/(\zeta x^5)$ with $f\sim1$ and write $g=\operatorname{ord}_x(f-1)$ when it is used. Here $x$ is the current first coordinate, and $g$ in this section is a gap, distinct from the R coefficient. In the even interior exit after a tie, zero and signs $c,d$ followed by $n$ additional pairs, take the notation of [continuation §2](continuation.md). Use the original units of $x$ after undoing the extra cubings. The key ratio is $\theta=J_*^3/Y^5$ with constant $-c\zeta$. At $n=0$,
$$
 Y/x^9=1+(c-d)H^4/x^9+\beta x^3+O_x(4),\qquad
 J_*^3/(-c\zeta x^{45})=f^9+O_x(9/2).
$$
Here $\beta$ is the tied label. If the first gap $\alpha$ in $\theta/(-c\zeta)$ lies in $(0,3)$, append $0s$. The sign-continuation proof gives D phase 0 with $\epsilon=\alpha/18$. All the intermediate orders are those of the half-order I calculation. In particular this is valid whenever $9g<3$ and $9g\ne1$, by comparing with the term of order 1 when $c\ne d$.

### R after four signs

After R with label 1 use the four suffixes of FIVE or the suffix 2211. In the next table $g_R$ denotes the R coefficient and $h$ the extra order of $\Delta$ in thirds, $6(\kappa-3)$ when known. Let $x,E$ denote the outputs, with $d_x=54$ in thirds, $\zeta=-1$. The function four of [the verifier](deeper_jets.py) gives these first gaps in $E^2+x^5$ above $5d_x$.

| Suffix | Data | Gap in thirds |
|---|---|---:|
| FIVE | $g_R\ne0$ | 9 |
| FIVE | $g_R=0$, $0<h<2$ | $9+3h$ |
| 2211 | $g_R\ne-1$ | 3 |
| 2211 | $g_R=-1$, $0<h<6$ | $3+h$ |

These are the gaps $54g$. In the last row we take just $h<2$ on the interior exit. They all permit the $n=0$ conclusion above.

For FIVE with $0<h<2$ one can already allow all further signs *before* taking a tie and zero. Put $q=g_R$ for suffixes ending in 1, $q=-g_R$ for those ending in 2. The test checks
$$
             \operatorname{ord}( (E^3-qx^8)^2+x^{15})=15d_x+27+9h.
$$
Factor the cube of the corresponding difference of squares as in [the direct test](transverse.md). The gap for the sign theorem after removing $q x^{8/3}$ is $(27+9h)/(3d_x)\in(1/6,5/18)$. This gives D phase 2 since two pairs have already advanced the even spread.

### Tall, outer and two-zero inputs

After 1 and suffix 2211 from tall, the check gives $x=-z^{18}+O_z(24)$ and $E^2+x^5=-z^{92}+O_z(93)$. This is precisely the nonzero $x^{1/9}$ correction used for the four-sign exit in [continuation §5](continuation.md), so it allows every $c,d$ at $n=0$. For 22 from outer, $9g\in[3/2,3)$ by the comparison there. This supplies $c=d$ as well.

After 1 and 22, at tall or after a T or D followed by 00 (the HH input), we have
$$
                    f=1+\mu x^{1/3}+O_x(1/2)
$$
with $\mu=-1$ at tall and $\mu=1$ at HH. The tall case uses $x=-z^6+O_z(9)$, $E^2+x^5=z^{32}+O_z(33)$ from the verifier. For HH the same $x$ estimate holds. Insert $u-z^5=O_z(8)$ into the [22 expansion](continuation.md) to obtain $E=-z^{15}-z^{17}+O_z(18)$. No matching contact test is needed at HH. The tied label is $-1$ in this orientation.

At $n=0,c=d$ the formula in [coupled §3](coupled.md) gives
$$
 Y/x^9=1+\beta x^3+x^4+o_x(4),\qquad
 \theta/(-c\zeta)=1+(\beta+\mu)x^3+x^4+o_x(4).
$$
For the $x^4$ coefficient use $H^3 E P_0\sim x^{13}$. Also $A=-s z_*^2$ on the exit with $z_*=Y+O_Y(5/3)$ before rescaling, so $z_*^{1/3}=x^3+\beta x^4+o_x(4)$. After removing the known multiple of $z_*^{1/3}$, the coefficient at $x^4$ is $-\beta\mu\ne0$. This is the sign theorem at gap $4/18$. At $c\ne d$ the gap is 1 before rescaling and the earlier comparison applies.

### Arbitrarily many intervening pairs

Ialt records parity. In the half-order calculation, suppose $f=1+O_x(1/3)$. The first assertion of [coupled §3](coupled.md) for $n>0$ holds with exactly the same chains. Indeed $H^6/x^{15}=\zeta+O_x(1)$, enough for $C_0=\zeta Z(A_0)+O_x(12)$ since $C_0$ has order 11. The first nonzero correction to $Y/x^9$ is strictly before order 3. Corrections in $J_*^3$ occur at relative order at least 3, strictly later. This covers HH and the tall, strict, high and plus uses of 22 with $n>0$. Here plus as a Z flag occurs after T or D followed by two zeros with first odd slot $-Y^5+O_Y(6)$. It is narrower than the collection of T column origins called plus.

One further instance starts with G at $e=5/2$, then one zero and a sign. The Z first odd order is $18/5$ and $u-z^5$ has exact order $28/5$ by [the Z exit calculation](jet-tests.md). Hence $g=3/10$ at this new half-order T. The new tie and zero admit any even positive number of signs before $0s$. To see this, run the same chains only through order $9+27/10$. The error of replacing $C_0$ by $\zeta Z(A_0)$ has order at least $11+9/10$, beyond this cutoff. Shifts do not decrease it below the cutoff. The possible gaps of $Y/x^9$ strictly below 3 come from $3-3/3^i$ or $3-2/3^i$ with a positive gap. None equals $27/10$. The first correction of $J_*^3$ relative to $-c\zeta x^{45}$ has gap $9g=27/10$. Thus the first of the two to contribute always gives the required strict test. Odd intermediate lengths in Ialt serve only to continue the sign stream.

## 5. Combining two exits

### A residue at $81/28$

Start at G from a T column with $e=7/3$. Take $c0aa0d0k$. In the T units $x$, the first sign from G gives $U=-cH^2+O_x(7)$ and $V=x^9+cH^4+O_x(35/3)$, with $H$ the G first coordinate. The column estimate gives $H^3=\delta x^7+O_x(7+1/3)$ for $\delta=\pm1$. Write $A,E_1$ after $0a$. Then
$$
             A=-aH^4+O_x(35/3),\qquad
             E_1=x^{27}+H^8 x^9+O_x(28).
$$
Indeed the shifted cube is $V^3+O_x(81/2)=x^{27}+O_x(28)$. From $Y^2(Y^3-I)$ with $Y=U+V$ only $Y^3UV$ can contribute before order 28. This gives $H^8 x^9$ of order $83/3$. The cubed even spread in the same expression costs at least $21+28/3$, and $I^2$ costs 28. The new order is $81/28$ in $A$ units.

After the tie and zero, $H_1=E_1+O_x(28)$. The sign $d$ and $0k$ give first coordinate and discrepancy
$$
           A_2=-kH_1^4+O_x(124),\qquad E_2=A^{27}+O_x(253)
$$
by the I calculation. For the second estimate the sign gives the odd slot $A^9+O_x(108)$ of order 84. Its error after cubing is later than 253. In the subsequent zero exit the cross term costs at least $4\cdot54+84$ and the shifted spread error is later too. Thus $E_2^3/A_2^7$ starts at $ak$ with first correction of relative order $2/3$ in $x$ units. It comes from $H_1^{28}$ since $A^{81}$ has no correction this early by the column estimate. The new first order is 108, so the excess for $E_2$ after removing $ak A_2^{7/3}$ is $1/486$. This gives residue, including after all further pairs. The macro uses this only at the indicated C input.

### Crossing $27/8$ after a coefficient change

In R start at $y$ with coefficient $h\ne0$ and known $\kappa_0\ne10/3$. Use the opposite $0c$, tie $c$ and zero, then $0v0vv0d0u$. For the first return and G we have
$$
 X=-c y^2+O_y(3),\quad E=h y^7+y^4\Delta_0+O_y(8),\quad
 H=X^3+E+O_y(8).
$$
Here $E$ and $H$ have respective orders 7 and 6. The first $0v$ gives $A=-v H^2+O_y(18)$ and discrepancy $H^2 E^3+O_y(36)$ of order 33. Indeed $H-U_1$ at G is $E+O_y(9)$, the next shifted even cube after the zero costs at least 54, and all remaining errors in the discrepancy formula cost at least 36. The order is $11/4$ in $A$ units, with the fresh bounds.

The second $0v$ gives $P=-v H^4+O_y(30)$. By (4) its discrepancy after removing $-P^3$ is $H^{10}E^3+O_y(84)$ since $k\ge5$ at the preceding entrance. The tie reads 3 in $P$ units and the zero then gives
$$
                   L=H^{10} E^3+O_y(84)
$$
of order 81, exactly $27/8$ in $P$ units. On the sign $d$ the first two orders are 162 and 216. After $0u$ the first coordinate is $Z=-u L^4+O_y(378)$, and the discrepancy relative to label $u$ is $P^{27}$ up to relative errors strictly after 1. Indeed the shifted cube gives $P^{27}$, the first correction of the preceding odd slot is no earlier than $P^{12}$, and the $Y^3UV$ term of the zero exit costs at least $4\cdot162+216$. In particular the new label is $u-v$. After subtracting that label the leading comparison is
$$
                       v H^{80}(E^{24}-H^{28})
$$
with omitted terms of relative order at least 3 above 648. The constants cancel. The corrections in the two powers have relative orders $3(\kappa_0-3)$ and 1, respectively. The latter comes from $h y^7$ in $H$, the former from the propagated old remainder. They cannot coincide under the guard. The resulting T order is
$$
                    2+\min(3(\kappa_0-3),1)/324 ,
$$
so near applies. The code uses short and long for the old order. Every intermediate stop is covered by the ordinary T, G and zero-exit estimates, including the equality case at this final label comparison.

## 6. Using the interior parity after a long delay

At G with $27/8<e<4$ take $c0a$. By [the transient exit](arithmetic.md) the result is I with
$$
                   q=27/(4e),\qquad 5/3<q<2 .
$$
IX remembers the original order range and parity. Following an even number of additional signs, $0s$ gives $t=81/(8e)$. Following an odd number, it gives $t=2e/3$. This is the same calculation as in [refinement §3](refinement.md), since each extra pair cubes both leading terms. The first case gives fit for $e\ge15/4$. The second gives inter at $7/2<e<15/4$, also residue with coefficient zero for $e<11/3$. At $27/8<e<7/2$ it gives mid.

At $e=7/2$ the odd case gives seven with coefficient $as$. One can often carry the **next** term through arbitrarily many pairs as well. We give the argument for the sharp flag, which uses an exact earlier $\kappa_0=13/4$. Start at an ordinary half with h test or X at nonzero label. Let $b$ be the opposite sign. Take $0b0bb0$, reaching G after changing from coefficient 0 to $-1$. In units of $y$ at the first R before the change,
$$
 X=-b y^2+O_y(3),\quad H=y^7+y^4\Delta_0+O_y(8),\qquad
                   \operatorname{ord}_y\Delta_0=13/4.
$$
Use $c0ad$ after that G. We strengthen the estimates of [refinement §3](refinement.md) in these same units. After $c$ write $A,B$ for the first two slots, after $0a$ write $P,Q$, and after $d$ write $R,S$.

The cancellation in $A+B$ matters. At the tie the first positive even root is $-X^3+O_X(10/3)$ by the R spread $V_1-V_0=O_X(7/2)$ and the slot-two scalar gap. Thus the G odd slot is $-X^9+O_y(19)$ by the cubed root and the zero carry of order $6+6+7$. Now $A=-cH^2-X^9+O_y(19)$ and $B=X^9+O_y(24)$. It follows that
$$
 \begin{aligned}
 P&=-aH^4+O_y(33),& Q-aP^2&=B^3+O_y(74),\\
 R&=X^{27}+(a-d)H^8+O_y(61),& S&=-aH^{12}+O_y(99).
 \end{aligned}
$$
Indeed $A+B=-cH^2+O_y(19)$ is squared for $P$, with the intervening slot one of order at least 42. The shift gives the same discrepancy estimate as in the earlier proof. Cubing $P$ gives $S$ to the precision shown. The spreads already proved there suffice.

After any further number of pairs, undo their common cubings. Then still
$$
                  R=X^{27}+j H^8+O_y(61),\qquad
                  S=-aH^{12}+O_y(99)
$$
for some $j\in\mathbb F_3$. To check one pair $l,m$, the intermediate first coordinate is $S-l R^2=-aH^{12}+O_y(99)$. Its square contributes $-m H^8$ after taking the cube root, up to $O_y(61)$. The shifted even root differs from $R$ by at least 70 using the I spread at ratio $14/9$, while $R^4$ costs 216 before rooting. Thus $j$ changes to $j-m$. The new odd slot after rooting agrees with $S$ to order 99. The prior odd spread costs at least 126, the intermediate sign term costs 108 and the final fourth power costs 336 before rooting. The I spreads recur at the same ratio. These estimates use rooted units at every step, so the number of pairs is unrestricted.

At the final $0s$ write $Z,E_*$ for the first coordinate and discrepancy. Then $Z=-sR^2+O_y(138)$, $E_*=S^3+O_y(300)$ as in the earlier proof. In $(E_*)^3/Z^7$ the leading coefficient is $as$. The first relative correction is at 2 for $j\ne0$. For $j=0$ it is at $27/4$ from $H^{108}$, strictly before the relative error 7 in $R$. Indeed the first relative correction of $H$ is at $1/4$, $X^{378}$ has no correction before 27 and the other errors are later. In both cases the positive gap is below 36, which proves the residue test at the new first order 108.

The cancellation in $A+B$ is necessary for this estimate. Retaining only $A=-cH^2+O_y(18)$ would allow an error at relative order 6 in $R$, earlier than $27/4$.

### Interval bookkeeping at the next return

In these comparisons we use Mild for **all** $27/8<e<7/2$. The proof in [refinement §1](refinement.md) works over this interval. Both $1+9/(2e)$ and $2e/3$ lie in mid, $27/(4e)$ is an I ratio in $(5/3,2)$, and the $c00$ exit gives finite because $17/3<2+27/(2e)<20/3$. The 00 exit gives outer.

Whenever a fresh T has $11/4<t<3$, use $0a$ with its own label $a$, then tie and zero. The new G has Mild since $e=(4+t)/2$. This applies to the following entries.

* In IX with even parity and $e<81/22$, use $t=81/(8e)$. This includes Mild itself and the emitted high, earlier, later, high2 and sharp cases.
* From a positive-speed I for seven or mid use $t=27/(4e)$ with $9/4<e\le7/3$. From the corresponding even OI for pm use $t\in(81/28,3)$. A tie and zero at a nonzero residue T followed by $c0a$ also gives $t>11/4$, since its old order is in $[7/3,22/9)$.
* At G of order 3 with $g_R=0,\ \kappa>7/2$, use $t=1+\kappa/2$. Only ranges strictly above $7/2$ are used for Mild here.

A further repeat of the same-sign return at $11/4\le t<3$ gives $e=3+t/4\in[59/16,15/4)$. On a tie, zero and then $0b$ this gives $19/9<1+9/(2e)<20/9$ and DirectNear. This includes $t=11/4$ even though Mild itself excludes the endpoint.

Finally, from positive I at half the $0a$ exit has $t=27/10$. At G of order 3 with raised, $0a$ instead has $13/5<t<8/3$. Take $0b0a$ for $b=-a$ in either case. The return orders are $2+t/2$ and $3+t/4$, both with coefficient 0. On a tie and zero in the exact case, $\kappa=147/40$ gives ZLU on $c0$ and ST on $cj$ at $1+\kappa/3=89/40$. In the open case $73/20<\kappa<11/3$ gives direct on $c0$ and DirectNear on $cj$. These are the two fast_bridge options.

## Counts

The interpretation of proof alternatives, digit subsets and universal-mask subsets is exactly [the sign-continuation construction](continuation.md). The integer weight and cylinder argument is in [the overview](README.md). In particular the computation counts distinct histories, and every counted prefix has an infinite continuation. It does not require all continuations from a block boundary to be available. The checks in [deeper.py](deeper.py) give

| Quantity | Count |
|---|---:|
| Block labels | 11,809 |
| Trie vertices | 150,128 |
| Nonempty digit subsets | 451,167 |
| Minimized digit states | 4,981 |
| Live simultaneous subsets | 30,057 |
| Minimized mask states | 3,880 |

| Counting | Lower growth | Strict upper | Lower exponent |
|---|---:|---:|---:|
| Digits | 2.99987696572896 | 2.99987696572897 | 0.99996266902 |
| Digits in full masks | 2.98648243631235 | 2.98648243631236 | 0.99588932640 |
| Full masks in base two | 1.99932700078368 | 1.99932700078369 | 0.99951445198 |

All $2^{15}$ masks allow every sign choice, covering all $3^{15}$ words. At length 16 the three exceptions are $ss00s^{12}$, $ss0s00s^{10}$ and $s^{16}$. They omit respectively 120, 16 and 104 sign assignments in this graph. Its total is 43,046,481. Its smallest retained fraction is $2033/2048$. These are proof gaps.

Two repeatable families with arbitrary last run length are
$$
        s0s0(ss)^n0s^j0000 \quad(1\le n\le6),\qquad
        s0s0ss0s0(ss)^n0s^j0000 \quad(1\le n\le7),\qquad j\ge0 .
$$
The finite forward orbit of each final run under the universal sign symbol contains no dead state and four zeros take every member to entry. In the second family $n=2,\ j=10$ gives all $2^{19}=524288$ assignments. An extra three zeros after the single closing zero are sufficient for repetition. The graph alone gives no such assertion with just one closing zero. Spacing limits in the closure test remain 1, 11 and 15 with at least one, two and three separating zeros respectively.

In the [ordinary-zero-law calculation](renewal.md) we use the same proof with 293 live destinations after zero and a five-zero reset. The lower and upper bounds on the expected log retention per run are $-0.000126501$ and $-0.000123885$. The resulting strict intervals are

| Quantity within the graph | Lower | Upper |
|---|---:|---:|
| Bits per sign for almost every mask | 0.99990874 | 0.99991064 |
| Typical fiber dimension | 0.42058145 | 0.42058225 |
| Joint dimension at the prescribed iid projection | 0.99996161 | 0.99996242 |

Thus fixing this projection costs between $0.00000024$ and $0.00000106$ in dimension **within the graph**. Its remaining 14 missing digit transitions prevent a dimension-one argument from this fixed graph alone.

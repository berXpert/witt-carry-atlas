# Frobenius tests for entrances at 17/9

[Previous inequality study](ratio-seventeen.md) · [Tie records](frobenius_entrances.csv) · [Ghost checks](frobenius_entrances.py) · [Symbolic checks](frobenius_identity.py)

**Status.** Paper derivation with independent polynomial and integer-ghost checks. No new Lean theorem is claimed. All general statements about words below use the [safe-word hypothesis](tie-spectrum.md). The two shapes in the finite data do not exhaust all possible histories of the earlier sources.

## Results

The eight exceptional entries are the first examples in the sample of a family produced by alternating signs across single zeros. The relevant quantity is already visible at a tie of depth 32, well before the entrance of depth 1,728. Each further alternating step doubles the tie depth and preserves an absolute gap of three degrees.

* All 4,136 two-unit entries in the earlier sample are classified by one coefficient test on 2,068 shorter ties. The single-unit route accounts for the other 24 entries.
* The high threshold for the two-unit construction is $8/9$ in the earlier tie variable. Four ties meet it, all at $29/32$. Each contributes both final digits.
* From **any** safe unit-ending tie, five alternating steps suffice to enter this high class, and every additional step keeps it there. The resulting two entry choices have $\lambda=1/3$ and $7/27$. By the [finite model argument](ratio-seventeen.md#2-a-finite-model-that-can-never-lose-every-term), each and all its subsequent unit-pair continuations satisfy $\lambda<4/9$.
* A separate continuation through source ratio $34/27$ produces the stable value $7/81$ on the high class. This illustrates why the two routes should be distinguished even when they begin at the same tie.

For clarity, an *entrance* is the first $17/9$ word in the last run, with equal leading signs. The signs are in $\mathbb F_3$ and the digit 2 denotes $-1$. Orders and leading coefficients refer to the lowest nonzero degree. For an entrance w use $k=d(w), R=B(w)^9-A(w)^{17}, \lambda=(o(R)-17k)/k$. Use $T^{17}=B(w)$ and $U=A(w)/T^9-1$. Then $o_T(U)=9\lambda$ where $o_T$ is order divided by $k/9$. All fractional powers below are finite-precision operations in the perfect closure. No infinite expansion accumulating at finite weight is assumed.

## 1. Classifying an entrance at its source

Write $X=A(v),Y=B(v),Z=X+Y,\beta=\operatorname{lc}Y$ for the unit-ending word v immediately before the last zero. The [two entrance shapes](ratio-seventeen.md#4-where-the-initial-words-come-from) lead to different tests. $O_j$ denotes order at least $jm$ in this section.

### One unit

If $(d,e)(v)=(27m,34m)$ then $w=v0(-\beta)$ and $k=54m$. The one-unit comparison gives
$$
 A(w)=\beta Z^2+O_{81},\quad B(w)=Y^3-\beta Z^4+O_{135}.
$$
Consequently
$$
 R(w)=Y^{27}-\beta Z^{34}+O_{918+27}.
$$
The first term on the right is a 27th power. Its competitor retains the original exponent structure through the factor Z. Relative order $24m$ suffices for the $4/9$ test. Section 5 evaluates this comparison on a return family.

### Two units

If $(d,e)(v)=(17m,18m)$ then $w=v0(-\beta)c$ and again $k=54m$. Write $p=-\beta-c$. The entry comparison is
$$
 A(w)=Y^3+pZ^4+O_{81},\qquad B(w)=\beta Z^6+O_{136}.
$$
The first comparison uses the shift to C below $9e(v)/2$ as in the earlier study. Since $o(T)=6m$, $Z^4/T^9$ agrees with $T^{7/3}$ below weight 4. Indeed their cubes have the same leading unit by $T^{17}=\beta Z^6+O_{136}$. Thus
$$
 \boxed{U=pT^{7/3}+(Y/T^3-1)^3+O(T^4).}
$$
In particular, both choices of c have the same remainder after subtracting their specified $7/3$ term.

**A sharper ninth-power test.** If v comes from a unit-ending tie, let J be the parent's first polynomial and b the last digit of v. By the tie transition $o(J)=6m$ and $\operatorname{lc}J=\beta$. The [unit formula](../lean/WittCarryAtlas/Ternary/UnitResponse.lean) and [auxiliary comparison](tie-spectrum.md) give
$$
 Y=J^3+bJ^4+O_{27}.
$$
Put $K=J/T-1$. Then
$$
 U=pT^{7/3}+K^9+bT^3(1+K)^{12}+O(T^4).
$$
The last factor differs from 1 by terms of order at least $3o_T(K)$. If $o_T(K)<1/3$, the ninth power leads after removal of the two prescribed monomials. If $o_T(K)\ge1/3$, the correction is outside the strict window. Hence
$$
 \boxed{
 U=pT^{7/3}+bT^3+O(T^4)
 \quad\Longleftrightarrow\quad
 3o(J^{17}-\beta Z^6)\ge314m .}
$$
Indeed the test is $o_T(K)\ge4/9$, i.e. $o(J^{17}-T^{17})\ge102m+8m/3$, and replacing $T^{17}$ by $\beta Z^6$ is harmless. This integer-degree test is independent of c. It characterizes this **specific** polynomial approximation, not all possible finite models.

**Different history.** If instead $v=r0i$ arises from a first-zero rise, $d(r)=e(r)=6m$ and $d(r0)=17m/2$. The shift to C gives $Y=B(r)^3+O_{27}$, since $e(r0)\ge18m$ and the fourth power at $r0$ starts at $34m$. The same calculation has $J=B(r)$ and no $bT^3$ term. In that case the repeated choice can give a zero approximation. No such source was observed in the bounded search. This distinction matters for the unrestricted inequality.

## 2. A shorter tie predicts the two-unit test

Start with a safe unit-ending r of depth $M$ with $e(r)\ge2M$. Choose a unit i. Set
$$
 t=r0i,\qquad m=2M,\qquad a=A(t),\quad h=B(t),\quad F=h-ia^2 .
$$
The first zero preserves depth. The opening t is a tie of depth m and trigger i. Let $\tau=[X^{2M}]B(r)$, possibly zero. Define $\varepsilon$ as the constant coefficient of $F/a^3$. Then
$$
 o(F)\ge3m,\qquad \varepsilon=1+i\tau .
$$
We use the two cases $\varepsilon=0$ (opposite trigger at a tied r) and $\varepsilon=1$ (a strictly high r). When $\varepsilon=-1$, the constructed source below overshoots its target depth.

Put $b=-i$, $v=t0i bbb$, and $w=v0ic$. With $O_j$ now in units of m the key formulas are
$$
 \boxed{X=a^{17}+a^{14}F+O_{18},\qquad
 Y=b(a^{18}+a^{24})+O_{27}.} \tag{1}
$$
Thus $o(X)=17m$ exactly when $\varepsilon\ne-1$, and $\beta=b$. The words with $\varepsilon=0,1$ give genuine equal-sign entrances. Define
$$
 \theta=\frac{o(F-\varepsilon a^3)-3m}{m},\qquad
 G=\frac{F/a^3-\varepsilon}{1+\varepsilon}.
$$
Here $o(G)=m\theta$. Only the part below $\theta=1$ is needed.

**Why $8/9$ appears.** The parent polynomial J in section 1 is $b(a+h)^6+O_9$. Therefore $J^{17}=b a^{102}+O_{105}$, since $o(h)=2m$ and 102 is a multiple of three. Also $Z=a^{17}(1+\varepsilon)(1+G)+O_{18}$. The sixth power removes the sign and multiplies the relative error by three. In particular
$$
 J^{17}-bZ^6=b a^{102}\big(1-(1+G)^6\big)+O_{105}.
$$
For $\theta<1$ the excess is exactly $3m\theta$ because the cubic term in the parentheses is nonzero. For larger $\theta$ it is at least $3m$. Substituting into the ninth-power criterion gives
$$
 \boxed{U=(i-c)T^{7/3}+bT^3+O(T^4)\iff \theta\ge8/9.}
$$
The source contributes a tripling and the earlier ninth power supplies a further factor of nine. The threshold compares $27\theta m$ with $4o(T)=24m$.

For $\theta<8/9$, after removing those two prescribed terms the first remaining weight is exactly $9\theta/2$. If this weight is nontriadic (its denominator has a prime factor other than three), the [finite model test](ratio-seventeen.md) gives the bound $\theta/2$ on $\lambda$ under arbitrary unit pairs. In that case
$$
 \lambda(w)=
 \begin{cases}
 \min(\theta/2,1/3)&c=i,\\
 \min(\theta/2,7/27)&c=-i .
 \end{cases}
$$
For $\theta\ge8/9$ these formulas still hold, and the two-term model is nonzero. We make no sign-independent minimum claim at ties between the early terms for general smaller triadic weights.

## 3. Deriving the shorter comparison

### Auxiliary precision at an opening

Let $A=A(r), H=B(r), q=A+H$ and use M units temporarily. The [normalized two-step comparison](signed-cancellation.md#two-zeros-and-the-next-auxiliary-coordinate) works with $H$ of order at least $2M$. It gives
$$
 C(t)-a^3=i q^{10}+q^{11}+O_{12}=-a^5+O_{12}. \tag{2}
$$
Here are the endpoint details. The fourth normalized difference at r vanishes below $27M/2$ by the [07 windows](tie-spectrum.md). The zero correction starts with $A^9/3$ and the unit correction is $-q^9/3-iq^{10}-q^{11}$ below $12M$. In the difference of ninth powers divided by three the linear and quadratic coefficients are divisible by three and the cubic correction starts at $12M$. Match compatible integral lifts before reduction. The divided powers at t start at $12M$ as well. Finally $B(r0)=q^3+O_4$ and $a=-i q^2+q^3+O_4$, giving the last equality by expansion.

With $j=B(r0)=A^3-AHq+O_{9/2}$, the [exact repeated unit formula](../lean/WittCarryAtlas/Ternary/UnitResponse.lean) below $8M$ gives
$$
 F=A(r0ii)=H^3+q^5-q^7-q^4j-q^2j-i j^2+O_8.
$$
Its terms below $6M$ cancel and its coefficient at $6M$ is $2\tau-i=-\tau-i$. The coefficient of $a^3$ there is $-i$. This proves the formula for $\varepsilon$.

### Four more units

Return to m units. Set $z=a+h,\ j=B(t0),\ K_0=j-z^3,\ g=C(t0)$, and $L=C(t)-a^3$. By (2), $L=-a^5+O_6$. The zero comparison gives $g=h^3+O_9$ and $K_0=L-ahz-h^3=O_4$.

Put $s=A(t0i)$, $P=A(t0ib)$, $H_1=B(t0ib)$ and $J=A(t0ibb)$. The tie of depth $2m$ has trigger i and is declined. The next two pairs are $(4m,6m)$ and $(6m,12m)$ with the latter trigger b. Equation (2) at $t0i$ and the 07 comparisons give the following expansions, checked for both signs in [the symbolic script](frobenius_identity.py).
$$
\begin{aligned}
 s&=j+bz^2,\\
 P&=g-bz^4+z^5-z^7+bz^8-bz^2j^2-z^4j-bs^2,\\
 H_1&=s^3-bz^{10}+z^{11}+bs^4+s^5+O_{12},\\
 J&=H_1-bP^2=bz^6+O_9,\\
 X&=P^3-bH_1^2-P^2H_1+O_{18}\\
  &=-K_0z^{12}-bgz^{11}+gz^{10}-z^{17}-bz^{16}+O_{18},\\
 Y&=J^3+bJ^4+O_{27}=bz^{18}+bz^{24}+O_{27}.
\end{aligned}
$$
Substitute $h=-ba^2+F$ with $o(F)\ge3m$. Then $X=a^{14}F-a^{12}L+O_{18}$. Using (2) gives (1). In Y the exponents 18 and 24 allow replacement of z by a below 27 by Frobenius.

## 4. How the four ties generate infinitely many more

For a tie t made by the opening in section 2, let its trigger be i. Append $0(-i)$ to get a new tie $t'$ with the opposite trigger at twice the depth. Let $F'=A(t'(-i))$. In m units
$$
 \boxed{F'=a^4(1+ia)F+F^3+O_8.} \tag{3}
$$
To verify this, use the repeated-unit expansion of section 3 with input t and digit $-i$, substitute $h=ia^2+F$, and use $C(t)-a^3=-a^5+O_6$. The pure seventh powers cancel. The symbolic calculation allows $F$ of order at least $2m$, so it needs no special assumption on the value of $\varepsilon$.

Write $f=o(F)$. If $2m<f<4m$ then $4m+f<3f$ and $4m+f<8m$, hence $f'=4m+f$. If $f\ge4m$ then $f'\ge8m$. The clipped gap is invariant:
$$
 \boxed{\max(0,4d(t')-f')=\max(0,4m-f).}
$$
In particular one does not need to assume strict inequality at every future step.

Start with any safe unit-ending tie, with its actual trigger. Append zero followed by the negative trigger and repeat, alternating the appended signs. The first new tie has $\varepsilon=0$ and $f_1>3m_1$. From then on (3) holds and the original positive gap, if any, is strictly below $m_1$. Thus $\theta_j>1-2^{1-j}$ at step j. By step five this exceeds $8/9$. All zeros in the construction have been appended at words with second order strictly greater than the first, so safety is preserved.

**Explicit smaller family.** Start instead at `102` or `201`, where $m=4$ and $f=13$ by the small witness calculation. The gap is 3. For $j\ge2$ the alternating ties have
$$
 m_j=2^j,\qquad f_j=4\cdot2^j-3,\qquad \theta_j=1-\frac3{2^j}.
$$

| Tie | m | f | $\theta$ | Repeated $\lambda$ | Other $\lambda$ |
|---|---:|---:|---:|---:|---:|
| `102` | 4 | 13 | $1/4$ | $1/8$ | $1/8$ |
| `10201` | 8 | 29 | $5/8$ | $5/16$ | $7/27$ |
| `1020102` | 16 | 61 | $13/16$ | $1/3$ | $7/27$ |
| `102010201` | 32 | 125 | $29/32$ | $1/3$ | $7/27$ |
| `10201020102` | 64 | 253 | $61/64$ | $1/3$ | $7/27$ |

The threshold first holds at $j=5$. At $j=4$ the leading orders are already identical to those at $j=5$, yet a later nontriadic term at normalized delay $13/32$ still survives. This explains why measuring the first order alone misses the transition.

The four sampled ties with the two-term approximation are `102010201`, `201020102` and their one-leading-zero versions. Leading zeros are part of the word, and the latter two were checked separately. Each has two last-digit choices. For example, from `102010201` the entries are `10201020101222011` and `10201020101222012`.

## 5. Crossing over to the one-unit route

Take **any** safe unit-ending source v with $(17m,18m)$ and the same notation $X,Y,Z$ as in section 1. Append $0i0jj0j$ for arbitrary units i and j. The first step $v0i$ gives $(34m,54m)$. The intermediate word $v0i0jj$ has $(162m,204m)$, ratio $34/27$. The final entrance has $(324m,612m)$ and both signs $-j$.

In units of m the resulting discrepancy satisfies
$$
 R_{\rm new}=j\left(Y^{306}-Z^{324}+Y^{300}Z^8\right)+O_{5508+29}.
$$
Indeed at $v0i$ the first two polynomials are $-iZ^2+O_{51}$ and $Y^3+O_{68}$. The [one-zero repeat formula](scale-nine.md#3-one-zero-after-a-unit) gives $Y^9+Z^8Y^3+O_{191}$ for the first polynomial at the intermediate word. The second is $-j Z^{12}$ to relative precision at least 4, by the sixth power at that repeat. Section 1 now gives the displayed comparison. The correction at relative degree $28m$ has sign j.

In the tie construction of section 2 the difference $Y^{306}-Z^{324}$ has excess $81m\theta$ if $\theta<2/3$, and excess at least $54m$ otherwise. To see this, $Y^{17}$ and $bZ^{18}$ first differ at relative weight $9\theta$ if $9\theta<6$, by (1). Their sum has full leading coefficient. Use the difference of squares followed by the ninth power. Thus
$$
 \lambda_{\rm new}=\min\left(\frac{\theta}{4},\frac7{81}\right)
 \quad\text{if }\theta\ne\frac{28}{81}.
$$
At equality the displayed signed comparison must be used. The 24 earlier one-unit entries are all produced by $\theta=1/4$, giving $1/16$. The next 24 targeted examples have $\theta>28/81$ and give $7/81$. The [08.6 small-delay pair law](https://github.com/berXpert/witt-carry-atlas/blob/ab81baf/lean/WittCarryAtlas/Ternary/Return17.lean) preserves both of these values under every subsequent unit pair.

## 6. Evidence and scope

The bounded search in [the previous study](ratio-seventeen.md) used **source length through 15 and source depth through 816**. All 2,068 two-unit-route sources in that search have the form in section 2. There were 1,572 with $\varepsilon=0$ and 496 with $\varepsilon=1$. The checks compare the full strict polynomial windows in (1), the relative order in the ninth-power test, and every coefficient of (3) below its cutoff for all 2,068 ties. All 4,160 initial $\lambda$ values and all 4,160 final classifications agree with the earlier calculations.

| Class in this sample | Sources | Entries | Mechanism |
|---|---:|---:|---|
| $18/17$, $\theta<8/9$ | 2,064 | 4,128 | First error at nontriadic weight $9\theta/2$ |
| $18/17$, $\theta\ge8/9$ | 4 | 8 | Nonzero model below weight 4 |
| $34/27$ | 24 | 24 | Stable $\lambda=1/16$ |

The new [tie CSV](frobenius_entrances.csv) has one row for each t, with m, $\varepsilon$, excess $m\theta$, $\theta$ and the number of additional single-unit-route entries that use this same t. The first seven fields of each previous entry record are unchanged. The earlier writer calculated the fine bounds but omitted their values when exporting. The [corrected CSV](ratio_seventeen.csv) now writes all eight fields and leaves the final value empty only in the eight finite-model cases.

The following additional checks are targeted, with no claim of exhaustiveness beyond the earlier search.

* Starting from `1`, `2`, `102`, `121`, `122` and `1020211`, the five alternating steps pass the strict gap test and the final source checks. The two explicit ladders from `102` and `201` check the actual entrance polynomials for both signs at $j=5,6,7,8$ and the repeated choice at $j=9$. The largest tested depth is 27,648, with excess 9,216. The other digit at $j=9$ would exceed the driver's coefficient limit.
* Eight additional $18/17$ sources from the [six-digit return](signed-cancellation.md) end in just two units. Their depth is 1,224, beyond the original cap. Both choices for each of the eight agree with the ninth-power test and give $\lambda=1/16$. The section 2 suffix pattern is therefore specific to the bounded sample and the stated construction.
* Both the direct one-unit test and the sharper comparison in section 5 pass through relative degree $28m$ inclusive on the 24 original examples and 24 further targeted words.

~~~sh
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/frob-ghost
python3 exploration/frobenius_identity.py
python3 exploration/frobenius_entrances.py /tmp/frob-ghost --jobs 7 --large --csv /tmp/ties.csv
cmp /tmp/ties.csv exploration/frobenius_entrances.csv
~~~

The symbolic script requires SymPy. The integer checks use the checked-in entry data. To regenerate that input, use the [earlier commands](ratio-seventeen.md#reproduction).

**Formalization order.** Prove the integer windows (2), (3), the clipped gap and (1) first. The next useful statement is the threshold on $J^{17}-\beta Z^6$. It can be expressed by comparing natural degrees after multiplying by three. The finite-model comparison can then be reduced to the denominator-cleared polynomial in the previous study. The independent one-unit return needs the boundary analysis at $\theta=28/81$ only for an exact survivor there.

**Open cases.** The ninth-power test is a criterion for the prescribed two-term model. A smaller residual can itself have triadic weight and require further terms. The zero-rise history in section 1 can lack the cubic term. The general one-unit classification beyond its polynomial comparison and the unrestricted inequality $o(R)<18k$ remain open.

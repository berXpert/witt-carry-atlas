# Carrying information past one zero

Research argument for [the generator](returns.py). The counting proofs are in [the overview](README.md). Two parts of the arithmetic proof are separated out for readability, [the coupled series](coupled.md) and [the short sign tests](jet-tests.md). All labels are sufficient conditions. An omitted word may succeed in the arithmetic. The proofs use the Atlas residual and scalar lemmas and a short contact polynomial, cited where used. They do not use any edge or inferred state semantics of the previous graph.

## 1. Convention and entry

Apply the calculation locally in characteristic three, taking roots in a perfect closure. The letters 1 and 2 are the signs $+1,-1$. If $r$ is the Witt residual, put
$$
 U_h=r_{2h}^{1/3^h},\qquad V_h=r_{2h+1}^{1/3^h},\qquad
 (X,J,K,L)=(U_0,V_0,U_1^3,V_1^3).
$$
Divide orders by the current $d=\operatorname{ord} X$. Use $O(a)$ for order at least $a$, $o(a)$ for strictly higher order, and $\sim$ for equal leading terms. When following several letters we retain the starting units until explicitly changing scale.

Every recorded order, even when specified by an interval, is **one common number** at both places, relative to the current scale. Lower bounds on errors need only hold separately. The proof gives the same multipliers for any two inputs at the entry. We can include the formal residual $[x]$ among them. At 35 the opening 000 is strict and gives orders $(10,8)$ and the entry bounds by [Beyond 35 §2](../Beyond-35.md). Thus all subsequent stops on our paths satisfy $4D=5E_{\rm raw}$.

Our entry is Z with the strict flag, which strengthens high by $J=o(5)$. The basic Z conditions are
$$
 V_h=j X^3+o(3),\qquad U_{h+1}=o(5/3)
 \qquad(h\ge0),\qquad j=0,-1 .
$$
The weaker of the flags is called weak. Plus requires $V_h=O(4)$ and $U_{h+1}=O(2)$. High requires $V_h=O(9/2)$, $U_{h+1}=O(3)$, $J=O(5)$ and $\operatorname{ord}(J+X^5)=5$. The two-zero contact flag also implies plus. The guard for each sign is given in §6 and [the short tests](jet-tests.md).

By the [residual identity and scalar bound](../../notes/Witt-neighborhoods.md), reading $a$ gives the Witt sum $Sr+D_a(X)$. Before addition the shift contributes $(V_h,U_{h+1}^3)$ to rooted pairs. The zero scalar is $[X]$. A sign contributes
$$
 -aX^2+\epsilon_h X^3+O(10/3),\qquad aX^4+X^5+O(6)
$$
in rooted units, with $\epsilon_0=\epsilon_1=0$, $\epsilon_h=1$ thereafter. These are the [endpoint](../../notes/Witt-tensor.md) and [gap](../Conservation.md) estimates. For $h=1,2,3$ the even scalar has the extra terms $aX^{10/3}+X^{11/3}+O(4)$. At $h=1$ the odd scalar error is $O(7)$. [jets.py](jets.py) verifies the low coefficients by normalized integral ghosts with a common truncation through degree 2673, then reflection. Changing an earlier lift by a multiple of 3 changes its $3^m$-th power by a multiple of $3^{m+1}$.

Exactly, if $F=X$ for zero and $F=-aX^2$ for a sign, the first two new coordinates are
$$
 J+F,\qquad K+D_{a,1}(X)-JF(J+F),\qquad
 D_{a,1}=aX^4+X^5-X^7-aX^8
$$
for a sign, with $D_{0,1}=0$. The first-order update for a zero is always checked with the actual $J$ before normalizing again.

Here is our carry convention. In slot $j$ of Witt addition the two linear inputs are followed by a polynomial in lower slots of weight $3^j$, each slot $i$ costing weight $3^i$. If both inputs at $i$ have order at least $c_i$, every carry costs at least $\min_{i<j}3^{j-i}c_i$ before rooting. Use bounds before cancellation. Every monomial uses both summands since adding zero is the identity. If the cheapest variables are all from the preceding slot of just one summand, at most two such variables occur. At least a third of the weight must then pay the next rate. This supplies the few improved carry bounds below.

A zero from Z retains order 1. Positive even roots have order at least 3 and positive-index odd roots have order at least $9/2$ by the shift and carry bounds. The new slot one is $-jX^5+o(5)$ because $K=o(5)$. The new first term is $X+O(3)$ and $1-j\ne0$. This proves the high flag, including $j=-1$.

## 2. Sign boundaries

The general state T with label $\beta\in\mathbb F_3$ means
$$
 U_h=X+O(3/2),\qquad V_h=J+O(5/2),\qquad
 J=\beta X^2+E,\qquad E=o(2).                                      \tag{1}
$$
Write $t=\operatorname{ord}E$, $k=\operatorname{ord}(K-X^3)$. The question mark flag requires no exact value of $t$. We only permit the tied sign $a=\beta\ne0$ with a certified common $t$. Its first order is $t$. A nontied sign gives 2. Two consecutive signs $a,c$ give final order 3 in either case.

Here are the formulas used throughout. Write $H=J-aX^2$, $b=\beta-a$, $\ell=a-cb^2$. After the first sign, calling the even and odd roots $M_h,P_h$, we have
$$
 M_h=V_h-aX^2+\epsilon_h X^3+O(10/3),\qquad
 P_h=U_{h+1}^3+aX^4+X^5+O(6),\qquad M_0=H .
$$
For the positive even carry the preceding odd inputs cost 3 and 4 in their root units. Earlier slots cost at least 6 at that rate. The one-third improvement gives $10/3$. For the odd carry the bound is 6. After $c$ we obtain
$$
\begin{split}
 U'_h&=U_{h+1}^3+\ell X^4+X^5+cbX^2E-cE^2+O(6),\\
 V'_h&=V_{h+1}^3-aX^6+\epsilon_{h+1}X^9+cH^4+O(10).              \tag{2}
\end{split}
$$
The even carry now costs at least 6. For the odd carry the preceding even inputs cost 3 and at least 4, with earlier rates at least 6. Thus the bound improves from 9 to 10. The sign scalar uses the actual root $H$, even when it is small in absolute value. This proves (2) for the whole tail.

The new leading label is $b$. Subtract (2) across slots and divide orders by 3. The spreads in (1) persist. If the even differences between slots $h\ge2$ have order at least $5/3$, this spread reaches all slots after two pairs, so then $k\ge5$. At the base
$$
 E'=E^3+b\ell X^7+cb^2X^5E-cbX^3E^2+O(15/2).                    \tag{3}
$$
In particular, $2<t<7/3$ persists **with the same value**. For $7/3<t<5/2$ the value persists when $b\ell=0$, and otherwise $E'^3\sim b\ell (X')^7$. At $t=7/3$ track $E^3\sim\delta X^7$ when available. The coefficient becomes $\delta+b\ell$. A cancellation or unknown coefficient with $b\ell\ne0$ discards the test. When $b\ell=0$ the order persists even without a known coefficient.

The following flags in the generator use these intervals.

| Flag | $t$ | Extra information |
|---|---|---|
| near, far | $(2,20/9)$, $(20/9,9/4)$ | subdivisions of s |
| s | $(2,9/4)$ | preserved by pairs |
| mid | $(9/4,7/3)$ | preserved by pairs |
| wide (test wideN) | $(2,7/3)$ | preserved by pairs |
| L | $9/4$ | §5 |
| seven | $7/3$ | optional $\delta$ |
| inter | $(7/3,5/2)$ | as in (3) |
| f | $(2,5/2)$ | no pair test needed |
| n | $(9/4,3)$ | $k>2+t$ |
| fresh | $(5/2,3)$ | $k\ge5$ and the $j=1$ column below |
| X, Xfast, Xi, Xm | $(5/2,3)$ | $k=9/2$ and a continuing column |
| P | $(5/2,3)$ | spreads at least $5/3,3$ |
| early | $(5/2,27/10)$ | subdivision of P |
| Pi, Pm | $(27/10,81/28)$, $(81/28,3)$ | subdivisions of P |
| fit | $(5/2,27/10]$ | subdivision of fresh |
| residue | $7/3$ or $(7/3,22/9)$ | [coupled series §2](coupled.md) |

Here and below “discard” only weakens the label. For example a pair out of n or f is allowed and gives T with label $b$ and no exact test.

### The stronger spreads

In P use $U_i-X=O(5/3)$, $V_i-J=O(3)$. Equation (2) preserves both bounds under pairs. If $b=0$ then $E'=E^3+O(9)$, so $t$ persists. If $b\ne0$ and $\ell=0$ then $E'\sim cb^2X^5E$ of order $5+t<8$, since $3t>5+t$ and the first-coordinate error from the even spread costs at least 8 in the square comparison. This gives early. Otherwise restart the column below at $Y=X$ with both endpoint arrays zero, before applying the pair. No choice of square root affects zero arrays. At initial $\beta=0$ the words 1212 and 2121 have the additional early test in [pair_jets.py](pair_jets.py).

All C starts used here have odd spread at least 3. At Z the positive even roots in fact have order at least 2 for the starts in this graph, by the explicit exit estimates in [the short tests](jet-tests.md). The odd sign scalar is common through orders below 6 and the odd carries have order at least 6 in the old units. At R and fresh use (5) or the I and G estimates below. The special half initialization out of I has odd spread at least 3 as well. The stronger odd spread persists by (2), since the one nonconstant displayed scalar coefficient costs 9.

### Column C

After a sign $s$ out of Z, or with the same Z hypotheses allowing $j=1$, the first order is 2, and (1) holds with $\beta=s$. Use the column of [Witt-primes](../../notes/Witt-primes.md) and [Witt-tensor §5](../../notes/Witt-tensor.md). To specify our implementation, write $Y=-s y^2=\zeta y^2$ for $y$ the original Z first coordinate. Cube $Y,y$ at each pair. Put $r_i=(1-3^{-i})/2$. Write the column $p=(1+C,D)$ as polynomials in $z$, reading $z^i$ linearly as $Y^{r_i}$ for $i>0$. In units of $Y$,
$$
 U_h/Y=1+C+c_h y+o(1/2),\qquad
 (V_h-\beta U_h^2)/Y^2=D+d_h y+o(1/2).
$$
Start at $(1,0)$ and $(c_h,d_h)=(-s(j+\epsilon_h),1-j-\epsilon_h)$. For P the artificial choice of a square root can be made in an extension. Cubing the root and cubing the reference is compatible with the formulas. The three slots in the code represent $0,1,\ge2$. For $a,c$ use
$$
 p'=\left(I+z\binom{1}{b}(\ell,cb)\right)p,\quad
 f=\zeta(\ell c_0+cb d_0),\quad
 c'_h=c_{h+1}+f,\quad d'_h=d_{h+1}-a(c_{h+1}-c_0)+bf .
$$
These formulas also follow by retaining the terms through the two endpoints in (2). For instance the index shift uses $(1+r_i)/3=r_{i+1}$. A first nonzero term of $D$ at $i$ gives $t=2+r_i$. If $D$ is identically zero and $d_0\ne0$, then $t=5/2$ (half) and $E^2\sim \zeta X^5$. Once the length cap six is met, the code stores the slope $D/(1+C)$ modulo $z^6$ with first component 1. Invertibility of the first component preserves the first nonzero index below six and its coefficient. The update is projective. Endpoint inference is disabled permanently on that column.

## 3. Single-zero memory

Start in T and append 0. Use $Y,I,K_0,L_0$ for the new coordinates. The order stays 1 and
$$
 Y=X+J,\quad I=K-XJY=Y^3-\beta Y^4+o(4),\quad
 K_0=L+O(9),\quad L_0=U_2^9+O(18).
$$
Indeed the shift has rooted pairs $(V_h,U_{h+1}^3)$. Positive even carries cost at least 3 in rooted units and odd carries for $h\ge1$ cost at least 6. Thus the positive even roots are $O(2)$ and all odd roots equal $Y^3+O(4)$. This gives the $j=1$ start. Another zero has positive even roots $O(3)$ and odd roots $O(9/2)$, with slot one $O(5)$. See §6 for the stronger contact test.

Instead choose the sign $a$ after the single zero. The new first coordinate $A=I-aY^2$ has order 2. The new T discrepancy $T_*=B-aA^2$ is exactly
$$
 T_*=K_0+Y^5-Y^2I-aI^2-Y^7-aY^8+aIY^2(I-aY^2).
$$
Substitution gives
$$
 \begin{split}
 T_*&=(-\beta-a)X^6+F+O(7),\\
 F&=X^4E-X^2(K-X^3)+(L-\beta X^6).                            \tag{4}
 \end{split}
$$
For example $Y^5-Y^2I=Y^2(J^3+XJY-(K-X^3))$. The contribution $Y^3XJ$ has no term of order 7 from expanding the cube of $Y$. The order-six terms from $K_0$, $Y^3XJ$ and $-aI^2$ add to $2\beta-a=-\beta-a$.

Write $g=1+a\beta$. The new return flag R within C records
$$
 T_*=g A^3+\Delta,\qquad
 \kappa=\operatorname{ord}_A(\Delta)>3.
$$
When the exact $\kappa$ is used it is common and less than 4. Otherwise we retain only $\Delta=o_A(3)$. Notice that the cases $g=0,-1,1$ mean respectively $a=-\beta\ne0$, $a=\beta\ne0$, and $\beta=0$. On the next tied sign the first order in $A$ units is $\kappa$ for $g=0$, and 3 otherwise. The following zero instead reads $\kappa$ for $g=-1$, and 3 otherwise, since $P_0=A^3+O_A(4)$. Unavailable tests are omitted.

Here is the precision used in (4).

* For $2<t<3$, $k>2+t$ gives $\operatorname{ord}F=4+t$. Indeed $L-\beta X^6=O(\min(3t,15/2))$, strictly later. This covers all $t<5/2$ in (1), and n, fresh and P by their additional hypotheses. In particular $t=9/4$ gives **$25/4$ before rescaling**.
* If $k=9/2$ and $t>5/2$, the middle term of $F$ wins at $13/2$, even if $t$ itself is unknown.
* At a complete column with $D=0$, the coefficient at $13/2$, in units of $Y_{\rm col}^6 y$, is $d_0-\zeta(c_1-c_0)$. Here $Y_{\rm col}=\zeta y^2$ is the column reference of §2. A nonzero coefficient suffices. The code tests this even if $d_0=0$.
* The tau test after an opposite repeated sign pair is proved in [coupled series §3](coupled.md). It gives raised.
* One exceptional calculation with $\beta=0$ gives $\operatorname{ord} F=41/6$, hence $\kappa=41/12$. It is the fixed test in §6.

When the first term wins, $\kappa=(4+t)/2$. The tag h combines the interior and boundary readings with $\kappa\in(3,10/3)$. For $\beta=0$ we sometimes keep only regular, meaning $3<\kappa<7/2$. Other tags encode the following **open** intervals or singleton values.

| Tag | $\kappa$ | Tag | $\kappa$ |
|---|---|---|---|
| low | $(3,16/5)$ | raised | $(16/5,10/3)$ |
| fast | $(13/4,67/20]$ | regular | $(3,7/2)$ |
| short | $(3,10/3)$ | wide | $(3,7/2)$ |
| high | $7/2$ | high2 | $(7/2,11/3)$ |
| earlier | $(7/2,18/5)$ | later | $(18/5,11/3)$ |
| hi | $(7/2,15/4)$ | edge | $15/4$ |
| top | $(15/4,4)$ | absent | only $>3$ |

### Repeating the return without losing the discrepancy

In the output of T followed by $0a$, in $A$ units, we have
$$
 K_{\rm new}=A^3-A^5+O_A(6),\qquad V_h^{\rm new}=a A^2+O_A(3).
                                                                    \tag{5}
$$
Indeed $L_0-I^3=O(12)$, and the slot-two scalar beyond $-aY^6$ gives $aY^{10}+Y^{11}=-A^5+O(12)$. Its carry is $O(12)$ since the two lower slots have input bounds 2 and 4. For the odd slots the terms through order below 6 are $aY^4+Y^5$ and agree with $aA^2$ there. The positive even shift in rooted units has leading term $Y^3$. Thus the difference of even roots at slots 2 and 1 has exact order $3/2$ in new units from $\epsilon_2-\epsilon_1$.

At a further $0a$ use $X,J$ for the **current** T coordinates, $J=\beta X^2+E$, $E=hX^3+\Delta_{\rm old}$. Now (5) supplies $K$ and $L=\beta X^6+O(9)$. Retaining one more order in (4) gives
$$
 T_*=(-\beta-a)X^6+X^4E+(-1-a\beta)X^7+O(8).
$$
This identity is checked by [jets.py](jets.py). Since $A^3=-aX^6+O(9)$, the remainder after removing $gA^3$ is $(h-g)X^7+X^4\Delta_{\rm old}+O(8)$. Hence
$$
 \kappa_{\rm new}=
 \begin{cases}
 7/2 &g\ne h,\\
 2+\kappa_{\rm old}/2 &g=h,\quad 3<\kappa_{\rm old}<4 .
 \end{cases}                                                       \tag{6}
$$
The second branch is a genuine propagation of information across arbitrarily many intervening zeros. The mapping of the interval tags in return_test is just (6).

One more short test is useful. From R take $a=c=-\beta$ in (2), now in current units. The new label is $a$. Using (5) gives
$$
 E'=aX^5(E+X^3)+O(9).
$$
Thus $t'=(5+\operatorname{ord}(E+X^3))/3\in[8/3,3)$ if $h\ne-1$ or the required $\kappa$ is known. For fresh the corresponding expression has leading term $aX^5E$ at $5+t<8$. In this case the odd roots differ from $\beta X^2$ by order at least $t$ (§4), so even their cubed errors are later since $3t>5+t$. Both inputs have the $j=1$ column and the nonzero slot-2 minus slot-1 endpoint difference. By (2) this gives $k'=9/2$, the X flag. For the three refinements Xfast, Xi and Xm the $t'$ ranges are those of early, Pi and Pm, respectively. For Xi use $31/10<\kappa<103/28$, for Xm use $\kappa\ge15/4$. Only the precision tags lying within the indicated ranges are used. Xfast includes $h\ne-1$ and the fresh case. The entering tail has even spread $5/3$ between slots $h\ge2$, by the common $\epsilon_h$ there, the next scalar gap, and the preceding odd differences of order at least $10/3$ before the sign. Thus one more pair from X gives the full spreads of P. In particular at $b=0$ it gives P with its $t'$ range preserved by the odd formula. Outside this test the column still updates normally.

## 4. The zero following a tie

In the remainder of this section orders are initially measured at the T just **before** the tied sign. Suppose $\beta=a\ne0$. After the tie and zero call the state G and write
$$
 H=E+P_0,\qquad e=\operatorname{ord}H,\qquad
 P_h=X^3+aX^4+O(9/2).
$$
Here $H$ denotes the new first coordinate. If $t<3$ then $e=t$. Otherwise use the two separate R tests in §3. In particular if $e>3$ the tied sign itself read 3.

The positive even roots at G are $P_h+O(6)$, hence have pairwise differences $O(9/2)$. The odd roots have bound
$$
 m=\min(3e,15/2)\quad(e<3),\qquad m=9\quad(e\ge3).
$$
For the latter case use (5) before the tie. For the former use $M_h=O(\min(t,5/2))$ and cube it. The exact first odd carry has cost $t+3+e$ and the higher carries obey the same needed bound. In all cases $m>2e$.

### Reading another zero from G

The first order stays $e$. The odd roots now have leading term $X^9$ when $e\ge3$ and order strictly above $3e$ when $e<3$. The positive even roots are $O(\min(m,3e))$. These facts follow from the shift, with the first odd carry costing at least $2e+m$. The higher odd carries are bounded by the same required precision. This gives the following cases.

* $e<3$ gives weak Z with $j=0$.
* At $e=3$ we have $H=\gamma X^3+o(3)$, $\gamma=-1$ if the preceding $g=1$ and $\gamma=1$ if $g=0$. The former gives weak Z with $j=-1$. The latter gives $j=1$.
* For $e\ge3$ a second zero gives plus. In fact the positive even roots then have order at least $\min(9,3e)$, and the odd roots at least $\min(27,2e+9)$, enough for $e<4$.

For $G0s$ in the $g=0$, $e=3$ case, let $Y,I$ denote the first two coordinates immediately before $s$. Then $Y=H+O(9)$, and $I-Y^3$ has order $3\kappa$. Indeed the difference between the first positive even root of G and $H$ starts with $-E$ at $\kappa<4$, while the new slot-one carry costs at least 15. In $B-sA^2$ of §3 the term $Y^2(Y^3-I)$ therefore wins at $6+3\kappa<18$. This gives fresh with $t'=1+\kappa/2$. All odd roots give the same leading discrepancy because the even roots of G agree through orders below $9/2$. For $e>3$, $Y\sim H$ and $I\sim X^9$, so $-Y^2I$ wins at $2e+9$ and $t'=1+9/(2e)$. In both computations $A$ has order $2e$, the $K$ immediately before $s$ has order at least 27, and the odd roots there differ from $I$ by $O(27/2)$. The slot-two calculation as in (5) gives $k'\ge5$ since $3\cdot27/2>10e$. For $e>3$ compare $1+9/(2e)$ with $20/9$, $9/4$, $7/3$ and $5/2$. In particular a fast tag gives inter. An interval crossing $7/3$ can use n if below $18/5$ since $k'\ge5$. For $e=3$ and $\kappa\le67/20$, fresh can be refined to fit. At $e=3$ the odd spread after the sign is at least 18. The shifted even cube before the sign costs at least 27, the odd carry costs at least 18, and the scalar terms below 18 are common across slots.

### Reading a sign from G

Let $c$ be this sign and $A,B$ the result. In the previous units,
$$
 A=-cH^2+O(m),\qquad B=X^9+cH^4+O(\min(12,5e)).
$$
The even roots differ from $A$ by $O(m)$ and the odd roots from $B$ by $O(\min(27/2,6e))$. For the spreads use the cubed differences of the even roots of G, the common sign scalar terms through $H^5$, and the carry bounds. The $X^9$ in $B$ comes from a cube of $P_1+O(6)$. In $B-cA^2$ the first neglected cross term has order at least $2e+m$.

If $2<e<9/4$, the discrepancy starts at 9 and yields T with $t'=9/(2e)\in(2,9/4)$. At $9/4$ the two terms in $B$ can meet. Section 5 supplies that test. For $9/4<e<3$ we have the interior state I below. If an interval straddles a threshold the generator may simply disallow the sign.

When $e\ge3$ the order of $A$ is $2e$ and $B\sim X^9$. A further sign $s$ gives
$$
 X'=X^9+O(12),\qquad J'=-cH^6+O(\min(27,8e)).
$$
Indeed the shift dominates the first slot, and cubing the even root at $-cH^2+O(9)$ gives the second. The new even spread is at least $27/2$ and the odd spread at least 27 before renormalization. For $e>3$ this gives T with label 0 and $t'=2e/3$. For $e<10/3$ this gives near. For $e<7/2$ we can also use wide. For $7/2<e<15/4$ use inter. At $7/2$ use [the coefficient calculation](coupled.md) and at $15/4$ use n. For $e>15/4$ use early. To check the spreads needed for the latter two cases, the incoming R has even spread at least $5/3$ between indices at least two. At G the positive even roots therefore differ by $O(5)$ and after $c$ the odd spread is at least 15 by cubing. After $s$ the even spread is at least 15, giving $5/3$ in the new units. For $e=3$ we have label $-c$. If $\operatorname{ord}(H-\gamma X^3)=\kappa<4$, the leading difference of $H^6$ and $X^{18}$ has order $9+3\kappa<21$, proving $t'=1+\kappa/3$. Compare with $15/4$ to get s, wide or mid, and with $11/3$ for near. With no known $\kappa$ only the label is used. The alternative zero after $c$ at $e=3$ is the bridge in §5.

### The interior state and its exit

Renormalize to the **current** first order, again writing $X,J$. State I means a common $q=\operatorname{ord}J\in(3/2,2)$, with spreads
$$
 U_h-X=O(p),\quad p=\min(3/2,5q/6),\qquad
 V_h-J=O(v),\quad v=\min(5/2,3q/2).
$$
The sign from G above gives $q=9/(2e)$ and precisely the required bounds by division by $2e$. Either next sign replaces $q$ by $3/q$. Indeed the new orders are $q,3$, with leading roots $J,X^3$. The new differences have orders at least $v,3p$ in the old units by the scalar gaps and carries. Dividing by $q$ yields the stated bounds for $3/q$. A second sign restores the ratio and cubes the two old leading terms. Thus the speed flag $+1$ can mark the larger ratio $>5/3$ in the cases where it is supplied. A sign changes the flag to its negative. Flag 0 uses no extra restriction.

The same zero-exit calculation will also be used immediately after $Gc$ for $3<e<4$. There $q=9/(2e)\in(9/8,3/2)$ and the bounds hold with $p=q$, $v=3q/2$. We do not iterate a sign by the I rule there.

After zero, in the current units,
$$
 Y=X+J,\quad I_0=U_1^3-XJY,\quad
 I_0-Y^3=O(h),\qquad h=\min(3p,2+q,3q)>3q-2 .
$$
Here $h>3$. Positive even roots are $V_i+O(3)$ and the odd roots differ from $I_0$ by $O(h)$. This follows by cubing the even inputs and using the exact first odd formula. A second zero gives plus when $q>3/2$ and weak Z with $j=0$ otherwise, since $3q>3$ and the first odd carry after the second zero costs at least 5.

Instead append a sign $a$ after that zero. The first coordinate is $A\sim-aX^2$. The term $V_1^3$ from the shift wins in $B-aA^2$ at $3q$, since $2+h>3q$ and $6>3q$. The analogous term at each rooted slot has the same leading coefficient and the odd spread is at least $\min(3v,6)$ in the old units. The even spread is at least 3. For the new slot two, the difference from $A^3$ costs at least $\min(3h,10,9q)$, by cubing the preceding odd spread, using the slot-two scalar gap and the carry bound. This gives the following cases.

* For $q>3/2$ the result is T with $t'=3q/2$ and $k'>2+t'$ (substitute $p$ in the bound). If $q>5/3$ then $k'\ge5$ and the preceding zero gave $j=1$ with the required strict positive even bound. This proves fresh. In particular the odd deviations from $aA^2$ all have order $t'$.
* From $9/8<q<3/2$ this gives T with flag s when $3q/2>2$, and I with ratio $3q/2>5/3$ when $3q/2<2$. In the latter case the even and odd spreads just given suffice. These are the two tests at $e=27/8$ on the $Gc0a$ branch. An undecided threshold is omitted.

There are three refinements for an odd number of **further** signs in I after $Gc$, with $9/4<e\le5/2$. Before the zero the representative leading pair after one such sign is $(X^9,-cE^6)$ in the original T units, because $H\sim E$. Each additional pair cubes the leading terms. After $0a$ the new first coordinate and discrepancy therefore have leading terms
$$
 (-aX^{18},-cE^{18})
$$
up to those same common cubings. In particular $t'=e$. At $e=7/3$ the cubed discrepancy relative to the seventh power has coefficient $ca$, since the original nonzero leading unit is in $\mathbb F_3$ and its 18th power is 1. This also holds for seven with unknown sign. At $7/3<e<5/2$ use inter. At $e=5/2$, $E^2\sim\zeta X^5$, so the shifted term adds $-c\zeta$ to all three $d_h$ of the $j=1$ column. Indeed the pre-sign positive even roots now have order exactly $5/3$, and their cubes contribute at that endpoint, leaving the even update unchanged. This explains the exceptional initialization in the half row. In the seven case after a C input, and for half after an initial strong Z sign, [coupled series §3](coupled.md) proves two stronger tests through arbitrarily many such pairs.

More generally the two possible I ratios, written in terms of the original $e$ at G, are $9/(2e)$ and $2e/3$. The associated T orders on exit are $27/(4e)$ and $e$. For early both ratios exceed $5/3$ and each T order is in fit. For $e=5/2$ the first gives exactly $27/10$. For P or fit the second ratio exceeds $5/3$. For Pi the first T order is inter, and for Pm it is mid. For mid and inter themselves the first ratio is above $5/3$ and the second exit can reuse the same interval. These are the speed choices in interior. In the transient case $e>3$ the $Gc0s$ comparison is $27/(4e)$ against 2. When it is greater and $e>16/5$ the order is in near, and when it is smaller the I ratio exceeds $5/3$. The fast interval remains strictly below $27/8$.

## 5. The second entry and the resonance at $9/4$

Suppose T takes a nontied sign $a$, then zero. Use $U=M_0=\gamma X^2+E$, $\gamma=\beta-a=\pm1$, and $V=P_0=X^3+O(4)$ from §2. The positive even roots after $a$ differ from $U$ by $O(5/2)$ and the odd roots from $V$ by $O(9/2)$. The zero preserves order 2. Its first three coordinates are
$$
 Y=U+V,\qquad I=M_1^3-UVY,\qquad K_0=P_1^3+O(18).
$$
This is ZL. In its own units the positive even roots have order $3/2$ and the odd roots have order at least 3. Another zero gives plus by the shift and the slot-one carry. After a sign $s$ the resulting T satisfies, in the original units,
$$
 A=I-sY^2\sim-sX^4,\qquad E_*=B-sA^2=X^9+X^{11}+o(11).
$$
To see the second correction, $P_1^3=X^9+O(12)$ and $Y^5-Y^2I=Y^2(V^3+U^3-M_1^3+UVY)$. Only $Y^3UV$ contributes at 11, with coefficient $\gamma^4=1$. All other displayed terms in the exact formula of §3 cost at least 12. For higher slots the odd inputs before $s$ are $U^3+O(7)$ and the cubed positive even roots are $X^9+O(12)$. The sign scalar and carries give the required even spread 6. To see the stronger odd spread 12 after $s$, the shifted terms agree through orders below 12, the two scalar terms are common there, and the odd carry costs at least 12. This proves (1), in fact with odd spread at least 3 in the new units.

Thus $t=9/4$ and $E_*^4\sim u A^9$ for $u=-s$. The pair rule preserves both statements by cubing. All uninterrupted signs remain available. If such a T takes a tie and a zero, the next sign $c$ from G has leading label $c+u$ because $E^4\sim u X^9$. For the extra test put
$$
 \eta=\operatorname{ord}(E^4-uX^9)-9
$$
at this T. When $0<\eta<3/4$ is known, the new discrepancy has exact ratio $2+\eta/(9/2)$, hence flag s. Indeed in §4 the difference from $(c+u)A^2$ begins with $X^9-uE^4$ up to order $9+3/4$. Replacing $E$ by $E+P_0$ costs at least that much, as do all other errors. Without that information only the label is used.

### When the extra test is justified

In the direct case above, if the **incoming** T had $t>20/9$, the relative correction to $A^9$ costs strictly more than 2 in the old units. In $E_*^4$ the relative correction costs exactly 2, hence $\eta=1/2$. This includes columns without an exact order as the column already gives $t\ge7/3$. When $2<t<20/9$ the first relative correction to $A$ comes from $E$ in $Y$ and costs $t-2$, hence $\eta=9(t-2)/4<1/2$. In this case the code uses bridge, which retains the test only until a further pair. The direct flag persists under **all** pairs by [the determinant argument](coupled.md). All flags that authorize the extra test give near on exit.

### Bridge at $e=3$

For $Gc0$ in §4, put $U=-cH^2+O(9)$, $V=X^9+O(12)$ after the sign. These have orders 6 and 9. Their spreads are at least 9 and $27/2$. Repeating the shift calculation above gives ZL and, after $s$,
$$
 A=-s H^4+O(15),\qquad E_*=X^{27}+X^{33}+o(33)
$$
in the original units. Indeed $Y^3UV$ has leading term $X^{33}$ because $H\sim\pm X^3$, while the cubed even difference in $Y^2(U^3-M_1^3)$ costs at least $12+27=39$, and $V_1^3=X^{27}+O(36)$ where $V_1$ is the rooted odd slot after $c$. The same spread bounds suffice for (1). Thus again $t=9/4$ and $u=-s$. When $\operatorname{ord}(H-\gamma X^3)=\kappa<11/3$, the correction in $A^9$ costs exactly $9(\kappa-3)<6$ above its leading power. It precedes any correction in $E_*^4$. Thus $\eta=9(\kappa-3)/12$. For $\kappa>11/3$ instead $\eta=1/2$. Use direct when the resulting $\eta\ge1/4$ is ensured, bridge when only the immediate test is used. A range containing $11/3$ can discard both.

## 6. Short tests when the column does not suffice

All words in this section are in the orientation with initial sign 1. Negating the input and all signs negates the output by the residual identity. The generator records candidate words at entry, retains only matching pair prefixes, and uses a discrepancy or contact test only **after** the indicated signs. See [the complete table of guards](jet-tests.md). All earlier stops must already pass by the other rules.

### Three pairs from plus or R

Write $X=-z^2$ at the T just after sign 1, choosing $z$ with leading term the preceding first coordinate. This is legitimate by ordinary unit square-root recursion since 2 is invertible. Use $z$ units in this paragraph. Out of plus, with $x=-z^2$,
$$
\begin{split}
 U_1&=x+z^{10/3}+O(11/3),\\
 U_i&=x+z^3+z^{10/3}+O(11/3),\qquad i=2,3,\\
 V_i&=x^2+z^5+O(6),\qquad i=0,1,2,3 .
\end{split}
$$
This uses the low scalar coefficients in §1. The earlier input has odd roots $O(4)$ and positive even roots $O(2)$, so $z$ differs from its first coordinate by $O(3)$.

At R keep the $i=2,3$ even formulas, strengthen the $U_1$ error to $O(4)$ by (5), and use
$$
 V_0=x^2+u,\quad \operatorname{ord}_z u\ge6,\qquad
 V_1=V_0+O(7),\qquad V_i=x^2+O(6)\ (i=2,3).
$$
Here the preceding $Y$ differs from $z$ by $O(2)$. Its odd roots are $Y^3+O(4)$, so the shifted contribution cancels the $Y^3$ term of $X$ when taking differences. In the odd spread the shifted contributions differ by $O(15/2)$ by (1) before the return. The slot-three scalar gap is 7, and the slot-three carry costs at least 7 by the one-third improvement (even inputs of cost 2 and at least 3).

Use (2) three times. The four starting pairs suffice since each update removes one pair. The following table gives the final $E'$ in $z$ units, with first-coordinate order 54.

| Input | Six signs | $E'$ up to the indicated error |
|---|---|---|
| plus | 111111, 121111 | $z^{137}+O(138)$ |
| R | 111111, 121111 | $z^{120}u^3+O(140)$ |
| R | 222111, 222211 | $z^{138}-z^{120}u^3+O(144)$ |
| R | 222122, 222222 | $z^{120}u^3-z^{138}+O(144)$ |

These are polynomial checks in [jets.py](jets.py). Each stored expression is a polynomial plus an unknown of known minimum order. Multiplication propagates both remainders. Cubing triples the precision by Frobenius. The second row here applies if $\operatorname{ord}_X E<10/3$ is known. In the last two rows use $u-z^6=E+X^3$ of known order below 4 in $X$ units. The late cases in remember require a further calculation in [the short tests](jet-tests.md). All resulting ratios lie strictly between $5/2$ and 3. The initial even spreads between slots $h\ge2$ are at least $5/3$ in $X$ units, sufficient here also just for slots 2 and 3 and their successors. Thus $k\ge5$ by (2), and the improved odd spread gives P.

For the fixed test of §3, take just the first pair $1c$ after the initial sign 1 out of plus. Now $\beta'=0$ and in $z$ units the new $X=-z^6+z^8+O(10)$, $J=z^{15}+O(18)$, $K-X^3=z^{27}+O(33)$, $L=O(45)$. Substitution in (4) gives $F=z^{41}+O(42)$, also checked by the script.

### Contact after two zeros

For the final two orientations we need only the polynomial of [Minimum §1](../Minimum.md) and the local expansion of [Zero and 89 §3](../Zero-and-89.md). Write $Y,I$ for the first two coordinates at a high entry or after T followed by 00. For initial sign $\sigma$ and six signs 222111 or 222211 in the orientation above, the test at the **next tied sign** is the word $W=12221112$ or $12222112$ or its reflection. The positive roots have the required weights $9/2,3$ for odd and positive even slots. With $C_\sigma=Y^5+(1+\sigma Y)I$, the output is
$$
 Y^{126}C_\sigma^3+Y^{141}(Y^4-\sigma I)+O(>146).
$$
High therefore gives order 141. For the T followed by 00 case, using the original T coordinates $X,J,K,L$, direct substitution of the two zero maps gives
$$
 C_\sigma=-X^2K+X^5+L+XJK-\sigma X^3K+O(13/2)
          =(2\beta-\sigma)X^6+X^4E+O(\min(13/2,3t)).
$$
This last error bound explicitly allows $t<7/3$. If $\sigma\ne-\beta$ the result has order 144. In the matching case $t<7/3$ gives $138+3t$, since $3t>4+t$. For $t>7/3$ the answer is 145. At equality with known leading term $E^3\sim X^7$ the order is also 145. For residue the second coefficient settles the cancellation as in [coupled series §2](coupled.md).

For a column with $t=7/3$, keeping $K-X^3$ explicitly gives
$$
 C_\sigma=X^4 E-X^2(K-X^3)+O(7),\qquad
 F_W=X^{138}\big(E^3+X^7-X^{-6}(K-X^3)^3\big)+O(146).
$$
To see the first error, expand the first equality for $C_\sigma$ above with remainder $O(7)$ before replacing $K$ by $X^3$. In $Y^5$ the correction $2X^4 J$ cancels the $X^4J$ from $I$, and $L-\beta X^6=O(7)$. For the second formula $Y-X=O(2)$, and the $126$th power raises the relative gap by at least a factor nine.

Through orders strictly below $15/2$ in the parentheses the test is $D+z(1+C)$, as in [Zero and 89 §3](../Zero-and-89.md). For a complete column include the endpoint in units of $Y_{\rm col}^6 y^3$. Cubing $E$ contributes $d_0$, the seventh power contributes $\zeta c_0$, and the cubed even difference contributes $-\zeta(c_1-c_0)$. Their sum is $d_0-\zeta(c_0+c_1)$. Nonzero suffices. The ninth-sign test of [the short tests](jet-tests.md) goes one step further when the endpoint also vanishes. All these readings divided by 54 lie in $(5/2,27/10)$. The first seven signs are processed by the ordinary rules, which also supply the stronger spreads by their end.

These cases exhaust the emitted blocks. Inside a block the proof supplies a common first-coordinate order at every intermediate stop. The graph uses only complete blocks and their prefix tries. In particular no terminal observation can cure a preceding undecided stop.

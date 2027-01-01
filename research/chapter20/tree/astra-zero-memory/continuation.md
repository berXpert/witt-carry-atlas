# When every further sign works

This extends [the local argument](arithmetic.md) at the endpoint of its column expansion. Among the consequences are cylinders of completely free signs, a repeatable family with two unbounded run lengths, and a stronger lower bound on the dimension of the strict set for 35. These are research arguments conditional on the same local lemmas. The [separate generator](continuation.py) retains the earlier graph as a sublanguage.

## 1. A coefficient that survives every pair sequence

Use T with first coordinate $X$, label $\beta$, second coordinate $J$, and discrepancy $E=J-\beta X^2$. Assume at each place that $X=\zeta z^2$ with $\zeta=\pm1$, and
$$
 U_h/X-1=c_h z+O_X(2/3),\qquad V_h-J=O_X(3).
$$
The subscript indicates the order unit. The coefficients $c_h\in\mathbb F_3$ are common to both places, with $c_0=0$ and $c_h$ constant for $h\ge2$. In the applications $\zeta$ is common too. If all coefficients using a square root vanish one may work in an extension. Suppose
$$
 \frac{E}{X^2}=d z+q X^{2/3}+W,\qquad
 \operatorname{ord}_X W=\tfrac12+\epsilon,\qquad
 0<\epsilon<5/18,\quad \epsilon\ne1/6.                            \tag{1}
$$
Here $d,q\in\mathbb F_3$ and the order of $W$ are common. The coefficient of $W$ need not be known.

**Claim.** All choices of further uninterrupted signs give strict survival. At each pair boundary the new $t$ is common and lies in
$$
 \{2+r_i:i\ge1\}\ \cup\ [5/2,25/9),\qquad
 r_i=(1-3^{-i})/2 .
$$
After a nonempty sequence of pairs with nonzero final label, $t<5/2+5/54<8/3$.

In particular (1) applies with $c_h=d=q=0$ at any P with $5/2<t<25/9$ and $t\ne8/3$. It can also start at exactly $5/2$ or $8/3$ if one knows the next term.

### The row read from the end

Start a reference $Y=X$ and **cube the reference and $z$** at each pair. Keep $X,J$ for the actual current slots. Put
$$
 u_h=U_h/Y-1,\quad v_h=V_h/Y^2-\beta,\quad u=u_0,\quad v=v_0 .
$$
Throughout, $u_h-u=c_hz+O_Y(2/3)$, $v_h-v=O_Y(1)$, and
$$
 u=A Y^{1/3}+O_Y(4/9),\qquad v=B Y^{1/3}+O_Y(4/9).
$$
Initially $A=B=0$. For the pair $a,c$ set $b=\beta-a$, $\ell=a-cb^2$. The new coefficients are $A'=A+\ell$, $B'=B+aA$ and $c'_h=c_{h+1}-c_1$. These statements and the following more precise update follow from (2) of [the local argument](arithmetic.md), in **old** reference units,
$$
\begin{aligned}
 u'&=u^3+Y(\ell+a(1+cb)u+cbv)+c_1 z^3+\eta Y^{5/3}+O_Y(16/9),\\
 v'&=v^3+a u^3+\xi Y^2+O_Y(7/3),\\
 \eta&=-c\big((B+aA)^2+ab A^2\big),\qquad
 \xi=-aA^6+cb^4 .
\end{aligned}                                                       \tag{2}
$$
Indeed the normalized intermediate first term is $b+v+a u-a u^2$. In the even update its quadratic terms of order $2/3$ give $\eta$. Replacing either factor by its error costs at least $1/3+4/9$ before multiplication by $Y$. The odd update uses $(1+u)^6=1-u^3+u^6$. The spread follows by subtraction across slots. Thus the coefficients in (2) are determined without assuming that a tied difference has already been read.

For the two components $(1+u,v-\beta)^{\mathsf t}$ the linear part of (2) is
$$
 L_i(T)=
 \begin{pmatrix}1+a(1+cb)T&cbT\\a&1\end{pmatrix}.
$$
One step denoted by 1 cubes the argument. One step denoted by $T$ multiplies it by the old $Y$. These steps commute across adjacent times since $(Yf)^3=Y^3 f^3$. Hence ordinary polynomial products over $\mathbb F_3$ represent any fixed length of time. A term of degree $j$ transports order $r$ to
$$
 \tfrac12+(r-\tfrac12)3^{-j}.
$$
At the target boundary $n$ use the row $(\beta_n,1)$. Its value gives $v_n+\beta_n u_n$. One must still subtract $\beta_n u_n^2$ for the actual normalized discrepancy.

Define the suffix rows by $R_n=(\beta_n,1)$ and $R_{i-1}=R_i L_i$. Let $k=\deg R_0$ be the maximum of its component degrees. **The row degree never decreases as we work backwards.** A term from the second component contributes in direction $(a,1)$ and the shifted term from the first in direction $(a(1+cb),cb)$. These directions are independent, their determinant being $-a$. If the first component has the top degree, the degree increases. In particular for $i\ge1$,
$$
 \deg R_i^{(2)}\le k,\qquad \deg R_i^{(1)}\le k-1.                 \tag{3}
$$
If $\beta_n\ne0$ and $n>0$ then $k\ge1$.

### Order separation

The part strictly below $1/2$ comes from $R_0(1,-\beta_0)^{\mathsf t}$. Its constant term vanishes by the label rule $b=\beta-a$. A first nonzero coefficient at $i$ gives $r_i$. If this polynomial vanishes identically then $R_0^{(1)}=\beta_0 R_0^{(2)}$, so **the coefficient acting on the second input has degree $k$**. The highest power acting on $W$ therefore gives a nonzero term at gap $\epsilon/3^k$ above $1/2$. Lower powers acting on $W$ arrive strictly later.

The endpoint terms from $d z,c_1z^3$ have known common coefficients in the final root units. Even if they cancel, the following list accounts for all possible competitors. Measure gaps above $1/2$ in multiples of $3^{-k}$.

* The original $q$ term and each $\xi$ term have gap $1/6$ or at least $1/2$. They start at order $2/3$ in their own units. A term from $\eta$ starts at $5/9$ in new units and has the same gap alternatives by the **first** bound on the first component in (3). All these monomials are known powers of the reference with common coefficients.
* The even and odd remainders start at $16/27$ and $7/9$ in new units. By (3) both have scaled gap at least $5/18$.
* The final quadratic correction starts at $2/3$. If $k=0$ it vanishes, since then the label is zero or $n=0$ and $u=0$. Otherwise its scaled gap is at least $1/2$.

Consequently only a common coefficient at the endpoint or at scaled gap $1/6$ can precede the indicated term of $W$ when the interior vanishes. Neither can collide with it. This proves the claimed orders, including the improvement when $k\ge1$. The first sign of a pair reads $t$ on a tie and 2 otherwise, and the second reads 3 in starting units. This proves the assertion also for odd stops and for infinite streams.

## 2. Obtaining the hypothesis

### Short tests and single-zero returns

The [guarded polynomial calculation](pair_jets.py) checks that all its winning orders for early lie strictly to one side of $8/3$ on each specified interval. An endpoint equality is allowed only at an excluded endpoint. The contact calculation for group C from contact or base is separate and can give **exactly** $8/3$. In the generator we omit the extra inference from group C whenever the original label is the combined plus flag. Other ways of reaching early used here are a pair from P with $b\ne0,\ell=0$ giving $(5+t)/3<8/3$ and two signs from G with $15/4<e<4$ giving $2e/3<8/3$. We never infer (1) just because early persists at $b=0$.

For instance at the strict entry the first sign 1 and any one of
$$
 111111,\quad121111,\quad222111,\quad222211
$$
give $t=137/54$ for the first two and $141/54$ for the other two, with P spreads. These are the explicit signs and contact computations of [§6](arithmetic.md). The earlier stops pass by the column. Including reflection gives **eight disjoint seven-sign prefixes** after each of which every further sign works. Thus the fair-sign probability of indefinite strict survival is at least $8/2^7=1/16$ just from these cylinders.

For a return R with $E=hX^3+\Delta$, $3<\kappa<10/3$, take the opposite repeated pair $a=c=-\beta$. By (5) and the following calculation in [§3](arithmetic.md),
$$
 E'=a X^5(E+X^3)+O_X(9),\qquad X'=X^3+O_X(4).
$$
Subtract $a(1+h)(X')^{8/3}$. The substitution error has order at least $8+1/3$, so the remainder has order $(5+\kappa)/3\in(8/3,25/9)$ in new units. This is (1), including when $1+h=0$. From fresh or fit the corresponding pair gives $(5+t)/3\in(5/2,8/3)$. In both arguments the $j=1$ even expansion has already undergone one pair. Also, from G at $e=3,g=0$, the exit $0s$ has $t=1+\kappa/2$ by [§4](arithmetic.md). Use (1) for $\kappa\in(3,10/3)$ or $\kappa=7/2$.

For clarity, the $j=1$ starts just used have $U_h-X=\epsilon_h y^3+O_y(10/3)$ where $y$ is the first coordinate just before the sign and $X=-s y^2+O_y(3)$. The preceding odd differences cost at least $10/3$ by [§§3–4](arithmetic.md), and the even scalar and carry bounds give the displayed expansion. Replacing $y$ by $z\sim y$ with $X=-s z^2$ preserves it. The same facts apply to the interior exits below with $q_{\rm I}\ge 5/3$. At equality the odd spread after the sign still costs at least 3 in new units. The chronology of these spreads is used in §4 below.

### Interior exits following a half-order tie

Here $x$ is the first coordinate before a tie with $e=5/2$. After the tie and zero use G, then take $c$ and any number of signs in I. If the total number from G is odd, $0s$ gives $t=27/10$ and the fresh spreads. This satisfies (1).

When the total is even, assume $E^2=\zeta x^5+O_x(11/2)$, as for the first sign out of plus. Write the signs as $c,d$ followed by $n$ pairs and use [the interior calculation](coupled.md) in units with the common cubings undone. Its $Y,J_*$ have orders $9,15$ in $x$ units. Append $0s$ and write the new first coordinate as $A=-s z^2$ with $z\sim Y$. For the new discrepancy $E_*$ the estimate is
$$
 z=Y+O_Y(5/3),\qquad E_*/z^5=\theta+O_Y(2/3),\qquad
 \theta=J_*^3/Y^5 .
$$
Except at $n=0,c=d$, (7) and its proof give $0<\operatorname{ord}_Y(\theta+c\zeta)<1/3$. Thus (1) holds with $d$ there equal to $-c\zeta$, $q=0$ and $\epsilon$ half that gap.

At $n=0,c=d$ the first gap is exactly $1/3$. Retain the next term of the same calculation,
$$
 Y=x^9+\beta x^{12}+x^{13}+O_x(27/2),\qquad
 J_*^3=-c\zeta x^{45}(1+O_x(9/2)).
$$
Indeed $H^3 E P_0=x^{13}+O_x(27/2)$ since $H=E+P_0$, $P_0=x^3+O_x(4)$ and $E^4=x^{10}+O_x(21/2)$. Thus
$$
 \theta=-c\zeta(1+\beta x^3+x^4+O_x(9/2)),\qquad
 z^{1/3}=x^3+\beta x^4+x^{13/3}+O_x(9/2).
$$
Subtracting $-c\zeta(1+\beta z^{1/3})$ leaves a nonzero term of order $13/3$ in $x$ units, since the tied label $\beta$ is nonzero. As $z^{4/3}=A^{2/3}$ this gives (1) with $\epsilon=13/54$. In particular the single resonant gap need not terminate the sign argument.

## 3. Passing twice through an isolated sign

This calculation concerns the difficult part of the previous graph's [exact worst case](sharp.md). Let $\Phi_{c,s}$ mean a tie, zero, sign $c$, zero, sign $s$. Requiring the next tie gives two consecutive copies with intervening signs fixed by their labels. Start with $E^2=\zeta x^5+O_x(11/2)$ and $e=5/2$ as above. All orders until the end of the calculation are in **original $x$ units**.

After the first tie and zero the first coordinate is $H=E+x^3+O_x(4)$. After $c$ the first two coordinates are
$$
 A=-cH^2+O_x(15/2),\qquad B=x^9+cH^4+O_x(12).
$$
The even and odd spreads are at least $15/2,27/2$. After $0s$ the first coordinate and discrepancy are
$$
 X_1=-s H^4+O_x(25/2),\qquad E_1=x^{27}+x^{29}+o_x(29).
$$
For the latter formula put $Y=A+B$, $I=U_1^3-ABY$ in the exact single-zero formula of [§3](arithmetic.md), using $U_1$ after $c$. The shifted term starts with $B^3=x^{27}+O_x(30)$. The term $Y^2(Y^3-I)$ contributes $Y^3AB\sim x^{29}$. The even-root difference in it costs at least $10+3\cdot15/2$, and the remaining terms cost at least 30.

The next tie and zero give $H'=x^{27}+x^{29}+o_x(29)$ since $3\operatorname{ord}_x X_1=30$. The next sign $d$ gives
$$
 A'=-d(H')^2+O_x(75),\qquad B'=X_1^9+d(H')^4+O_x(120).
$$
In particular $(B')^3=-s H^{108}+o_x(272)=-s x^{270}+o_x(272)$, since the relative gap at least $1/2$ in $H^2$ becomes at least $27/2$ in its 54th power. The I ratio is now $5/3$. After $0a$, write $X_2=-a z^2$, $z\sim A'$. The exit estimates give $z=A'+O_{A'}(5/3)$ and $E_2=(B')^3+O_{A'}(17/3)$. Consequently
$$
 E_2/z^5=sd(1-x^2+o_x(2)).
$$
Here the coefficient uses $(1+x^2+o_x(2))^{10}=1+x^2+o_x(2)$. Thus (1) holds at this exit with $\epsilon=2/108=1/54$. In particular **every** further uninterrupted sign works on all these branches. No limit on the number of following sign pairs enters the estimate.

## 4. Combining these rules with the earlier graph

The additional label D records the conclusion of §1 with its current label and spread phase. At phase 0 we start directly at a proved half case of §2 or §3 with $c_1=0$. At phase 1 one pair has advanced the endpoint differences and $c_1$ can be nonzero. At phase 2 all $c_h$ vanish. The remaining starts from §2 enter D only **after** an extra pair, with the starting spread phases described there. A pair always advances the phase, capped at 2. At nonzero label D has $t<8/3$ because either a pair has occurred or the direct start has $t=5/2$.

* After $00$ use the contact test for zero label or the nonmatching sign, and plus otherwise.
* After $0s$ the return has $g=1+s\beta$. At phases 0 and 2, $k_{\rm even}=\operatorname{ord}_X(K-X^3)\ge5$ and (4) of [the local argument](arithmetic.md) gives $\kappa=(4+t)/2$. Use short for nonzero label and regular for zero label. At phase 1 retain $g$ only.
* A nontied sign and a zero give ZL with the direct test since $t>20/9$. A tie and a zero give GD with $e=t$. Thus $7/3\le e<8/3$ and it cannot equal $27/11$ by the alternatives of §1. A zero now gives finite by [the Z guards](jet-tests.md). Either sign gives I with $9/(2e)>5/3$. Retaining just the positive speed and model n suffices. Under later signs the negative speed need not assert any upper bound, and the positive speed recurs every two signs.

The earlier rules remain available at their own states. The extra words may coincide with or extend an earlier block. [The generator](continuation.py) expands all choices as a nondeterministic digit graph, then follows **sets of possible proofs for the same digit word**. A digit is omitted only if this set becomes empty. All auxiliary trie vertices are prefixes of proved blocks. For an infinite digit word the tree of consistent partial proofs is finitely branching, has a node at every depth, and therefore has an infinite branch. The determinization counts a word once, regardless of how many proofs it has. Only after that step do we require the universal condition on signs when counting full masks.

## 5. Additional starts and returns used by the generator

[continuation_jets.py](continuation_jets.py) checks the following finite identities with the same independent remainder variables as [the other short tests](jet-tests.md). As there, reflect to initial sign 1 before reading a suffix. The oriented square-root sign is $\zeta=-1$ and is reflected along with the coordinates.

### Four signs after the first

For the plus starts, including all flags combined under that name in a T column, put $X=-z^2$ at the first sign. After the four signs 1111, 1122, 1211 or 1222 write $x,E$ for the new first coordinate and discrepancy. In $z$ units,
$$
 x=-z^{18}+O(24),\quad \operatorname{ord}E=45,\quad
 E^2+x^5=m z^{92}+O(93),\quad m=\pm1 .
$$
Thus $E^2/(\zeta x^5)=1+\mu x^{1/9}+O_x(1/6)$ with a known nonzero $\mu$. Choosing the sign of the new square root to match the leading term gives (1) with $\epsilon=1/9$. The two pairs have already made all $c_h$ zero. This alone covers **eight five-sign cylinders**, a quarter of the fair-sign space. Together with the disjoint group C seven-sign cylinders at strict entry, the lower bound on indefinite sign survival becomes $9/32$.

For the close start the two suffixes 1122, 1222 instead give early with $t\ne8/3$ by the same finite check. The exact interval of extra orders for the distinguished variable lies in $(0,3/2)$ in thirds, contained in the tested $(0,2)$. Start D after one additional pair. The generator also rechecks group C from Z at strict, high, outer and base, where the combined plus guard deliberately omitted it. For the first three these are polynomial tests. Base comes from I followed by two zeros, so the contact order is $3q_{\rm I}\in(9/2,6)$. The reading is $126+9q_{\rm I}<144$ by the contact polynomial. All cases have the P spreads and $t\ne8/3$. The final label after the three pairs is opposite the initial sign.

### A return after two signs in I

Now take a tie, zero, two signs $c,d$, zero and sign $s$ after a half-order T. Set $f=E^2/(\zeta x^5)$ at that T. In the notation of §2, for the cases here [the two-sign formulas](coupled.md) give
$$
 \frac{Y}{x^9}=1+(c-d)H^4/x^9+\beta x^3+O_x(4),\qquad
 \frac{J_*^3}{-c\zeta x^{45}}=f^9+O_x(9/2).
$$
In particular the inverse fifth power introduces the **same** linear coefficient as $Y/x^9$. Put $\alpha=\operatorname{ord}_x(\theta+c\zeta)$, $\theta=J_*^3/Y^5$. For $0<\alpha<3$ use (1) with $\epsilon=\alpha/18$ at the new sign, phase 0. Also for $0<\alpha\le3$ and $c=\zeta$ use the opposite-pair test called slow in [the coupled proof](coupled.md). The latter only needs the common positive gap $\alpha/9$ in $Y$ units. All other requirements of that test come from the I spreads and the endpoint coefficients after $0s$.

* At the four-sign suffixes above, $H^4/x^9=x(1-\mu x^{1/9}+O_x(1/6))$. Hence $\theta/(-c\zeta)=1+(\mu+c-d)x-(c-d)\mu x^{10/9}+O_x(7/6)$. If the coefficient at 1 vanishes then $c-d\ne0$, so the next one works.
* At suffix 22 from plus, put $u=z^5+\delta$ for the discrepancy immediately after the first sign, with $\delta=O_z(6)$. The check gives $x=-z^6+O_z(9)$ and
  $E=-z^{15}+(z^{10}-z^{11})\delta-z^{17}+O_z(18)$.
  This implies $f=1+O_x(1/6)$, enough for $\alpha=1$ if $c\ne d$. When $c=d$ we use only three starts. At outer, $6\le\operatorname{ord}_z\delta<7$, hence $\alpha=9(\operatorname{ord}_z\delta-5)/6<3$. At strict and high, respectively, $f=1+z^2+o_z(2)$ and $f=1+o_z(2)$. The tied label is $-1$, so $\beta x^3\sim z^{18}$ and in either case $\alpha=3$.
* At the initial sign from finite, $u=z^5+\delta$ with $16/3<\operatorname{ord}_z\delta<20/3$, excluding $17/3$. Thus $f-1$ has order $g=(\operatorname{ord}_z\delta-5)/2>1/6$ in $x$ units, different from $1/3$. The gap is 1 for $c\ne d$ and $\min(9g,3)$ for $c=d$.

These uses of slow are justified for exactly the words emitted. They do not require every half column to satisfy the stronger input estimate of §2.

### Three further refinements

1. **The fixed test from finite and below.** Out of these Z states use $u=z^5+\delta$ as above, now with $5<\operatorname{ord}_z\delta<20/3$ excluding $17/3$. After the initial 1 take $1c$. As for the fixed test in [§6](arithmetic.md),
   $X'=-z^6+z^8+O_z(10)$, $J'=u^3+O_z(18)$, $K'-(X')^3=z^{27}+O_z(30)$, $L'=O_z(45)$. Indeed (2) cubes the incoming odd errors of order 6 and the even endpoint difference at the next slot is $z^3+O_z(10/3)$ before the pair. In (4) this gives $F=z^{41}+z^{24}\delta^3+O_z(42)$ if $\operatorname{ord}_z\delta\ge16/3$. For smaller orders allow also $O_z(26+3\operatorname{ord}_z\delta)$ from the product. The winner is common, strictly after 39 and at most 41 by the exclusion. Thus $0s$ gives regular.
2. **A residue with coefficient zero.** For G with raised or fast order, $0s$ gives $t=1+9/(2e)$ in $(7/3,22/9)$. For earlier, later or high2, two signs give $t=2e/3$ in the same interval. This is exactly the [residue condition](coupled.md) with $\delta=0$.
3. **The bridge at $\kappa=13/4$.** At a nonzero T label with half and ordinary h test, or an X flag, the return with opposite sign has $g=0$, $\kappa=13/4$ by (4). Take a tie, zero, sign and zero. This is the bridge of [§5](arithmetic.md) with $\eta=3(\kappa-3)/4=3/16$ at the following L. Its stronger direct conclusion holds. Indeed in [the two-series proof](coupled.md) the first new correction in the fourth-power test, when present, has gap either $r_i-1/4$ or $r_i+1/(4\cdot3^i)-1/4$ for $i\ge1$. None equals $3/16$ since the reduced denominator of either divides $4\cdot3^i$. If the original correction wins, its order is also common. Thus after arbitrarily many pairs the needed gap at nonzero label exists and lies in $(0,1/4)$.

## 6. What the union proves

The graph has 11,727 block labels, 51,982 vertices in its nondeterministic trie and 155,149 reachable nonempty sets of proof options for a fixed word. After minimization there are 4,090 digit states. The simultaneous-mask construction then has 4,349 live sets, minimized to 842. Its first omitted mask is twelve uninterrupted signs. The single-run limits by spacing remain 1, 9, 11 and 11 as in [the earlier graph](README.md).

Two useful **repeatable** families are now available. In each, every sign assignment is allowed and blocks can be mixed in any order.

* $ss0(ss)^n0s^j000$ for all $n,j\ge1$. In the simultaneous graph the state after ss0ss is fixed by ss. After another zero and one sign, the finite forward orbit under a sign is live and every member returns to entry on 000.
* $ss0s0ss0s0s^j0000$ for $1\le j\le11$. At $j=8$ already three zeros suffice. This includes the old extremal pattern with **all 16,384** assignments, compared with 13,056 in the smaller graph. The argument proves no universal assertion about length 12 in the last run.

For length 15 we get 32,717 full masks covering 14,010,987 words, and 14,344,207 of the $3^{15}$ words including partial masks. The minimum retained fraction is $31/32$, attained for example on 0s0s0s0ss0sss0s. The exact row bounds from the [same cylinder flow](README.md) are as follows.

| Counting | Lower growth | Strict upper | Lower exponent |
|---|---:|---:|---:|
| Digits | 2.99946571110809 | 2.99946571110810 | 0.99983787532 |
| Full masks in base two | 1.99784223592773 | 1.99784223592774 | 0.99844266199 |
| Digits in full masks | 2.97098905535099 | 2.97098905535100 | 0.99115486316 |

In particular the unrestricted strict dimension for 35 exceeds **0.99983787532**. The digit graph still has an upper growth bound below 3. Any upper dimension bound inferred from it applies only to this sufficient language.

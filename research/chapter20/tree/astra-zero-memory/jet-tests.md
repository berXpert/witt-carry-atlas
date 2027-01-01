# Precision and guards for the short sign tests

These calculations supplement [§6 of the local argument](arithmetic.md). The first sign is 1, after reflection if necessary. The strings in [returns.py](returns.py) are suffixes **after** that first sign. Candidate tests are retained only through matching pairs and give no permission for an earlier undecided stop. At the end of a matched suffix the tag early means $5/2<t<27/10$ and the stronger spreads of P.

## 1. Checks in the filtered polynomial ring

[pair_jets.py](pair_jets.py) works in characteristic three with weights in thirds of a unit. In each computation $X=-z^2$ at the starting T. One variable (number 0) may have a specified order varying over an interval. Others are independent error terms. A coefficient equal to zero modulo three is removed only on identical monomials, even when several distinct monomials have equal minimum weight. Different rooted slots are given separate errors. Reusing an expression preserves the same variable names. This matters when a shifted slot enters a later correction by two different routes.

At first weight $d$ (in thirds), (2) is applied to each remaining rooted pair. In the even and odd outputs keep terms strictly below
$$
 c_A=\min(6d,9d/2+66),\qquad c_B=\min(10d,15d/2+66)
$$
respectively. In $H=J-aX^2$ the cutoff $\max(c_A-2d,c_B-6d)$ suffices since the other factor of $H^2$ costs $2d$ and the other three factors of $H^4$ already cost $6d$. All weights are positive. Each discarded part and the original error bound of (2) are covered together by a new variable at the cutoff. A final subtraction uses the last odd cutoff. The sole late refinement below replaces an entire slot by a separately justified expression.

A monomial of stored weight $k$ and distinguished degree $m$ has weight at least $k+m h$ when the variable has extra weight $h$. For a claimed winner the actual weight is exactly this expression, since it uses no other unknowns. The program checks strict minimality throughout each open interval by comparing the affine differences at both endpoints and excluding identical lines. Closed left endpoints are checked separately. At an infinite right endpoint one uses the slope. In that case the winner has degree zero, also allowing a zero input series. Comparing the winning line to $5d/2$ and $27d/10$ proves the stated open bounds. For P the reference is $x=z^2$ instead and the same calculation uses two pairs.

## 2. Initial series

Write $Y,I$ for the first two slots of Z, and choose $z\sim Y$ with $X=I-Y^2=-z^2$. For sign 1 the starting discrepancy $u=V_0-X^2$ is exactly
$$
 u=K_Z+Y^5-Y^2I-I^2-Y^7-Y^8+IY^2(I-Y^2).
$$
For the strong starts we use $V_i=V_0+O(6)$ and
$$
 U_i=X+\epsilon_i z^3+z^{10/3}+z^{11/3}+O(4)\quad(1\le i\le3).
$$
Indeed $\operatorname{ord}I\ge4$ and the preceding odd roots cost at least 4. Thus $Y-z=O(3)$. The positive even roots at Z cost at least 2. This gives the needed sign carry bounds 4 and 6 for the even and odd slots. The scalar terms are checked in [jets.py](jets.py). For $i=4$ only $U_4=X+z^3+O(10/3)$ is needed.

Let $\delta=u-z^5$. The following table records the guards. Every row except the final three uses the strong starts. The contact condition means that the two words of group C give early, including the required orientation.

| Generator label | Additional information used | Tests |
|---|---|---|
| strict | $I=o(5)$, $\delta=-z^7+o(7)$ | A, B, C, D, E |
| high | $I\sim Y^5$, $\delta=z^7+o(7)$ | A, B, C, E |
| outer | $4\le\operatorname{ord}I<5$, $\operatorname{ord}\delta=2+\operatorname{ord}I$ | A, B, C, D, E |
| contact | contact condition and either outer or $\delta=o(7)$ | A, B, C, D |
| plus | $\delta=o(7)$, possibly missing the matching contact test | A, B, D |
| base | $\delta=O(6)$ and contact condition | A, B, C |
| below | $u=z^5+\delta$, $5<\operatorname{ord}\delta<20/3$, $\operatorname{ord}\delta\ne17/3$ | A, B, C, D, E |
| middle | same open interval, possibly $17/3$ | C, D, E |
| close | $u=-z^5+\delta_*$, $5<\operatorname{ord}\delta_*<11/2$ | A, B, C, D, E and the $22$ return test |

In the final three rows $V_i-V_0=O(6)$ still holds. Only $U_i=X+\epsilon_i z^3+z^{10/3}+O(11/3)$ is required for $1\le i\le3$. The preceding $V_i-I$ have order at least $11/3$, the positive even roots cost at least 2 and $Y-z=O(2)$. These conditions suffice by taking differences in the sign update. For close the $22$ test is exactly the final calculation in [the coupled proof](coupled.md), since $K-X^3=O(10)$, $U_2-U_1=z^3+O(10/3)$ and $u/z^5+1$ has positive order less than $1/2$.

Here are the tested groups. A superscript $*$ in this table denotes a single arbitrary sign.

| Group | Oriented suffixes |
|---|---|
| A | 111111, 121111 and $1{*}$ followed by 112111, 112211, 221111, 221211 or 222211 |
| B | 11212111, 12212111 |
| C | 222111, 222211 |
| D | 22111111, 22111211, 22112211 |
| E | 22211212, 22221212 |
| R only | 222122, 222222 |

For instance in the first A test from plus the leading term is $z^{137}$, and from below it is decided by comparing $z^{137}$ with $z^{120}\delta^3$. This is the reason for excluding $17/3$ in just those tests. In group E from strict the order is $423=360+9\cdot7$, while from outer it is $360+9\operatorname{ord}\delta$. The first-coordinate order is 54 after six signs or 162 after eight. The exact inequalities, including all omitted-error comparisons, are reproduced by the script. Group C for contact and base uses the separate contact proof, since the six-sign precision alone need not suffice.

### The R start

Use $u$ itself as the variable, with $\operatorname{ord}_z u\ge6$. The first positive even root is $X+z^{10/3}+O(4)$ and $V_1-V_0=O(7)$ by (5) and §6. The remaining slots use the weaker even expansions and $V_i-V_0=O(6)$ above. At $g=1$ use $u=-z^6+o(6)$, at $g=-1$ use $u=z^6+\Delta$, at $g=0$ use $u=\Delta$. A known $\Delta$ has order $2\kappa$.

* B always applies. A applies when $g\ne0$ or $\kappa<10/3$ is known. Some later readings of A are justified just below.
* C, D and R only apply when $g\ne-1$ or $\kappa$ is known. E uses $g\ne-1$ or a known $\kappa<11/3$.

### Later readings of A

Here $g=0$, $\kappa\ge7/2$ and the first pair begins with 1. In this computation $U_2,U_3=X+z^3+z^{10/3}+O(4)$. Indeed $Y=z-z^2+O(3)$, so the corrections in $Y^{10/3}+Y^{11/3}$ at order $11/3$ cancel. The incoming odd roots agree to $O(4)$ and the positive even carry is $O(4)$.

We need the first nonzero correction to $V_1-V_0$. In the slot-one formula the two terms of order 7 are $-Y^7$ and $-IY^4$, giving $+Y^7$. At slot three the scalar coefficient at degree 21 vanishes, checked in [jets.py](jets.py). The carry at weight 21 is $-Y^{21}$. Indeed it is minus the square of the slot-two scalar (order 6) times the shifted slot-two input (leading $Y^9$). All other shifted inputs cost more per weight. At most two slot-two scalars may occur, and paying the remaining weight of 9 at rate 1 forces this term. The pure two-slot carry has coefficient $-1$. The shifted odd-root difference costs at least $15/2$. Taking the cube root gives
$$
 V_1-V_0=Y^7+O(22/3)=z^7+O(22/3).
$$

Let $B_1$ now denote slot one **after the first pair**. The slot-two scalar of the first sign is $-X^6+X^{10}+O_X(11)$. The carry of order 10 in $X$ is $-X^{10}$, because the two slot-one inputs start at $X^3$ and $X^4$. With any slot-zero variable, reaching weight 9 costs at least 12. Thus the order-ten terms cancel. All second-sign corrections to $B_1$ cost at least 22 in $z$ units, since the intermediate first coordinate has order at least 7. Consequently
$$
 B_1=V_1^3-X^6+O(22)=u^3+z^{21}+O(22).
$$
This is the late substitution in [pair_jets.py](pair_jets.py).

Divide A into basic (the two length-six words and the words ending in 222211), left (ending in 112111 or 112211) and right (ending in 221111 or 221211). The verifier tests exactly these guards.

| Return data | $B_1$ | Additional A tests |
|---|---|---|
| $\kappa>7/2$ | $z^{21}+o(21)$ | basic and left |
| $\kappa=7/2$, previous $h=1$ | $-z^{21}+o(21)$ | basic and right |
| $\kappa=7/2$, previous $h=-1$ | $o(21)$ | left and right |
| previous row with $\kappa_{\rm old}<10/3$ | order $12+3\kappa_{\rm old}\in(21,22)$ | basic also |

The equalities at $7/2$ use $u=h x^7+x^4\Delta_{\rm old}+O_x(8)$ for the preceding T first coordinate $x=z+O(2)$, by (6). For example after 10102, reflected to initial sign 1, this last row has $\kappa_{\rm old}=13/4$. For the suffix 111111 the verifier gives order $120+\operatorname{ord} B_1=141.75$ in $z$ units, hence formal order 567 at the tied stop 101022222222. Dropping the slot-two carry would incorrectly predict 140 in $z$ units.

### Matching contact after nine signs

The two additional oriented suffixes 21121112 and 21121212 keep the ordinary T column. They only affect the following **two-zero** test. In either case, for $X,E$ at the end of the nine signs, $X$ has order 162 and
$$
 \operatorname{ord}_z(E^3+X^7)=1216 .
$$
The function ninth checks this, including the nonvanishing comparison at order 1216, on the strong starts, R, and the below starts with $\operatorname{ord}\delta>16/3$ (marked finite). After four pairs $K-X^3$ is $O_X(5)$. The formula at the end of [§6](arithmetic.md) thus proves the matching contact test at exactly $145.5+1/162$ in $X$ units. This extends the finite examples in [Conservation 54 §2](../Conservation-54.md) to the specified classes. These two suffixes and the other short tests are stored in disjoint prefix branches.


## 3. Where the Z guards come from

* At entry use $I=o(5)$ as in Beyond 35. A zero out of Z with $j=0$ gives strict, with $j=-1$ it gives high. In both cases $K_Z=O(9)$ at the new start. Likewise T followed by 00 has $I=-Y^5+o(5)$ and $K_Z=O(9)$. The contact proof determines whether one orientation needs plus. From ZL another zero gives outer with $\operatorname{ord}I=9/2$, since the shifted even cube dominates the carry at 5.
* For G followed by one zero, $e<3$, the new first odd order is exactly $9/e$. Before division, the shifted cube starts at 9. The carry costs at least $2e+m>9$. Positive even roots cost at least $m/e\ge5/2$, and the odd roots differ by order at least $\min(27/2,2e+m)/e\ge9/2$. For $e\le9/4$ this gives outer when the tag ensures the inequality. Otherwise one can use the weaker final rows of the table. In these rows $\operatorname{ord}\delta=2+9/e$ since $K_Z$ is later. The only possible threshold for A and B here is $e=27/11$. For n, f and an unrestricted inter use middle. Column inter has $e=2+r_i$, which cannot be $27/11$ since the reduced denominator of $r_i$ divides a power of three times two. Residue inter is below $22/9<27/11$. The other ranges used in below also exclude the threshold. The finite subdivision has $e<27/10$ and hence $2+9/e>16/3$.
* For $e=3,g=1$ a zero gives $j=-1$. If the regular test holds, $I+Y^3$ has order $\kappa$ in $Y$ units, by cubing $H+X^3$ as in §4. This gives close, since the $Y^2(I+Y^3)$ term has order $2+\kappa<11/2$ and $Y-z=O(2)$. With no test the code uses weak and no extra word.
* For G followed by 00, $e>3$, the new odd order is $2+9/e$ by the carry, and the positive even bound is $9/e$. In particular $27/e>4+9/e$, so $K_Z$ is later than the term that determines $\delta$. This gives outer. For $e=3,g=0$ the intermediate odd coordinate differs from the intermediate first cube by order $\kappa<4$ in its own units. The final $I$ starts with $-Y^5$, the positive even bound is 3 and the higher odd bound at least $9/2$. The contact $Y^5+(1+\sigma Y)I$ has order $2+\kappa<6$ for either orientation by the same comparison as in §4. This gives contact.
* For the two-zero exit of I, including the transient $q<3/2$ after G followed by a sign, use the formulas of §4. In units just before the zeros the positive even bound after both is 3. Slot one after the second zero comes from the cube of $V_1+O(3)$ plus the carry of order 5. The contact for either orientation has order $3q$, since $2+h>3q$ and $3q<6$. For $q>3/2$ this gives the contact condition and the weights of §6. If $q>5/3$ then $I\sim -Y^5$, giving $\delta=o(7)$. If $q<5/3$ the shifted cube wins at $3q$, so the result is outer. When $5/3$ is not excluded use base. For $q<3/2$, $3q=27/(2e)$ ranges from $27/8$ to $9/2$. The odd differences cost at least $\min(3v,5)>11/3$ and $K_Z$ costs at least 9. The comparison to 4 is at $27/8$, that to $11/3$ at $81/22$. This gives the outer, middle and finite choices for this exit, since $27/8>10/3$.

All starts used here have enough even spread between slots $h\ge2$ that after two pairs the bound reaches the whole tail, as in §2. The odd spread is already at least 3 and is preserved. This gives P at each successful terminal test. The P calculation with initial label zero also checks the two tests 1212 and 2121, where the distinguished variable is the incoming discrepancy $u$ of $z$-order strictly between 5 and 6.

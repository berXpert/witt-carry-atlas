# Testing an entire sign tail with a polynomial row

This supplies the sign tests of [refinement.py](refinement.py). See [the return argument](refinement.md) for the other edges. The proof uses the conventions of [arithmetic.md](arithmetic.md), the row calculation in [continuation.md §1](continuation.md) and the guarded computations of [jet-tests.md](jet-tests.md). All orders used in a test are common at the two local places. Individual error series may differ.

## 1. Starting the row proof part way through a run

Work after a sign 1 and at least two further pairs. Reflect initially for sign 2. Start the reference at $Y=-z^2$ and cube it at each pair. At the present boundary write
$$
 p=X/Y=1+u,\qquad q=J/Y^2+\beta=v-\beta .
$$
Here $v=J/Y^2-\beta$. We use this test on the strong and R inputs of [the short tests](jet-tests.md). In particular $u=A Y^{1/3}+O_Y(4/9)$ and $v=B Y^{1/3}+O_Y(4/9)$ by the same induction as for (2) of the row proof. The two start at order at least $1/2$. The even endpoint differences have disappeared since they advance by one slot at each pair and are constant from slot 2 on. The current spreads are at least $5/3,3$. We separately verify the current $t\in\{7/3,5/2\}$. Any sign string used to reach this point must already pass at every earlier stop.

Record the terms of $p,q$ of order strictly below $1/2$ as polynomials $P,Q$ in $T$, where index $i$ denotes $Y^{r_i}$, $r_i=(1-3^{-i})/2$. These are coordinate vectors for a linear action. Multiplication by $T$ represents a shift, with the time convention of [the row proof](continuation.md). We have $P(0)=1,Q(0)=-\beta$. The program checks both the index form of all low terms and common coefficients through the endpoint. In particular the sign of $Y^{r_i}$ in positive $z$ powers is $(-1)^i$, since $(3^i-1)/2$ has the parity of $i$.

For any polynomial row $R$ of degree $k$ acting on $(p,q)$, normalize the part **above** $1/2$ as follows. A term of order $1/2+\alpha$ acted on by shift $j$ has scaled gap
$$
                  \mu=3^{k-j}\alpha .
$$
Equivalently divide that part by the positive reference monomial of order $1/2$, raise it to the $3^{k-j}$ power, multiply by $(-1)^j$ and by the row coefficient, and sum. This description is independent of how many unshifted cubings are used to realize the row. In particular it compares exact coefficients even at coincidences of gaps. In the program $Y=-z^{d/3}$, where $d$ is in thirds of a $z$ unit. For $X$ and $J$ the corresponding indices are $l=1,2$. For stored weight $i$ the scaled gap times $2d$ is
$$
 (2i-(2l+1)d)\,3^{k-j}.
$$
All variable multiplicities must also be multiplied by $3^{k-j}$. Equality of the resulting weight and the list of variable names means equality of the entire monomial, including its power of $z$. This check preserves dependencies between the two coordinates.

Apply this operation first to
$$
                            R_*=(-Q,P).
$$
The sign change on $Q$ cancels division of $X$ by a negative reference. We require a common nonzero term at a scaled gap $0<\mu<5/18$ different from $1/6$, with no preceding positive gap except possibly a common term at $1/6$. The computation compares all retained terms up to this first witness, including independent error variables. A zero polynomial row is excluded since $P(0)=1$.

**Why this one row suffices.** For any nonempty list of further pairs, let $R$ be the backward row of §1 of the sign proof. Below the endpoint its value is $R(P,Q)^{\mathsf t}$. Its constant coefficient vanishes by the label update. If nonzero its first surviving term gives $t=2+r_i$ for some $i\ge1$. Otherwise $P R=R^{(2)}R_*$, and $R^{(2)}\ne0$ by the nonzero determinant of the product and $P\ne0$.

Multiplying a row by a nonzero polynomial of degree $m$ multiplies the normalized series by its leading coefficient times $(-1)^m$, plus a linear combination of its third, ninth and higher Frobenius powers. Indeed only the top shift keeps the original gap, and each lower shift multiplies it by another power of three. Thus the witness property is equivalent on the two sides of multiplication. The first positive order and its coefficient are preserved up to a nonzero common factor. If it is $1/6$, remove that term and repeat below $5/18$, since the cube of that term starts at $1/2$. This works separately on each actual series and therefore transfers common coefficients too. Applying this twice to the row identity proves the property for $R$.

The errors added by **future** pairs are precisely the ones bounded using (3) of [the sign proof](continuation.md). Coefficients at the endpoint and at scaled gap $1/6$ are common. The remaining errors have scaled gap at least $5/18$. The final quadratic term either vanishes or has scaled gap at least $1/2$ because a nonzero final label forces $k\ge1$. This proves survival for all remaining signs. At nonzero label the order is below $8/3$, and at zero label it is below $25/9$. The possible values below $5/2$ are the discrete $2+r_i$. The spreads stay strong, so we may enter phase 2 of D immediately.

The functions interior, projected and rows in [transverse.py](transverse.py) check 41 suffixes from plus and 39 from R, at budget 66. The latter uses a single unrestricted variable of lower order 6 in $z$ for the incoming discrepancy. Every claimed leading term in this calculation is independent of it. The generator permits these words only from the empty prefix of the indicated initial column and only when the base pair rules can read each pair. Truncating an ordinary forward column at relative order $7/9$ at every step would need a separate justification. A later shift can lower an earlier high relative order. This is why we keep the correlated finite expansions until the test and then use a backward row.

## 2. A simpler test and its precise inputs

With strong spreads after at least two pairs, let $E=J-\beta X^2$. At a common gap $0<\epsilon<1/6$ either of the following suffices to enter D in phase 2.
$$
 \operatorname{ord}_X E=5/2+\epsilon,\qquad
 \operatorname{ord}_X(E^2+X^5)=5+\epsilon.
$$
The first is immediate from (1) of the sign proof. For the second choose $X=-w^2$ with $E\sim w^5$. This root exists since $E^2\sim-X^5$ and we can choose the sign separately at each place. In $(E-w^5)(E+w^5)$ the second factor costs $5/2$, proving (1) with the same gap. Only the order of the remaining term is needed.

Use (2) of [the local argument](arithmetic.md) as in [the jet calculations](jet-tests.md). For budget $B$ replace both occurrences of 66 in the cutoffs by $B$. Seal the final discrepancy at $5d/2+B$. For the square test verify first the lower bound $5d/2$ on the discrepancy, so all discarded products are covered when we seal at $5d+B$. Any earlier seal is still a separate error variable. An arithmetic optimization in [pair_jets.py](pair_jets.py) reduces the multiplication cutoff for a power by the minimum weight of a factor still to come. No omitted term can then contribute below the final cutoff. Frobenius powers cube monomials directly.

[The short lists](transverse.py) are suffixes after 1. Use budget 66 for these additional tests. Here $h$ denotes extra order in thirds over the input variable's stored weight. All open intervals with infinite upper endpoint have winners independent of the variable, hence include a vanishing input. Tests at a closed left endpoint compare all terms again at that point.

| Label | Polynomial input | Extra order $h$ |
|---|---|---|
| strict, high | corresponding input | $(0,\infty)$ |
| plus | contact | $(0,\infty)$ |
| contact | contact or outer | $(0,\infty)$ or $[0,3)$ |
| outer | outer | $[0,3)$ |
| below, finite | weak | $(0,2)$ or $(2,5)$ |
| close | close | $(0,3/2)$ |
| R with $g=0,1$ | R or positive respectively | $(0,\infty)$ |
| R with $g=-1$ and known $\kappa$ | minus | $(0,6)$ |

These are exactly the ranges from [the short tests](jet-tests.md). The positive list is used for both $g=0$ and $g=1$, with their separate input series. A two-zero plus restricted to one orientation uses the same list on the other orientation as contact, since both have $\delta=o(7)$. For Z the generator checks the earlier stops by a walk in the base rules. For R it uses the same filter as §1. The tests verify 81 square and 28 direct comparisons, counting the different guards separately.

## 3. Looking deeper after zeros

Use $Y,I$ for Z. We require $U_i=O_Y(3)$ for $i>0$, $V_i=O_Y(9/2)$ and one of the following more precise statements.

* Tall means $I=O_Y(19/3)$. The root entry at 35 after 000 has first three ordinary slot orders $(1,7,13)$, by [Conservation 54 §4](../Conservation-54.md), with the other bounds from [Beyond 35](../Beyond-35.md). The formal input also works. A further zero from strict, high, tall or shallow gives tall by the exact first odd formula. Likewise T followed by 000 has the tall bounds since after 00 the first odd order is 5. ZL followed by 00 qualifies since after one zero the first odd order is $9/2$ and the positive even bound is 3.
* Shallow means $5<i=\operatorname{ord}_Y I<6$ is common. From G with $9/4<e<3$ the first zero gives first odd order $9/e$ and positive even bound $5/2$ by [the Z guards](jet-tests.md). The next zero gives $i=2+9/e$ from the carry, since the shifted cube costs at least $15/2$. Positive even roots now cost at least 3 and the positive odd roots at least $9/2$.
* For the two-zero test below use Z immediately after T followed by 00 with the contact test for both signs. Then $I=-Y^5+O_Y(6)$ by the expansion of $C_\sigma$ in [§6 of the local argument](arithmetic.md). This is also valid on the indicated D exit at zero label.

Here are the extra terms used in prepared. Let $X=-z^2$ after 1, $z\sim Y$. Thus $Y-z=O_Y(4)$. By the exact discrepancy formula of [the short tests](jet-tests.md),
$$
 E=z^5-z^7-z^8-z^2 I+O_z(9)+O_z(3+\operatorname{ord}_Y I)
$$
where the last error accounts for replacing $Y^5$. We use this displayed formula only for tall or shallow. In the shallow case replacing $Y^5$ costs $3+i>8$ and is later than the required term $2+i$ even if it falls below 9. Thus the actual inputs used are
$$
 \begin{array}{ll}
 \text{tall:}& E=z^5-z^7-z^8+O_z(25/3),\\
 \text{shallow:}& E=z^5-z^7+\Delta,\quad \operatorname{ord}_z\Delta=2+i.
 \end{array}
$$
Also use
$$
 \begin{aligned}
 U_1&=-z^2+z^{10/3}+z^{11/3}+z^4+O_z(13/3),\\
 U_4&=-z^2+z^3+z^{10/3}+O_z(11/3),\\
 V_j&=V_0+O_z(19/3)\quad(1\le j\le3).
 \end{aligned}
$$
For the scalar terms [jets.py](jets.py) inverts the integral ghosts through slot 12 with truncation strictly below degree 2674. In particular the coefficient of degree 12 in slot 2 is 1, the odd scalars in slots 3, 5, 7 have no order-six term after rooting, and slot 8 below degree 297 has support $162,243,270$. The shifted even inputs cost at least $9/2$, shifted odd inputs at least 9. For even carries the preceding odd scalar costs 4 and the next cheapest rate is at least 6. For odd carries the preceding even scalar alone would give 6, with the next cheapest rate at least $3\cdot 9/2$. In both cases at least one third of the weight pays the higher rate by [the carry convention](arithmetic.md). The same bounds when taking differences with the first slots suffice, with the exact slot-one carry costing at least 9. For indices above 4 use only $U_j=X+z^3+O_z(10/3)$ and $V_j=V_0+O_z(6)$.

For an initial pair 22 compute the **first** even root of the result to one more order. In the first sign formula $J=X^2+E$ and $H=J+X^2=-X^2+E$. The extra term $-JX^2 H=X^6-X^2 E^2$ starts at $z^{12}$ with coefficient 1. Thus the first root after the pair is
$$
                   U_1^3-X^4+X^5+H^2+z^{12}+O_z(13).
$$
This is the exact_first substitution. No other slot receives this substitution.

The file [transverse.py](transverse.py) supplies 33 suffixes and the corresponding budgets in order. They use 60 for three tests, 170 for eight, then two copies of $(651,490,220,220,220,220,77)$ and two of $(490,248,248,490)$. The nominal order of the shallow variable is 7, with $0<h<3$. Tall has an ordinary independent error starting at $25/3$. The verifier obtains 34 square and 32 direct tests across the two lists. The four length-ten suffixes starting in 22 use the direct test, so the graph can also keep early and enter D after a further pair. Earlier stops are checked using strict, without the extra precision. The 22 length-twelve suffixes resolve the next sign as well as the entire sign tail.

## 4. A second use of the contact test

Take the two-zero start of §3 with $C=Y^5+(1+Y)I$, after reflection to sign 1. We know $\operatorname{ord}_Y C\ge6$. Write $\delta=E-z^5$. In this case
$$
 z^5=Y^5-Y^3 I+O_Y(11),\qquad \delta=-Y^2 C+O_Y(9).
$$
For the second equality use $K_Z=O_Y(9)$ and expand the exact formula. After adding $Y^2 C$ the only possible terms before order 9 are $-Y^8-Y^3 I$, which cancel to that precision. Thus the distinguished variable $\delta$ in the verifier has lower order 8. With budget 140 it checks, for either suffix 22211212 or 22221212,
$$
 E_{\rm out}/z^{405}
       =-z^{-45}\delta^9-z^3\delta^3+z^{28}+O_z(29).
$$
The first order on output is 162 in these units.

If $C\sim\theta Y^6$ with $\theta=\pm1$, the terms at order 27 add to $2\theta$ and are nonzero. Otherwise the ordinary matching-contact test gives
$$
 F_W/Y^{117}=Y^9 C^3+Y^{28}+O_Y(29)
              =-z^3\delta^3+z^{28}+O_z(29),
$$
of common order strictly below 29 by [§6 of the local proof](arithmetic.md) and the [ninth-sign calculation](jet-tests.md). For $6<\operatorname{ord}C<19/3$ the ninth-power term has order $27+9(\operatorname{ord}C-6)$, strictly later than $27+3(\operatorname{ord}C-6)$. For $\operatorname{ord}C\ge19/3$ it costs at least 30. When the leading order of $C$ above 6 is unspecified, this dichotomy still gives the same order as the known contact value. The order-6 case is distinguished at both places by the common coefficient $2\beta-1$ in the expansion for $C$. Hence the two suffixes give early, with ratio in $[432/162,434/162)$. In particular this proof permits $8/3$, and makes no automatic inference of a free sign tail at that value. The auxiliary state ZTEC uses only these two words and their reflections.

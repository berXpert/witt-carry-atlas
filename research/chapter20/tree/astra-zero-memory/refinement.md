# Retaining a residue through more than one interruption

This extends [continuation.md](continuation.md). The resulting [generator](refinement.py) includes the older proof choices. The new tests within a sign run, the two-zero contact test and the deep entry after more zeros are in [transverse.md](transverse.md). For all notation, order units, basic guards and intermediate stops use [the local argument](arithmetic.md). The letters $a,b,c,d,j,k$ in sign positions are elements of $\{1,-1\}$, read as 1 and 2. All equalities of coefficients are in characteristic three.

## 1. Transporting the leading coefficient through I

Suppose the label at a T before a tie is $b$, with first coordinate $x$ and common discrepancy order $e\in(9/4,3)$. The tie reads $e$ and zero preserves that order. Keep the G first coordinate $H\sim E$ in $x$ units. Take any positive number of signs starting with $c$ before the next $0a$. They remain in I. By [the I exit](arithmetic.md), up to raising both leading terms to a common power of three, the new first coordinate $A$ and discrepancy $E_*$ are as follows.

| Sign count after G | I ratio | $A$ | $E_*$ | New relative order |
|---|---|---|---|---|
| odd | $9/(2e)$ | $-aH^4$ | $x^{27}$ | $27/(4e)$ |
| even | $2e/3$ | $-ax^{18}$ | $-cH^{18}$ | $e$ |

The first row follows from the leading pair $(-cH^2,x^9)$, the second from $(x^9,-cH^6)$. The leading discrepancy after the zero and sign is the cube of the prior odd root in both cases. A further pair cubes both terms. This calculation is essential when an exact order lies on the boundary between two intervals.

From $e=5/2$ the odd row gives $27/10$, and from $e=7/3$ it gives $81/28$. In these two cases the new coefficients satisfy respectively
$$
      E_*^{10}\sim -a A^{27},\qquad E_*^{28}\sim -a A^{81}.
$$
For example $H^2/x^5$ has leading coefficient $\pm1$, so $H^{108}\sim x^{270}$. For seven use $H^3/x^7$ in the same way, obtaining $H^{324}\sim x^{756}$. The odd row from inter and mid gives respectively the intervals
$$
        \mathrm{pi}=(27/10,81/28),\qquad \mathrm{pm}=(81/28,3).
$$
These are the four labels of OG after an immediate tie and zero. For the two exact labels store also the sign $a$ above. Thus at the new G we have $H^{10}\sim-bx^{27}$ or $H^{28}\sim-bx^{81}$, with $b$ the stored sign.

From OG a zero gives below since $2+9/e\in(5,16/3]$. A sign gives OI, retaining $c$ and parity. The **even** row now has I ratio above $5/3$, gives fresh (fit for $27/10$), and preserves the same type with stored sign $a$ on the next tie and zero. The coefficient in each case follows by raising the old relation to the 18th power. There is no bound on the number of returns.

On the **odd** row use these facts.

* At $27/10$, $q_{\rm I}=5/3$ and $E_*\sim bc\,z^5$ for $A=-a z^2$, $z\sim-cH^2$ after undoing common cubings. Indeed $(-cH^2)^5\sim bc\,x^{27}$. The endpoint update of [the half exit](arithmetic.md) therefore applies with added coefficient $bc$. We request no small-gap assumption.
* At $81/28$, $q_{\rm I}=14/9$ and $E_*^3\sim ab A^7$. This gives seven with its coefficient.
* On pi and pm use inter and mid respectively.

An alternative 00 exit from OI gives contact when the I ratio differs from $5/3$, and base otherwise, by [the Z guards](jet-tests.md). Likewise, when the original G has early, either row has order strictly between $5/2$ and $27/10$. We retain that information on a further tie and zero.

### Other entries and two comparisons

From G with $e=3,g=0$ the $0a$ exit has $t=1+\kappa/2$ by [§4](arithmetic.md). For short or fast this lies strictly in early. For $7/2\le\kappa\le15/4$ it lies in pi. These comparisons justify the corresponding OG or early choices. For an original T with L, far, mid or seven and nonzero label, a same-sign $0a$ gives $g=-1$ and $31/10<\kappa=(4+t)/2<16/5$. By (5) and the opposite repeated pair calculation of [§3](arithmetic.md), the new order is $(5+\kappa)/3$ in pi, so Xi is available with the same column data.

After a $0a$ exit of order $81/28$ just established, another $0a$ gives
$$
             g=-1,\qquad\kappa=(4+81/28)/2=193/56.
$$
The fresh guard justifies the use of (4). On a tie and zero the G order is this $\kappa$, strictly between $27/8$ and $7/2$. This is Mild. Here both $1+9/(2\kappa)$ and $2\kappa/3$ are in mid, and $27/(4\kappa)$ is in $(5/3,2)$. They give the $0a$, two-sign, and $c0a$ exits respectively. The 00 exit gives outer, while $c00$ gives finite since $2+27/(2\kappa)$ is strictly between $17/3$ and $20/3$. All spreads and earlier stops are the G estimates of §4.

## 2. A change of return coefficient followed by a repeat

Start in R with label $a$, first coordinate $y$, known $3<\kappa_0<4$ and $E=h y^3+\Delta_0$. Change to $g=0$ with $c=-a$ or $g=-1$ with $c=a$, requiring $h\ne g$. The string $0c0a$ first changes the coefficient to $g$ and then repeats it. In $y$ units write $Y,X$ for the two new first coordinates, $\Delta_1,\Delta_2$ for the remainders after subtracting the appropriate cube terms. Formula (6) and its proof give
$$
 \begin{aligned}
 Y&=-cy^2+O(3),&\Delta_1&=(h-g)y^7+y^4\Delta_0+O(8),\\
 X&=-aY^2+O(6),&\Delta_2&=Y^4\Delta_1+O(16).
 \end{aligned}
$$
The last order is 15 with a common first **relative** correction at $\gamma=\kappa_0-3\in(0,1)$. The substitution in $Y^4$ costs at least 1 in relative order. The tied sign $a$ reads 15 for $g=0$ and 12 for $g=-1$. The zero then has first coordinate
$$
                        H=(1+g)X^3+\Delta_2+O(16).
$$
It has order 12 or 15, respectively. Take any pair $dj$. The G estimates give
$$
             X'=X^9+O(48),\qquad J'=-dH^6+O(\min(108,8\operatorname{ord}H)).
$$

For $g=-1$ this is a zero-label T with $t'=5/2$. The leading term of $(J')^2/(X')^5$ is $-a$ and the first relative correction has order $3\gamma<3$ in $y$ units. Indeed the 12th power of $H$ cubes its first correction, and the two displayed errors have relative orders at least 12 and 18. Use the stronger spreads for $e=15/4$ from [§4 of the local argument](arithmetic.md). Choose $X'=-a z^2$ with $J'\sim (X')^2 z$. The factorization of the difference of squares gives (1) of [the sign proof](continuation.md) with $\epsilon=3\gamma/36$. This is D of phase 2.

For $g=0$ the new label is $-d$. By expanding the sixth power,
$$
                   E'=J'+d(X')^2=d X^9\Delta_2^3+O(84).
$$
It has order 81. Now $(E')^4/(X')^9\sim-a$ and the first relative correction again has order $3\gamma<3$. Thus we obtain L with $0<\eta=3\gamma/36<1/12$. This small gap also permits the direct flag of L. To see this use the two basis sequences of [coupled.md §1](coupled.md). Relative to the transported $B_0$, all later basis terms have additional order at least $1/3-1/4=1/12$ and the denominator correction starts still later. The original fourth-power gap therefore survives **unchanged** under any number of pairs. This proves the direct test for this extra input without assuming its original interval $[1/4,1/2]$.

## 3. An extra zero on the $7/2$ branch

Consider the word $c0ad0k$ starting in G with $7/2\le e<15/4$. By [the transient exit calculation](arithmetic.md), after $c0a$ we are at I with ratio $27/(4e)\in(5/3,2)$. The extra sign $d$ changes it to $4e/9$ and the final $0k$ gives T of order $2e/3$. This gives inter if $e>7/2$, and even residue with coefficient zero if also $e<11/3$. These calculations already cover all the intermediate stops and the T spreads.

At $e=7/2$ use $y$ for the coordinate **before** the change from $h\ne-1$ to $g=-1$. Write $\beta$ for the sign on that change. In $y$ units
$$
 X=-\beta y^2+O(3),\qquad H=(h+1)y^7+y^4\Delta_0+O(8).
$$
After $c$ call the first two coordinates $A,B$. After $0a$ call them $P,Q$, after $d$ call them $R,S$. We need the following precisions.
$$
 \begin{aligned}
 A&=-cH^2+O(18),& B&=X^9+O(24),\\
 P&=-aH^4+O(32),& Q-aP^2&=B^3+O(74),\\
 R&=X^{27}+(a-d)H^8+O(60),& S&=-aH^{12}+O(96).
 \end{aligned}
$$
When $a=d$ the error in $R$ is $O(72)$. For details, the spreads after $c$ are at least 18 and 27. Put $Y=A+B$, $I=U_1^3-ABY$. In the exact $0a$ formula the shifted term is $B^3+O(81)$ and $Y^2(Y^3-I)$ begins at $28+46=74$ or later. All the other corrections cost at least 84. After $0a$ the even and odd spreads are at least 42 and 81 by the I calculation. Cubing the even root after $0a$ gives the expansion of $S$ with the sign scalar starting only at 112. The spreads after $d$ are at least 81 and 126.

At the final exit we similarly have
$$
                   X'=-k R^2+O(138),\qquad E'=S^3+O(300).
$$
Indeed $R,S$ have orders 54 and 84. The zero first coordinate $Y'=R+S$ gives $2\operatorname{ord}Y'+\operatorname{ord}(R S Y')=300$. The shifted odd-root error after cubing starts at least at 378. Consequently $(E')^3/(X')^7\sim ak$, giving seven. There are two uses of the next coefficient.

* When $a=d$ and $\kappa_0<11/3$ is known, the first correction in $H^{108}$ has order $27(\kappa_0-3)<18$ relative to the leading term. All other relative errors in this quotient cost at least 18. Here $X^{378}$ itself differs from its leading monomial only at relative order at least 27.
* When $a\ne d$ and $\kappa_0>16/5$ is known, the extra term of $R$ gives a relative correction of order 2 and all others, including that in $H^{108}$, cost more. The macro in extra starts at the R before the change, and restricts to the indicated subintervals of this range.

In each case the gap in the quotient is strictly below 18, in particular below $108/3$. Since the first order on exit is 108, taking a cube root gives a remainder before $22/9$ and the residue test with coefficient $ak$. We use the first case only with the small flag. No second coefficient is asserted in the other seven cases.

## 4. Counts

The initial label is tall. It retains all strict choices on a sign and stays tall on another zero, so in particular the base sign-count bound applies everywhere. As in [the sign continuation graph](continuation.md), all intermediate nodes of the digit trie are prefixes of valid blocks. Determinize first on the actual digit, then form simultaneous sets for a mask with all assignments required. The numbers of live states at the successive steps are

| Object | Count |
|---|---:|
| Arithmetic block boundaries | 11,771 |
| Digit trie including boundaries | 82,883 |
| Digit subsets | 256,313 |
| Minimized digit graph | 4,450 |
| Simultaneous subsets | 10,193 |
| Minimized mask graph | 1,697 |
| Folded states for assignment counts | 2,402 |

The first mask with an omission is s0s0s0ssssssss. The all-assignment closure from the entry allows sign runs up to 11 with at least two separating zeros, or 15 with at least three separating zeros. The corresponding tests for lengths 12 and 16 fail, respectively. With a single separating zero the test still fails for length 2. For instance 1010220010110101 is omitted. Failures are specific to the proof graph.

A separate closure in families proves that the following forms may be repeated and freely concatenated with all assignments allowed. In each case $n\ge1$ and $j\ge0$.
$$
     ss0(ss)^n0s^j00000,\qquad s0s0ss0s0ss0s^j00000,\qquad
     s0ss0s^j00000 .
$$
In the first form the states after ss0ss and ss0ssss coincide. For each indicated last run the verifier follows signs until a state repeats and checks the five-zero return at every step. The earlier results requiring fewer trailing zeros also remain valid as sublanguages. At length 15, every assignment is included for 32,753 masks representing 14,254,699 words. Including partial masks gives 14,348,475 words out of 14,348,907. The minimum fraction is $127/128$.

The [same integer inequalities](README.md) using 200 powers give the following intervals. The final column is a strict lower bound.

| Multiplicity | Lower growth ratio | Strict upper ratio | Exponent |
|---|---:|---:|---:|
| Digits | 2.99972456035433 | 2.99972456035434 | 0.99991642417 |
| Masks with sign multiplicity 2 | 2.97568883853020 | 2.97568883853021 | 0.99259362543 |
| Masks with sign multiplicity 1 | 1.99846027764785 | 1.99846027764786 | 0.99888889734 |

The first two exponents use base three and the last base two. See [the renewal proof](renewal.md) for the cost of prescribing ordinary random masks. Even the first upper ratio is strictly below three. Thus this construction alone cannot settle dimension one.

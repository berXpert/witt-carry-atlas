# The common series and the three-step cycle

Research note for Witt Carry Atlas, milestone 10 · 20 December 2026

**Status.** Proposed computer-assisted derivation for all positive indices, pending independent review and Lean verification. It uses the existing normalized ghost recurrence and scalar estimates. The new small weighted identities are checked by finite polynomial arithmetic. The direct numerical checks do not establish the universal claims by themselves. No hypothesis on exceptional zeros or unrestricted insertion is needed.

The [period-18 investigation](period.md) sharpens the comparison to exact orders and determines the least starting level for every shift $2\cdot3^j$.

## 1. The two quantities being measured

Use the normalized ternary experiment over $\mathbb F_3[t]$. Write $A(w)=U(w)$, $B(w)=U(w0)-U(w)$, and $o$ for order at zero. For a nonzero polynomial $f$ write $\widehat f=f/(t^{o(f)}\operatorname{lc} f)$. These units have constant term 1. All quotients below are taken in $\mathbb F_3[[t]]$.

Set $l=2^{k-1}$, $M=12l$, $k\ge1$. Let $Z_k=1210(10)^k$, $x_k=A(Z_k)$ and $H_k=A(Z_k110)$. Write $X_k=\widehat x_k$, $Y_k=\widehat H_k$ and set

$$
 S=Y_1/X_1^7=1-t^2+O(t^3).
$$

| Family | Word | $a$ | $b$ | $v$ |
|---|---|---:|---:|---:|
| $E$ | $Z_k1222011$ | $18l-1$ | $9l$ | 1 |
| $F$ | $Z_k1101011$ | $16l-2$ | $9l$ | 2 |

Keep these exponents **unreduced** throughout. The output orders are $d=54M$, $e=72a$, so $be=ad$. Define

$$
 U_{v,k}=\widehat B^b/\widehat A^a,\qquad
 R_{v,k}=U_{v,k}/S^{54lv},\qquad
 J=o(U_{v,k}-1),\qquad D=o(R_{v,k}-1).
$$

Here $D$ measures the first disagreement with the series prediction, in relative degrees. This $R$ is a quotient, distinct from the unnormalized polynomial used in 08.6. $J$ is the extra order of the sign-adjusted cancellation. Reducing the exponents by a common factor $g$ divides $J$ by $3^{v_3(g)}$, since a power prime to 3 preserves the order of a unit minus 1.

**Proposed law.** Both families have $J=54$ for every $k$. At $k=1$ they have $D=216$. For $k\ge2$ the proposed values are

| $k\bmod3$ | $D_E$ | $D_F$ |
|---:|---:|---:|
| 0 | 324 | 324 |
| 1 | 378 | 324 |
| 2 | 324 | 378 |

The first disagreement coefficient reverses sign when $k$ increases by three, starting at $k=2$. Section 4 gives the signed formula.

## 2. The common prefix loses one monomial per step

Use $O(t^n)$ for an inclusive lower bound on the error order. Write $z_E=A(Z_k12220)$, $z_F=A(Z_k11010)$, i.e. stop just before the final 11. They have orders $18M-12$ and $16M-24$ respectively. The following comparisons are derived in sections 5–7. With $x=x_k$ and $H=H_k$,

$$
\begin{aligned}
 x_{k+1}&=-x^2+O(t^{3M}),\\
 H_{k+1}&=x^8H+x^{16}+O(t^{16M+M/2}),\\
 z_E&=x^{10}H+x^{18}+O(t^{18M+M/2}),\\
 z_F&=-H^2+O(t^{18M}).
\end{aligned}
$$

Use the second and third lines for $k\ge2$. $x,H,z_E,z_F$ have leading coefficient $-1$, with $o(x)=M$, $o(H)=8M-12$. The last line uses the sharpened weight-18 comparison in the checker.

Define $K_k=Y_k/X_k^8$ and $h_k=12+M/2$. Normalization gives, for $k\ge2$,

$$
 X_{k+1}=X_k^2+O(t^M),\quad K_{k+1}=K_k-t^{12}+O(t^{h_k}),
 \quad \widehat z_E/X_k^{18}=K_k-t^{12}+O(t^{h_k}).
$$

The coefficient of the added monomial is negative because $H$ starts with $-1$ while $x^{16}$ starts with $+1$. The other ending gives

$$
 \widehat z_F/X_k^{16}=K_k^2+O(t^{2M+24}).
$$

Thus $K_k$ behaves like a counter in $\mathbb F_3$ through degree 23. The $E$ ending reads the next counter value and $F$ reads the square of the current one.

## 3. The last two digits introduce a separate correction

For $z=z_E,z_F$ the last 11 gives

$$
 A=-x^{54}+s x^{72}+O(t^{73M}),\qquad
 B=-z^6+O(t^{cM}),
 \quad s_E=-1,\ s_F=1,\ c_E=126,\ c_F=108.
$$

In particular $\widehat A/X_k^{54}=1-s t^{18M}+O(t^{18M+1})$. The $B$ error has relative order at least $12M+72$. Raising to $9l$ pushes that error past $18M$. Therefore

$$
 R_{v,k}=\left(\frac{\widehat z^{\,l}}{X_k^a S^{lv}}\right)^{54}
 \pmod{t^{18M}}.
$$

At $k=1$ the parenthesized unit equals $1+O(t^{12})$ for both endings by the seed check. Raising to 54 moves its first possible error to 324. The actual denominator correction arrives earlier, at $18M=216$. Its coefficient in $R-1$ is $as$, giving $+1$ for $E$ and $-1$ for $F$. This explains the shared exceptional first index. At $k=2$ the same correction is delayed to at least 432.

## 4. Why the next two degrees are 324 and 378

For $k\ge2$ it suffices to work modulo $t^{15}$ before raising to 54. In this section every equality of series is at that precision unless stated otherwise. Put

$$
 P_k=X_k/X_1^l,\qquad T_k=K_k/K_1.
$$

The seed gives $P_2=1+t^{12}+t^{14}$, $Y_2/(X_1^8Y_1)=1-t^{14}$, $T_2=1+t^{12}$, and $K_1^{-1}=1-t^2+O(t^3)$. Since $P_{k+1}=P_k^2$ and $K_{k+1}=K_k-t^{12}$, one gets

$$
 P_k=1-l(t^{12}+t^{14}),\quad
 T_k=1-kt^{12}+(k-2)t^{14}.
$$

The unit inside the parentheses in section 3 is $P_k T_{k+1}^l$ for $E$, and $(P_k T_k^l)^2$ for $F$, since $S=X_1 K_1$. Consequently the two units before raising to 54 are

$$
\begin{aligned}
 E &: 1+l(1-k)t^{12}+l(k-2)t^{14},\\
 F &: 1-2l(k+1)t^{12}+2lk t^{14}.
\end{aligned}
$$

There is no term at degree 13. When the degree-12 coefficient vanishes, the degree-14 coefficient is nonzero. If the first nonconstant term is $ct^j$, the first term after raising to $54=2\cdot27$ is $-ct^{27j}$ after the constant. This gives $324=27\cdot12$ and $378=27\cdot14$ and determines both signs. As $2^3=-1$ in the field, the signs flip three levels later.

Finally $S=1-t^2+O(t^3)$ gives $S^{54lv}=1+lv t^{54}+O(t^{81})$. The comparison errors all begin later, so $J=54$ with coefficient $lv\bmod3$. This is the constant 54 result.

### A direct relationship between the two endings

Using section 2 at its full precision gives a stronger comparison. Set $N_k=\min(18M,27(12+M/2))$. Modulo $t^{N_k}$, for $k\ge2$,

$$
 R_{E,k}=\big(X_k(K_{k+1}/S)^l\big)^{54},
 \qquad R_{F,k}=\big(X_k(K_k/S)^l\big)^{108}.
$$

Indeed every unit error at degree $h_k$ is pushed to $27h_k$ or later by raising to 54 or 108. Also $M\ge h_k$ and later windows are at least as wide. The counter returns in three steps while $X_k$ is squared each time. This gives

$$
 R_{F,k+1}\equiv R_{E,k}^4,\qquad
 R_{v,k+3}\equiv R_{v,k}^8,\qquad
 R_{v,k+6}\equiv R_{v,k}^{64}\pmod{t^{N_k}}.
$$

The last relation follows by iterating the second twice. Since $64-1=63=9\cdot7$, $o(R^{64}-R)=9o(R-1)$ for a nonconstant unit of constant term 1. Hence the normalized errors repeat after six steps through degrees strictly below $\min(N_k,9D)$. For $k\ge6$, $N_k\ge5508>9D$, so this argument predicts an **exact first failure** of six-step periodicity,

$$
 o(R_{v,k+6}-R_{v,k})=9D_{v,k}\in\{2916,3402\}.
$$

These two numbers are deductions of the proposed argument. The [new cutoff proof](period.md) lowers the uniform starting level to 5. Its checks reconstruct the later responses using a shorter prefix.

There is a shorter check of the same numbers. The three-step rule implies $o(R_{v,k+3}R_{v,k}-1)=9D_{v,k}$ for $k\ge6$. In the shorter prefix computations, cross multiplying the two parenthesized units of section 3 and subtracting 1 gives the following measured orders.

| Levels | E before power 54 | F before power 54 | E after transfer | F after transfer |
|---|---:|---:|---:|---:|
| 6 and 9 | 108 | 108 | 2916 | 2916 |
| 7 and 10 | 126 | 108 | 3402 | 2916 |

Only the first two numerical columns use the directly evaluated prefixes. The last two use the terminal comparison and the factor of 27 from Frobenius. The driver checks these four product orders separately.

## 5. Proof inputs and stability of the difference row

The underlying references in [Witt Carry Atlas](https://github.com/berXpert/witt-carry-atlas/tree/fe31c3589c36fea94db86f2d90da59d563d73773) are the [normalized rows](../../exploration/residuals.md), [scalar estimates](../../exploration/scalar-bounds.md), [10 and 110 calculation](../../ratios/density/witt-density.md), [1222 ending](../../ratios/647/witt-647.md) and [endpoint seed](../../ratios/dyadic/dyadic-witt.md). This section gives the details needed for the extra precision.

Write $r=(x,j,C,D_3^*,\ldots)$ for the Witt difference coordinates and $a_i$ for the normalized difference ghosts. For lifts of the difference coordinates they satisfy

$$
 a_i=\sum_{q=0}^i r_q^{3^{i-q}}/3^{i-q}.
$$

Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Lifts can be chosen with zeros preserved. Use integral inputs in powers, and keep divided terms together until every nonintegral term has canceled or is beyond the cutoff. Write $O_c$ for no surviving term below $cM$ in the current scale. For

$$
 P_i(z)=z^{3^i}/3^i,\quad L_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i,
 \quad D_i^b=L_{i+1}(b,z)-L_i(b,z)
$$

a digit updates $a_i$ to $a_{i+1}-D_i^b(x)$. Write $D_i=D_i^1$, $D_i^-= -D_i(-z)$ and $D_i^0=P_{i+1}-P_i$. In particular $B=a_1-P_1(x)$.

Use the scalar leading degrees $2\cdot3^s$ at indices $2s\ge2$ and $4\cdot3^s$ at indices $2s+1$. The following small windows suffice for the last two digits. Each displayed term has the indicated sign modulo 3. The subscript on the error here counts powers of the scalar argument.

| $i$ | $D_i(t)$ |
|---:|---|
| 1 | $-t^4-t^5+O(t^6)$ |
| 2 | $t^6+O(t^{10})$ |
| 3 | $-t^{12}-t^{15}+O(t^{18})$ |
| 4 | $t^{18}+O(t^{27})$ |
| 5 | $-t^{36}+O(t^{45})$ |
| 6 | $t^{54}+O(t^{81})$ |
| 7 | $-t^{108}+O(t^{135})$ |

The weight bounds at $Z_k$ for $k\ge1$ are

$$
 j=x^3-x^4+O_5,\qquad C=x^6+O_7,\qquad D_3^*=x^9+O_{12}.
$$

For $i\ge4$, $a_i$ and $r_i$ have lower bounds $c_iM$ where $c_{2s}=2\cdot3^s$, $c_{2s+1}=3^{s+1}$.

To see the high bounds, first take $Z_0=1210$ at scale 6. The orders before its digits are 1, 2, 4, 6. At the empty word $a_j=P_{j+1}(t)-P_j(t)-D_j(t)$. At index $i\ge4$ the initial shifted row and the three unit contributions have lower bounds $(18,12,12,16)3^s$ for $i=2s$, and $(36,18,24,24)3^s$ for $i=2s+1$, in ordinary degrees. The final zero contributes no earlier than $6\cdot3^i$. These bounds give $c_iM$. Appending 10 at $Z_k$ with $V=A(Z_k1)=j-x^2$ of order $2M$ gives

$$
 a_i'=a_{i+2}-D_{i+1}(x)+P_i(V)-P_{i+1}(V).
$$

Each term has order at least $2c_i M$ for $i\ge4$. The $Z_0$ orders for this first step are included in the seed checks. At each later step, once the low coordinates are known, the triangular formula for $a_i$ gives the same high bounds on $r_i$, because the earlier coordinates raised to the indicated powers start no earlier than $c_iM$.

For the low coordinates, the seed is checked at $Z_1$ through degree 287. The induction step uses the formal input

$$
 (x,x^3-x^4+d,x^6+u,x^9+v,g,h,\ldots)
$$

with weights $(1,5,7,12,18,27)$ on $(x,d,u,v,g,h)$. Coordinate six and above start at weight 54 or later. The finite expansion in weighted.py recovers the first four new coordinates after 10. It verifies $X=A(10)=-x^2+O_3$ and the required errors with starting weights $10,14,24$ in the old scale. Here and in section 6, $A(s)$ in a local calculation means appending the suffix $s$ to the current word. High and low bounds therefore close by induction.

## 6. The polynomial comparisons

The finite calculation works in the weighted polynomial ring with monomials above weight 38 discarded. To recover a suffix response at length $n$, start from $a_n$ and subtract $D^b_{n-1-i}$ evaluated on each earlier prefix response at position $i$, numbered from zero. The implementation clears denominators by $3^8$ and works modulo $3^9$, verifying divisibility before reducing each output. The longest suffix has seven digits. Lift stability justifies using the reduced prefixes as new integral representatives. No numerical sample of the formal variables is used.

Besides the low-coordinate induction, the checker gives

| Local suffix | Comparison |
|---|---|
| 11 | $x^6+O_7$ |
| 12 | $-x^4+O_5$ |
| 122 | $-x^6+O_9$ |
| 1222 | $O_{17}$ |
| 1101 and 11010 | $-A(110)^2+O_{18}$ |

For the next two comparisons start at $Z_{k-1}$ with $k\ge2$, in scale $M/2$. The checker verifies

$$
\begin{aligned}
 A(1010110)-A(10)^8 A(10110)&=A(10)^{16}+O_{33},\\
 A(1012220)-A(10)^{10} A(10110)&=A(10)^{18}+O_{37}.
\end{aligned}
$$

The checker keeps two further weights for each comparison in [the period proof](period.md). The errors here use the **preceding** scale. These are exactly the two new comparisons in section 2, including the boundary monomials omitted from earlier strict windows.

The small seeds $x_1,H_1,x_2,H_2$ have orders $12,84,24,180$ and signs $-1$. Their first 15 relative coefficients are checked by check.py. The $H$ recurrence now fixes all subsequent orders and signs, since the first term leads the second by 12 degrees. At $k=1$ the special $z_E$ comparison $\widehat z_E=X_1^{10}Y_1+O(t^{12})$ is checked separately. For $k\ge2$ the two identities above prove it with the next correction included.

## 7. Why the final correction is at $18M$

In this section use the current scale $M$. Let $b_i$ be the normalized ghosts at the prefix with response $z$, just before the final 11. Write $V=A(1)=-x^2+O_3$. On the E branch write $W=A(12), R_0=A(122), T=A(1222)$. On the F branch write $W_0=A(11), N=A(1101)$. The update rule gives on E

$$
 b_i=a_{i+5}-D_{i+4}(x)-D_{i+3}^-(V)-D_{i+2}^-(W)-D_{i+1}^-(R_0)
       +P_i(T)-P_{i+1}(T),
$$

and on F

$$
 b_i=a_{i+5}-D_{i+4}(x)-D_{i+3}(V)+P_{i+2}(W_0)-P_{i+3}(W_0)
       -D_{i+1}(H)+P_i(N)-P_{i+1}(N).
$$

Here are the comparisons needed for the final pair.

* For $i=2$, the initial term is $O_{81}$. Both branches have $-x^{54}$ from $-D_6$. At weight 72 the E contributions from $V,W,R_0$ have coefficients $-1,+1,-1$ multiplying $x^{72}$. For F only $V$ contributes at 72, with coefficient $+1$. Thus $b_2=-x^{54}+s x^{72}+O_{73}$.
* For $i=3$ on E the weight-108 terms are $x^{108}+V^{54}+R_0^{18}$. They sum to zero through all weights below 135 by Frobenius, $V=-x^2+O_3$ and $R_0=-x^6+O_9$. All remaining terms start at 135 or later. On F the bound $O_{108}$ suffices.
* Put $j_z=b_1-P_1(z)$. On E, $x^{36}+V^{18}+R_0^6$ cancels below weight 45 and the other terms start no earlier, giving $j_z=O_{45}$. On F the two terms $x^{36}-V^{18}$ cancel below 45. Since $N,z=-H^2+O_{18}$, the divided difference $P_1(N)-P_1(z)$ starts no earlier than weight 46. This follows by choosing lifts with difference of order at least $18M$ and expanding. The remaining contribution gives $j_z=-H^6+O_{45}=z^3+O_{45}$.

For the last pair of units let $g=j_z-z^2$. Then

$$
 A=b_2-D_1(z)-P_1(g)-g^2,\qquad
 B=b_3-D_2(z)-D_1(g)-P_1(A).
$$

In $A$, the pure fourth powers cancel. The correction through weight 72 is $z^2(z^3-j_z)$, which is $O_{73}$ since $o(z)\ge14M$ and $z^3-j_z=O_{45}$. This proves the asserted formula for $A$. For $B$, the leading term is $-z^6$ and the other terms have bounds at least $126M$ on E and $108M$ on F. The latter bound matters because $D_1(g)$ can start as early as $112M$ on F. This completes the proposed comparison.

## 8. Reproduction and Lean handoff

The following files accompany this note. Run the commands from this directory.

* [weighted.py](weighted.py) checks the universal finite identities and scalar windows by exact arithmetic.
* [ghost.cpp](ghost.cpp) wraps the Atlas integer ghost evaluator. The degree cap was increased to 199999 and the packed convolution bound remains below 128 bits.
* [check.py](check.py) checks the seeds, the observed disagreement signs and degrees, the output comparisons, and the increasing-precision relations of section 4.
* [results.csv](results.csv) records the outputs. Full rows examine 1150 relative coefficients for both terminal responses. Prefix rows examine 150 relative coefficients of the shorter words and infer the indicated error by the proposed transfer calculation. J is left empty on those rows.

Run with Python 3.10+, a C++17 compiler and GMP. The last command is the longer reproduction.

~~~sh
python3 weighted.py
g++ -std=c++17 -O3 ghost.cpp -lgmp -o /tmp/atlas-ghost
python3 check.py --driver /tmp/atlas-ghost
python3 check.py --driver /tmp/atlas-ghost --full 8 --prefix 10 > /tmp/atlas-check.csv
diff -u results.csv /tmp/atlas-check.csv
~~~

Suggested Lean order. First certify the four low-coordinate bounds and the two weight-32 and weight-36 identities. Then formalize the prefix induction, the small seeds and the terminal bounds. The remaining calculation can be done in truncated polynomial rings by cross multiplication. Prove the signed law first and the wider comparison second. The new comparison concerns the two families from 121. Its proof does not assume all rational ratios have already been constructed.

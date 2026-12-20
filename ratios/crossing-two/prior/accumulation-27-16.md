# Checking the accumulation point 27/16

## Result

Use ordinary 3-typical Witt addition over $\mathbb F_3[t]$ with $t$ formal. Let $U(w)$ be the last-coordinate change in $(1,w,0)+[t]$, reading $w$ from low to high coordinates. Put
$$
 d=\operatorname{ord}_t U(w),\qquad e=\operatorname{ord}_t(U(w0)-U(w)).
$$
For a word ending in a nonzero digit with $3/2<e/d<2$, the ratio family is the unordered pair $\{e/d,3d/e\}$. The argument below concerns only a specific sequence of words. It does not require the general classification of all zero gaps.

For $w_k=(10)^k110101$, where the exponent denotes repetition and $k\ge2$, the claim is
$$
 d_k=32\cdot2^k-12,\qquad e_k=54\cdot2^k.
$$
In particular $16e_k-27d_k=324$. Therefore
$$
 \frac{e_k}{d_k}-\frac{27}{16}=\frac{81}{4d_k}>0,
 \qquad \frac{16}{9}-\frac{3d_k}{e_k}=\frac{2}{3\cdot2^k}>0.
$$
The first difference decreases to zero and the second halves exactly. For $k\ge4$ the first ratio is at most $216/125<\sqrt3$ and strictly above $27/16>3/2$. Thus it is the smaller member of each unordered pair, so these are distinct families. The limiting pair is itself attained by 10211101, whose orders are 64 and 108 by the finite ghost calculation. This proves accumulation from above for the lower ratios. It makes no claim about a second sequence coming from below.

## Carry recurrence

Let $P_i(z)=z^{3^i}/3^i$, $F_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i$ and $D_i(z)=F_{i+1}(1,z)-F_i(1,z)$. For input coordinates $b_i$ and responses $u_i$ (with $u_0=t$), take integer lifts, preserving zero coefficients. At the next index $n$, put
$$
 R_j=P_{n+j}(t)-\sum_{i<n}F_{n+j-i}(b_i,u_i),
 \qquad a_0=R_0,\quad a_j=R_j-R_{j-1}\quad(j>0).
$$
These are the ordinary Witt ghost equations written as residuals. Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Coefficients with negative 3-adic valuation must be retained until combined. Changing a lift by a multiple of 3 changes its $3^i$-th power by a multiple of $3^{i+1}$, so lift choices leave the residuals unchanged in this comparison. The actual response $x=U(w)$ is $a_0$ reduced modulo 3. Write $j=U(w0)-x=a_1-P_1(x)$ hereafter, using $i$ for row indices.

From the residuals, reading 1 gives new response $j-x^2$ and replaces each positive row by $a_{i+1}-D_i(x)$. Reading 0 gives $x+j$ and replaces each positive row by $a_{i+1}+P_i(x)-P_{i+1}(x)$.

### Higher-row bounds

The first surviving degrees of $D_i$ for $i=1,\ldots,7$ are $4,6,12,18,36,54,108$ by binomial expansion. More generally the degrees are at least $2\cdot3^s$ for $i=2s$ and $4\cdot3^s$ for $i=2s+1$. To check the bounds, the coefficient at exponent $l$ in $F_i(1,z)$ is
$$
 \frac{(-1)^{l-1}}{l}\prod_{a=1}^{l-1}(1-3^i/a).
$$
The linear difference vanishes. For $l\ge2$ the two products agree after division by $l$ modulo 3 when $\lfloor\log_3(l-1)\rfloor+v_3(l)<i$. Below the stated even bound this always holds. Below the odd bound the only exception is $l=3^{s+1}$. For this exponent the terms with denominators $3^s$ and $2\cdot3^s$ in the linear part of the lower product gain one extra factor of 3 from $1+1/2$. Both products are then 1 modulo $3^{s+2}$, as needed.

Set $Z_k=(10)^k$, $m=2^k$. The following statements are maintained at $Z_k$. The first order is $m$, and for $i\ge4$ the row orders are at least $m c_i$ where
$$
 c_{2s}=2\cdot3^s,\qquad c_{2s+1}=3^{s+1}.
$$
At the empty word $x=-t-t^2$ and the positive rows are $P_{i+1}(t)-P_i(t)-D_i(t)$. They meet the bounds. On reading 10, with intermediate response $V$ of order $2m$ as verified below, row $i$ becomes
$$
 a_{i+2}-D_{i+1}(x)+P_i(V)-P_{i+1}(V).
$$
Every term starts at least at $2mc_i$ by the preceding bounds, proving the higher-row induction simultaneously with the low rows below.

### The block 10

Write $u=a_2$, $v=a_3$, and $O_s$ for terms of degree at least $sm$ measured at the old scale. Initially $j$ has order above 3, $u$ starts at 6 and $v$ at 12. At each step $j=O_3,\ u=O_6,\ v=O_9$, with $u$ integral below $8m$ and $v$ integral below $12m$. After one or more steps the stronger relations are
$$ j=x^3+O_4,\qquad u=x^6+O_7,\qquad v=j^3+O_{12}.$$
Indeed put $V=j-x^2$, $h=U(Z_k10)-V$, $X=V+h$ and denote the next $j,u,v$ by $J,U_2,U_3$. Binomial expansion gives
$$
\begin{aligned}
 h&=u-D_1(x)-V^3/3
   =u+x^4+x^5-x^7-jx^4+O_8,\\
 J&=v-D_2(x)+(V^3-X^3)/3+O_{12},\\
 U_2&=x^{12}+x^{15}+O_{16},\\
 U_3&=-x^{18}+O_{24}.
\end{aligned}
$$
The possible fractional coefficients in $h$ cancel through the specified precision. In $J$ expand $X=V+h$ before dividing and use $\operatorname{ord}h=4m$. The last two formulas use the higher-row bounds and $-D_3,-D_4$. Thus $V,X$ have order $2m$, $J=-x^6+O_8=X^3+O_8$, $U_2=X^6+O_{14}$ and $U_3=J^3+O_{24}$. This proves all induction statements at the doubled scale.

### The fixed offset

Let $H_k=U(Z_k110)$ and define
$$
 L(x,j,u)=u+x^5-x^7-x^4j-x^2j-j^2-x^6 .
$$
The response after 11 is $W=h-V^2=O_5$. The next zero adds $v-D_2(x)-D_1(V)-P_1(W)$, so $H_k=L(x,j,u)+O_8$ and $H_{k+1}=L(X,J,U_2)+O_{16}$.

For $k=0$, the expansion of $L(X,J,U_2)$ through degrees below 14 is $x^{13}-v x^4-jx^{10}+j^3x^4+O_{14}$. The initial bounds on $j,v$ leave first degree 13. For $k\ge1$, substitute $v=j^3+O_{12}$ and let $\delta=j-x^3$. The polynomial identity checked in identities.py gives
$$
\begin{aligned}
 L(X,J,U_2)-(x^8-x^9)L(x,j,u)
 =\delta^2x^8-\delta x^6(u-x^6)+x^9(x^6-j^2)+O_{16}.
\end{aligned}
$$
All three terms on the right are $O_{16}$. Consequently
$$
 H_{k+1}=(x^8-x^9)H_k+O_{16}.
$$
Starting from $13=8\cdot2-3$, this proves $\operatorname{ord}H_k=8m-3$ for $k\ge1$, since the product has order $16m-3$ strictly below the error threshold. This is the origin of the offset in the ratio.

### Direct check of the final 101

Fix $k\ge2$ and put $t_0=8m-3$. At $Y=Z_k110$ the following bounds suffice, in units of the same $m$.
$$
 \operatorname{ord}a_1(Y)\ge16m,\quad \operatorname{ord}a_2(Y)=18m,\quad
 \operatorname{ord}a_3(Y)\ge36m,\quad \operatorname{ord}a_4(Y)=54m.
$$
To see them, row $i$ there equals
$$
 a_{i+3}(Z_k)-D_{i+2}(x)-D_{i+1}(V)+P_i(W)-P_{i+1}(W).
$$
For $i=1$ the two $D$ contributions sum to $x^{15}-x^6j^3+O_{16}=O_{16}$ using the stronger relation for $j$. Also $H_k=W-x^6+O_8$ so $W$ has order $6m$ since $t_0>6m$. Thus the pure terms in the row formula are late enough. For $i=2,4$ the unique earliest terms are $-D_4(x)$ and $-D_6(x)$ respectively. For $i=3$ all terms start at or above $36m$.

At $Y1$, the response has order $2t_0$ since $2t_0<16m$. Its first three positive rows have orders $18m,\ \ge36m,\ 54m$, by the update rule and $4t_0>18m$, $6t_0>36m$, $12t_0>54m$. At $Y10$ the response stays at $2t_0$ and rows 1 and 2 have orders at least $36m$ and exactly $54m$ respectively. At $Y101$ the response therefore has order $4t_0<36m$. Its first positive row has order $54m$ since $8t_0>54m$. The cubic subtraction in $j$ starts at $12t_0>54m$. Hence $d=4t_0=32m-12$ and $e=54m$ directly.

## Reproducing the checks

The symbolic checks require Python and SymPy. The direct check requires GNU C++17 and GMP. Use assertions.

~~~sh
python3 identities.py
g++ -std=c++17 -O3 direct.cpp -lgmpxx -lgmp -o direct
./direct 10 > fresh.csv
diff -u direct.csv fresh.csv
~~~

The direct program computes the two responses by repeated integer cubing in the original ghost recurrence. It uses a 128-bit lane per coefficient, whose convolution bound is checked at runtime. At step $i$, coordinate $j<i$ needs only precision $3^{i-j+1}$ before weighting by $3^j$, and one cubing gains one power of 3 of precision. For nonconstant terms the right side of the ghost equation before subtracting prior powers is $t^{3^i}$. All required divisions by $3^i$ are checked for exactness. The responses are compared coefficient by coefficient before checking the predicted orders. The table is finite evidence, separate from the induction. The proof has not been externally reviewed or checked in a proof assistant.


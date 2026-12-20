# Ratio pairs of trapped ternary Witt words

This research note builds on the enclosed cancellation.md and zero-gaps.md. The unbounded results below are proposed proofs. They have not undergone external review or formal verification.

## What is classified

As before, $U(w)$ is the response in the last coordinate of $(1,w,0)+[t]$ over $\mathbb F_3[t]$. The interior is written from low to high coordinates. Set $d=\operatorname{ord} U(w)$, $e=\operatorname{ord}(U(w0)-U(w))$. We call a word trapped if it ends in 1 or 2 and $3d/2<e<2d$. The family is the unordered pair
$$
 \mathcal F(w)=\{r,3/r\},\qquad r=e/d.
$$
The smaller entry $\min(r,3/r)$ is a canonical label. It lies strictly between $3/2$ and $\sqrt3$. There is no rational fixed point since $r^2=3$ is impossible for rational $r$. Every pair thus has two distinct members and both are attained by appending a nonzero digit if necessary.

### Recurrence and reachability

For any trapped start the following rules follow from zero-gaps.md. Here $b,c\in\{1,2\}$.

| Appended word | New $(d,e)$ | Effect |
|---|---|---|
| $b$ | $(e,3d)$ | same pair, other entry |
| $bc$ | $(3d,3e)$ | same pair, same entry |
| $0bb0c$ | $(6e,18d)$ | same pair, other entry |
| $0^g bb0c$, $g\ge2$ | $(10d,18d)$ | entry $9/5$ in the common pair |

Consequently one may stay in any family forever, even with repeated cancellations by using 01101. One may also reach $\{5/3,9/5\}$ from every trapped word by appending 001101. That common family itself has exits. For example, 1101 has $(10,18)$ and extending it by 0121201 gives 11010121201 with $(280,540)$ in $\{14/9,27/14\}$. These examples concern extensions of words. No assumption is made that a ratio pair determines all coefficients or all possible continuations.

Over all normalized interiors of lengths 0 through 12 there are 31,644 trapped words, grouped into 31 pairs. See families.csv. There are 20,824 words in the common pair and 8,316 in $\{14/9,27/14\}$. Counts include every word length in this range with no weighting. The two orientations need not both occur inside the cutoff.

## Infinitely many pairs

For $k\ge2$ let $w_k=(10)^k110101$. The superscript here means repeating a string. The following formula also works if we start at **any trapped word**, append 00 and then $w_k$. In that case take $B$ to be the initial trapped order $d$. For $w_k$ alone put $B=1$.

$$
 \boxed{(d,e)=B(32\cdot2^k-12,\ 54\cdot2^k).}
$$

In particular $r_k=54/(32-12/2^k)$ decreases strictly to $27/16$. Starting with $k=4$, $r_k\le216/125<\sqrt3$, so every one of these values is the smaller member of a different pair. The limiting pair $\{27/16,16/9\}$ actually occurs, for instance at 10211101 with $(64,108)$. No finite $k\ge4$ in this construction gives that limiting pair. This constructs an infinite subset of the attainable pairs. A complete description of which rational numbers in the interval are attainable remains open here.

### Carry notation

We use the unscaled residuals $a_i$ from cancellation.md. All congruences of rational coefficients discard terms of 3-adic valuation at least 1. Treat $O_n$ as terms in degrees at least $nm$, where $m$ is the current order **before** reading a block. We only multiply field series after checking integrality in the relevant range. For $s>0$ put
$$
 P_s(z)=z^{3^s}/3^s,\qquad D_s(z)=F_{s+1}(1,z)-F_s(1,z),
 \quad F_s(1,z)=((1+z)^{3^s}-1)/3^s .
$$
If the current response is $x$, let $j=U(w0)-x$, $u=a_2$ and $v=a_3$. A unit 1 shifts positive rows $a_i$ to $a_{i+1}-D_i(x)$. A zero shifts them to $a_{i+1}+P_i(x)-P_{i+1}(x)$. The current $j$ is $a_1-P_1(x)$ modulo 3. The equations are invariant under changing a lift of a field series by a multiple of 3.

### Iterating 10

Write $Z_k$ for the chosen starting prefix followed by $(10)^k$. At $Z_k$ the response $x$ has order $m=2^kB$. At $Z_0$ we have
$$
 \operatorname{ord} j>3m,\quad
 \operatorname{ord} u\ge6m,\quad
 \operatorname{ord} v\ge12m,\quad
 \operatorname{ord}a_4\ge18m,\quad \operatorname{ord}a_5\ge27m .
$$
The empty start follows by expanding $f_{0,i}(t)-f_{1,i}(t)$ as in cancellation.md. For the other start apply the two zero shifts to the aligned rows of a trap. Its rows $a_4,a_5,a_6,a_7$ have orders $9B,9e,27B,27e$, and all zero corrections at the required indices meet the bounds. The strict bound on $j$ follows from zero-gaps.md. Both starts are in case C. Each 1 therefore gives a tie in case R with orders $2m,4m$. The zero returns to C with first order $2m$. At that tie the even and odd families are aligned. Shifting them by the next zero proves the bounds on $a_4,a_5$ also at each subsequent $Z_k$ with its new order.

At every step $u$ is integral in degrees below $8m$ and $v$ below $12m$, initially by the same formulas (the empty $a_2$ has only its degree 6 term below degree 8). After one or more blocks the needed sharper statements are
$$
 j=x^3+O_4,\qquad u=x^6+O_7,\qquad v=j^3+O_{12}.
$$
To verify these and obtain the recurrence, let
$$
 V=U(Z_k1)=j-x^2,\quad h=U(Z_k10)-V,\quad X=V+h.
$$
Here $V$ starts at $2m$, $h$ at $4m$. Denote the next $j,u,v$ by $J,U_2,U_3$ respectively. Direct row updates give
$$
\begin{aligned}
 h&=u-D_1(x)-V^3/3\\
  &=u+x^4+x^5-x^7-jx^4+O_8,\\
 J&=v-D_2(x)+(V^3-X^3)/3+O_{12},\\
 U_2&=-D_3(x)+O_{16}=x^{12}+x^{15}+O_{16},\\
 U_3&=-D_4(x)+O_{24}=-x^{18}+O_{24}.
\end{aligned}
$$
For example $P_2(V)$ starts at $18m$ and can be dropped in $J$. In the first equation the possibly fractional degree-six terms combine before reduction. In $J$ use $X=V+h$ before dividing by 3. Its potentially fractional $h^3/3$ starts at $12m$. These formulas show $J=-x^6+O_8=X^3+O_8$, $U_2=X^6+O_{14}$ and $U_3=J^3+O_{24}$. Since the new scale is $2m$, this proves the sharper statements inductively.

### Why a constant 3 is subtracted

Let $H_k=U(Z_k110)$ and put
$$
 L(x,j,u)=u+x^5-x^7-x^4j-x^2j-j^2-x^6.
$$
After the two 1s the response is $W=h-V^2$. It starts at or above $5m$. The next zero adds $v-D_2(x)-D_1(V)-P_1(W)$ modulo 3. Consequently $H_k=L(x,j,u)+O_8$ and $H_{k+1}=L(X,J,U_2)+O_{16}$. These two polynomial identities follow by the displayed expansions and are checked in identities.py.

For the first block, keeping weights below 14 with weights $(1,3,6,9,4)$ on $(x,j,u,v,h)$ gives
$$
 L(X,J,U_2)=x^{13}-v x^4-j x^{10}+j^3x^4+O_{14}.
$$
At the initial prefix $j$ has order strictly above $3B$ and $v$ has order at least $12B$, so $H_1$ has exact order $13B$.

For later blocks substitute $v=j^3+O_{12}$, and write $\delta=j-x^3$. The expansion through weights strictly below 16 is
$$
\begin{aligned}
 L(X,J,U_2)-(x^8-x^9)L(x,j,u)
 ={}& \delta^2x^8-\delta x^6(u-x^6)\\
    &+x^9(x^6-j^2)+O_{16}.
\end{aligned}
$$
All terms on the right have order at least $16m$ since $\delta=O_4$ and $u=x^6+O_7$. Therefore
$$
 H_{k+1}=(x^8-x^9)H_k+O_{16}\quad(k\ge1).
$$
Starting at $13B=8(2B)-3B$, this gives
$$
 \operatorname{ord}H_k=8m-3B.
$$
The leading product always lies strictly below the discarded range, at $16m-3B$ in the old scale. Thus the deficit $3B$ persists under all the doublings.

### The remaining digits

For $k\ge2$ read 1 after $Z_k110$. The change $j$ at $Z_k110$ starts at or above $16m$. Indeed the row $a_2$ at $Z_k11$ is
$$
 a_4-D_3(x)-D_2(V)=x^{15}-x^6j^3+O_{16}=O_{16},
$$
where $a_4$ on the right belongs to $Z_k$, and we used $j=x^3+O_4$ there. The other terms in the new change are $-P_2(W)+P_1(W)-P_1(H_k)$. They start later because $H_k=W-x^6+O_8$ and $\operatorname{ord} H_k>6m$ for $k\ge2$. Also the row $a_2$ at $Z_k110$ has order $18m$. The leading term comes from $-D_4(x)$ in $a_3$ at $Z_k11$, with the remaining terms $a_5$, $-D_3(V)$ and the zero corrections all later.

Set $t=8m-3B$. Since $2t<16m$, reading 1 now gives first order $2t$. Its change has order $18m$ because $4t>18m$ and the cubic correction starts still later. The ratio $18m/(2t)$ lies strictly between 1 and $4/3$ for $m\ge4B$. Thus appending the final 01 gives the trapped orders $(4t,54m)$ by the one-zero rule of zero-gaps.md. This is the asserted formula.

## Census and verification

The programs use Linux with GNU C++17 and Python 3. The weighted identity checker also requires SymPy. Keep assertions enabled.

~~~sh
g++ -O3 -std=c++17 census.cpp -o census
./census > census.txt
python3 identities.py
python3 verify.py
~~~

The census visits all 797,161 normalized interiors of lengths 0 through 12. Of these 531,440 end in a nonzero digit. It uses the scaled residuals in rows.hpp through degree 729, as described in cancellation.md. To avoid discarding a word whose final orders exceed that precision, it tracks the start of every run. Before a possible gap and following unit, the prefix has length at most 10. Its largest first order is 433. Thus even if the raw first positive row exceeds the cutoff we can decide every comparison to $4d/3$ or $3d/2$. Below those bounds the row order equals $e$ because the discarded cubic starts at $3d$.

For a single zero the new run starts trapped exactly at $1<e/d<4/3$ with orders $(2d,3e)$. For multiple zeros there is no trapped start in the census. In the only case needing extra care, $e=d$, the code verifies $2d(w0)<3d(w)$ whenever two zeros and a unit fit. The zero-gap rules then apply. Initial zeros lie in C. Within a run exactly the trapped prefixes stay trapped, with orders updated by $(d,e)\mapsto(e,3d)$. The program checks the classification against the direct row test wherever $2d\le729$ and checks all predicted trapped orders up to truncation. Restricting the count to the previous $2d\le729$ sample recovers 21,580 words in 22 pairs. The full count uses the run and gap arguments in addition to the calculation.

The low and high counts in families.csv refer to the two orientations. The after-gap count is the number of trapped words ending immediately after a zero and a unit. The example column holds a shortest witness, with orders recomputed by verify.py using the original integral ghost equations. Read ratio columns as text to avoid spreadsheet date conversion. The three lines containing arrows in census.txt count changes of family from the most recent trapped prefix within the finite census, each with an example split at that prefix. They are not a complete reachability graph.

The independent checks also cover the two explicit transitions and the infinite construction at $k=2,3,4,5,6$ from the empty prefix, plus $k=2$ from 1101 and 11011 followed by 00. The accompanying files include the earlier mathematical notes for their lemmas. Reproduction here uses the programs listed above.


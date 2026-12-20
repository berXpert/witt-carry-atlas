# Crossing 3 in the ternary Witt experiment

**December 19, 2026 · Computer-assisted derivation**

All three consecutive values below are attained exactly. The words are separate constructions. The multiplier $9/8$ relates their final values. The proof gives no single suffix that multiplies the current ratio by $9/8$, and makes no shortest-word claim.

Use ordinary 3-typical Witt addition over $\mathbb F_3[t]$. Read the interior word $w$ in order of increasing coordinate index. Let $U(w)$ be the last coordinate of $(1,w,0)+[t]$, with $[t]=(t,0,\ldots)$. Use the oriented ratio

$$
d=\operatorname{ord}_t U(w),\qquad
e=\operatorname{ord}_t (U(w0)-U(w)),\qquad r=e/d.
$$

| Ratio | Interior length | $d$ | $e$ | Starting word and successive blocks |
|---|---:|---:|---:|---|
| $729/256$ | 34 | 7,962,624 | 22,674,816 | 102111011 · $F_1,G_2,A$ |
| $6561/2048$ | 61 | 417,942,208,512 | 1,338,925,209,984 | 101222011 · $F_7,F_2,F_2,N_1$ |
| $59049/16384$ | 68 | 6,687,075,336,192 | 24,100,653,779,712 | 12 · $F_4,E_5,F_2,F_2,N_2$ |

The three words in table order are

~~~
1021110110101101011010101101010111
1012220110101010101010101101011010101101011010101101011010221
12010101010110101101010101010122201101010110101101010110101101010221
~~~

## Where the cancellation happens

Consider the same prefix 12010. Direct calculation gives

| Ending | $d$ | $e$ | $r$ | $(d,e)$ after one more 1 |
|---|---:|---:|---:|---|
| 111 | 48 | 144 | 3 | $(96,144)$ |
| 221 | 48 | 150 | $25/8$ | $(96,144)$ |

The term at $3d=144$ survives with 111 and cancels with 221. The ordinary next-digit competition still takes place at $2d$. Indeed, for $x=U(w)$ and $j=U(w0)-x$ the two responses are $j-x^2$ and $j+x^2$. Whenever $e>2d$, both have order $2d$. The deeper cancellation involves the new zero change, calculated below.

## Block formulas

Write $m=d,n=e,q=n/m$ at the input and $M=2^km,\ \tau=8(M-m)+3n$, where $k\ge1$. The following formulas apply to inputs satisfying the carry conditions given below.

| Block | Digits appended | Output $(d,e)$ | Extra condition |
|---|---|---|---|
| $F_k$ | $0(10)^k1101011$ | $(54M,12\tau)$ | |
| $G_k$ | $0(10)^k110101$ | $(4\tau,54M)$ | $4\tau>27M$ |
| $E_k$ | $0(10)^k1222011$ | $(54M,6(10M+\tau))$ | |
| $A$ | $0111$ | $(6m,9n)$ | $q\ge 5/3$ in this proof |
| $N_k$ | $0(10)^k221$ | $(6M,3\tau)$ | |

Only the first three are used as intermediate blocks. The last two finish the construction. In particular,

$$
A(243/128)=\tfrac32\cdot\tfrac{243}{128}=\tfrac{729}{256},
\qquad
N_k(q)=4+\frac{3q-8}{2^{k+1}}.
$$

The other two routes reach $q=2465/1536$ and $3299/2048$ before the final block. Substituting into $N_1$ and $N_2$ gives the claimed values. With the same input, increasing $k$ by one halves the remaining distance to 4. Since $4/3<q<2$, the ranges for $k=1,2,3$ lie respectively in $(3,7/2),(7/2,15/4),(15/4,31/8)$. The next $9/8$ target $531441/131072$ exceeds 4, outside this construction. Its attainability by other words remains open here.

## Carry assumptions and seeds

The supporting notes witt-density.md, sections 4–7, and witt-647.md, sections on the general block law and carry proof, are included for the $F,G,E$ inductions. Use $a_i$ for the residual rows of the first note, $P_i(z)=z^{3^i}/3^i$ and

$$
C_i(z)=\frac{(1+z)^{3^{i+1}}-1}{3^{i+1}}
       -\frac{(1+z)^{3^i}-1}{3^i}.
$$

Here $C_i$ is called $D_i$ in the first note. We have $x=a_0$ and $j=a_1-P_1(x)$. Reading 1, 2, or 0 replaces positive row $i$ by $a_{i+1}-C_i(x)$, $a_{i+1}+C_i(-x)$, or $a_{i+1}+P_i(x)-P_{i+1}(x)$ respectively. Work with integral lifts of responses and compare coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Combine fractional terms before reducing. Products of truncated rows below are in integral ranges.

Require $4/3<q<2$. Odd row $2s+1$ has order $3^sn$ with a unit leading coefficient. Positive even row $2s$ has order at least $3^{s-1}\min(3m,2n)$. When $q\ge5/3$, rows 2 and 4 agree with $U(w)^3,U(w)^9$ through degrees $3n-2m,4m+3n$ inclusive. The three intermediate block laws preserve these hypotheses.

For 12 the argument is in section 5 of the first note. For the two nine-digit seeds the direct ghost computation in seed.cpp gives prefix orders in seeds.txt. To check the rows, digit index $l$ counting from zero contributes to final row $i$ at degree $g(i+8-l)d_l$, where $d_l$ is the prefix order before that digit. For a zero $g(a)=3^a$, and for a unit $g(2s)=2\cdot3^s,\ g(2s+1)=4\cdot3^s$. Include the initial row at index $i+9$ with lower bound $\min(3^{i+9},g_{\rm unit}(i+9))$. The two smallest costs are

| Row | 102111011 | 101222011 | Winning digit index |
|---|---|---|---:|
| 0 | 108, 128 | 108, 132 | 2 |
| 1 | 192, 216 | 198, 216 | 7 |
| 2 | 324, 384 | 324, 396 | 2 |
| 4 | 972, 1152 | 972, 1188 | 2 |

Raising a row index by two triples unit costs and multiplies zero costs by nine. The same unique unit winners persist for each parity. Rows 0, 2, 4 come from the same signed powers of the response before digit 2, with exponents 54, 162, 486. The even scalar correction has no further term through $5/4$ of its leading degree. The competitor in row 0 is later than $n-2m/3$ in both cases, so cubing and taking ninth powers preserve the required precision. Row 2 competitors exceed 360 and 378 respectively, and row 4 competitors exceed 1008 and 1026. This proves the high-range agreements as well.

## The ending 0111

Suppose $5/3\le q<2$. At $w0$ use scale $m$ and write $O_c$ for terms of degree at least $cm$. Let $x,j$ denote response and zero change there, and $b_i$ its rows. By the zero shift, $x$ has order $m$, $j$ agrees with $x^3$ through $3n-2m$, rows 2 and 4 have orders $3n,9n$, and rows 3 and 5 have orders at least $9m,27m$.

The next two responses are $V=j-x^2$ and

$$
W=b_2-C_1(x)-P_1(V)-V^2=b_2+x^5-x^2j+O_6.
$$

Thus $W$ has order $3n<6m$. The rows after these two digits are $c_i=b_{i+2}-C_{i+1}(x)-C_i(V)$. Rows 1 and 3 start at $6m,18m$ from their corrections in $x$. Row 2 is

$$
c_2=b_4+x^{15}-x^6j^3+O_{18}.
$$

The error $x^6(j-x^3)^3$ has order strictly above $9n$, so $c_2$ starts at $9n<18m$. The last 1 gives $T=c_1-P_1(W)-W^2$ of order $6m$. Its zero change is $c_2-C_1(W)-P_1(T)$ of order $9n$ since the corrections begin at $12n,18m$. This proves the formula for $A$.

## The ending 221

At $Z=w0(10)^k$ now use scale $M$, with $O_c$ starting at $cM$. Denote the response, zero change, and rows 2, 3, 4 by $x,j,u,v,b$. The repeated 10 calculation in section 6 of witt-density.md gives
$$
\operatorname{ord}x=M,\quad j=x^3+O_4,\quad u=O_6,\quad v=j^3+O_{12},
\quad b=O_{18},\quad a_5=O_{27}.
$$
It also gives $H=U(Z110)$ of exact order $\tau$ with $6M<\tau<8M$, and
$$
H=u+x^5-x^7-x^4j-x^2j-j^2-x^6+O_8.
$$

Append 221. The three responses are
$$
\begin{aligned}
V&=j+x^2,\\
W&=u+C_1(-x)-P_1(V)+V^2=O_6,\\
T&=v+C_2(-x)+C_1(-V)-P_1(W)-W^2=x^6+O_8 .
\end{aligned}
$$
In $W$ the two corrections below weight 6 combine to $x^5-jx^2$. The final zero change is
$$
B=b+C_3(-x)+C_2(-V)-C_1(W)-P_1(T).
$$
The $C_1(W)$ term starts at weight 24 or later. For $P_1(T)$ it suffices to know $T$ below weight 12 because the first omitted cross term has weight at least $12+2\cdot6$. Thus use $T_2=j^3+C_2(-x)+C_1(-V)$ truncated below weight 12. The key cancellation is
$$
\boxed{B=H^3+(b-u^3)+x^9(j-x^3+x^4)^3+O_{24}.}
$$
For a reproducible expansion, combine $C_3(-x)+C_2(-V)-T_2^3/3$ before reducing. Below weight 24 it gives
$$
j^6-j^3x^{12}-j^3x^6+jx^{20}-x^{23}+x^{15}.
$$
Subtract the cube of the displayed truncation of $H$ and put $j=x^3+h$, where $h$ has weight at least 4. The remainder is $-u^3+x^9h^3+x^{21}$. These polynomial steps are checked in crossing.py. The expression for $H$ ensures integrality of $u$ below weight 8, and the combined expression for $B-b$ ensures integrality of $b$ below weight 24.

**First repetition.** When $k=1$, $\tau=8m+3n<7M$. Let $y$ be the response at $w0$. Shifting through 10 gives $u=y^{12}$ up to errors of order at least $\min(9n,15m)>\tau$ and $b=y^{36}$ up to errors of order at least $\min(27n,45m)>3\tau$. These follow from the shifted rows 4 and 6 and the first two scalar powers of $-C_3,-C_5$. The zero-shift corrections begin at $18m,162m$ respectively. Hence $b-u^3$ has order above $3\tau$. The remaining error has weight at least 21, also strictly later.

**Later repetitions.** For $k\ge2$ the preceding state has already completed one 10. In its scale $M/2$, write its response as $y$. The shifted row bounds and scalar expansions now give
$$
u=y^{12}+y^{15}+O_{16},\qquad b=y^{36}+y^{45}+O_{48}.
$$
Thus $b-u^3=O_{24}$ in the current scale. Also $j-x^3+x^4=O_5$ in the current scale. For this last identity, take the 10 shift equations for $X,J$ in section 6 of the earlier note. In the preceding scale substitute the preceding zero change $y^3+h$, with $h=O_4$, and the preceding row 3 equal to the cube of that zero change modulo $O_{12}$. Expanding $J-X^3+X^4$ below weight 10 gives zero, as checked in crossing.py. The last error in the boxed identity therefore has weight at least $9+3\cdot5=24$.

In both cases $B$ has exact order $3\tau$, greater than $18M=3\operatorname{ord}T$. This proves $N_k$.

## The comparison ending 111

At the same $Z$, take $V_-=j-x^2$ instead. The next response is $O_6$ and the third response is $-x^6+O_8$. The zero change $B_-$ satisfies
$$
B_--B=-C_3(x)-C_2(V_-)+x^{18}/3-(B-b)+O_{19}
      =j^6+O_{19}=x^{18}+O_{19}.
$$
So 111 gives exactly 3 throughout these inputs. For either ending the output row 2 has order $18M$ from the scalar correction $C_4$ on $x$. The shifted row 5 and the other corrections have orders at least $27M,24M,36M$. After one more 1 or 2, the new response has order $12M$ and its zero change has order $18M$ from that row 2. Both ratios therefore return to $3/2$. This statement uses the proved row bounds for these endings.

## Verification

Use Python 3.10 or later with SymPy and assertions enabled, plus GNU C++17 with GMP. Run inside the extracted bundle. The two older notes supply the supporting lemmas. Their unrelated searches and plots are outside this bundle.

~~~sh
g++ -std=c++17 -O3 seed.cpp -lgmpxx -lgmp -o seed
./seed > seeds.txt
python first.py
python bridge.py
python crossing.py
python routes.py > routes.txt
python checks.py
g++ -std=c++17 -O3 direct.cpp -lgmpxx -lgmp -o direct
./direct < cases.txt > results.txt
diff -u cases.txt results.txt
~~~

The 66 short-word checks recompute both orders from the ghost equations, using the expected orders only to choose a degree cutoff and check the result. The long witnesses use the carry argument and exact integer recurrences. Their full polynomials were not expanded. The proof has not been independently reviewed or formalized.

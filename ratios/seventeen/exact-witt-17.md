# Two exact Witt ratios with a common prefix

Let $U(w)$ denote the last-coordinate response of $(1,w,0)+[t]$ in the 3-typical Witt vectors over $\mathbb F_3[t]$. The indeterminate $t$ is formal. Write interior words from low to high coordinates. Define
$$
d(w)=\operatorname{ord}_t U(w),\quad e(w)=\operatorname{ord}_t(U(w0)-U(w)),\quad r(w)=e(w)/d(w).
$$

## The words

Set $C=$ `01010110101`, $A=$ `0101101` and $W=12\,C\,1\,A$. Juxtaposition means concatenation.

| Word | Digits | $d$ | $e$ | $r$ |
|---|---:|---:|---:|---:|
| `120101011010110101101` | 21 | 22,032 | 31,104 | $24/17$ |
| `1201010110101101011011` | 22 | 31,104 | 66,096 | $17/8$ |
| `12010101101011010110101010110101` | 32 | 2,488,320 | 4,758,912 | $153/80$ |
| `120101011010110101101010101101011` | 33 | 4,758,912 | 7,464,960 | $80/51$ |

The second word is $W1$. The third and fourth are $WC$ and $WC1$. Both orientations of the trapped pair occur because $(153/80)(80/51)=3$. The value $17/8>2$ is a transient. No minimal length claim is made.

### How the shared prefix was found

The previously studied block C suggested solving $18/(8+q)=153/80$ for the input ratio. This gives $q=24/17$, which also satisfies $3/q=17/8$. The earlier A formula points back to $p=19/12$ because $18/(8+3p)=24/17$. The partner $3/p=36/19$ is exactly what C would give with input $3/2$. That input is on a boundary, so the first application was checked directly. The word 12 has ratio $3/2$, and $12C$ has orders $(456,864)$. Reading 1 next gives $(864,1368)$, with ratio $19/12$. The last A produces $W$.

These formulas guided the search. The finite verification below does not assume a universal block law or a universal reciprocal rule below $3/2$.

## Reproducing the calculation

Use GNU C++17, GMP with its C++ bindings, and Python 3.9 or later. Keep assertions enabled. The file verified.txt is included for running the Python part alone.

~~~sh
g++ -O3 -std=c++17 trace.cpp -lgmpxx -lgmp -o trace
./trace > fresh.txt
diff -u verified.txt fresh.txt
python3 verify.py > fresh-result.txt
diff -u result.txt fresh-result.txt
~~~

The C++ calculation gives the responses along the path through $W1$ using the integer ghost equations, through degree 66,096. Each line gives prefix length, first degree and leading coefficient, followed by the final change order. The Python calculation uses the prefix orders and a weighted polynomial computation for the remaining digits. It does not expand a series to degree 7,464,960. This is a computational argument, without external review or proof-assistant verification.

## Why the finite check works

### Direct part

Write the input digits as $b_i$ and the output coordinates as $y_i$, with $b_0=1$ and $y_0=1+t$. At stage $i$ the ghost equations are
$$
3^i(y_i-b_i)=t^{3^i}-\sum_{j<i}3^j(y_j^{3^{i-j}}-b_j^{3^{i-j}}).
$$
The code uses only positive powers of $t$ in this equation. To recover $y_i-b_i$ modulo 3 one needs the right side modulo $3^{i+1}$. Cubing gains one digit of 3-adic precision, so each previous coordinate can start with any lift modulo 3, and its successive cubes are retained at the required precision. The code checks exact divisibility by $3^i$. Its integer multiplication packs coefficients into separate 128-bit lanes and checks a bound that excludes overflow. For every nonzero digit $b=1,2$ one has
$$
U(wb)=U(w0)-U(w)-bU(w)^2.
$$
Thus if $d(w1)<2d(w)$ then $e(w)=d(w1)$. This also recovers the intermediate ratios from the trace.

### Rows and lower bounds

Use lifts $0,1,-1$ for input digits and integral lifts of the coordinate responses $u_i=y_i-b_i$ with $u_0=t$. Define
$$
 F_i(b,z)=((b+z)^{3^i}-b^{3^i})/3^i,\quad
 f_{b,i}=F_{i+1}(b,z)-F_i(b,z).
$$
At the next coordinate $n$, form the residuals
$$
 R_j=\frac{t^{3^{n+j}}}{3^{n+j}}-\sum_{i<n}F_{n+j-i}(b_i,u_i),
 \qquad a_0=R_0,\quad a_j=R_j-R_{j-1}\ (j>0).
$$
At the empty interior the rows are $f_{0,j}(t)-f_{1,j}(t)$. Subtraction of the residuals shows that reading $b$ sends $a_j$ to $a_{j+1}-f_{b,j}(a_0)$ with an integral lift of the response in the argument. The new response at each stage is the new row zero modulo 3. The change on a zero is $a_1-a_0^3/3$. Lift changes by a multiple of 3 leave all these comparisons invariant by the binomial theorem.

Compare coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. Fractions with denominator divisible by 3 must be retained until combined. For a zero digit the first possible degree of $f_{0,i}$ is $3^i$. For a unit a lower bound is $2\cdot3^s$ at $i=2s$ and $4\cdot3^s$ at $i=2s+1$. Here is a proof for the high rows used in the computation. Up to a common sign for each power $k$, the coefficient of $F_i$ for a unit is
$$
 \frac1k\prod_{h=1}^{k-1}(1-3^i/h).
$$
The two products for $i,i+1$ agree after division by $k$ modulo 3 when $\lfloor\log_3(k-1)\rfloor+v_3(k)<i$. The linear terms agree exactly. For even $i$ the inequality holds below the stated bound. For odd $i=2s+1$ the only extra case is $k=3^{s+1}$. In the product for $i$ only $h=3^s,2\cdot3^s$ can give terms of valuation $s+1$, and their linear contribution gains a factor of 3 from $1+1/2$. All other terms have valuation at least $s+2$, as in the product for $i+1$. This proves the bound. The code separately verifies the required first coefficient at row 6.

Measure orders in units of 1,296 degrees. At W, row zero has weight 17. For a positive row $i$ take the minimum over the shifted initial row and each earlier correction using the trace orders. This gives the lower bounds
$$
17,24,48,72,144,216,432,648,1296,1944,3888,5832,11664,17496.
$$
Row 3 has exact weight 72. The unique earliest term is from the digit after prefix length 17, with $54\cdot1728=72\cdot1296$. Its coefficient in $f_{1,6}$ is a unit.

### Weighted polynomial verification

The script propagates all terms needed for $C1$ by shifting incoming rows and subtracting the correction polynomials. Let $z_0$ be the known initial response at W. At stage $j>0$ let $z_j$ stand for the unknown contribution from incoming row $j$ together with the still-fractional coefficients from the corrections to that row. This aggregate is integral modulo 3 because the new response and the remaining terms are integral. Every fractional monomial is checked to have at least the incoming lower bound, and strictly more for row 3. Thus $z_3$ retains exact weight 72. No assumed independence of these series is needed.

For each response the code verifies a unique lowest monomial involving only $z_0,z_3$, so there is no possible hidden cancellation at that degree. All powers are computed with integer lifts and rational coefficients before the reduction at each response. A correction with lowest power $p$ of a series of weight $d$ needs the series only through weight $K-(p-1)d$ to produce output through $K$. This gives the backward cutoffs printed by the script. Its forward pass verifies all orders used to set the cutoffs.

The three decisive leading terms are

| Quantity | Leading term modulo 3 | Weight |
|---|---|---:|
| $U(WC)$ | $-z_0^{96}z_3^4$ | 1,920 |
| $U(WC1)$ | $-z_0^{216}$ | 3,672 |
| Row 1 at $WC1$ | $-z_0^{288}z_3^{12}$ | 5,760 |

Since $3672<2\cdot1920$, the middle weight is also the change weight at $WC$. Since $5760<3\cdot3672$, the divided cube has no effect on the last change weight. This gives $3672/1920=153/80$ and $5760/3672=80/51$ exactly.

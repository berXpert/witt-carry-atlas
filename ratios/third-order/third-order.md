# A third-order accumulation point in ternary Witt addition

**Result.** The family $\{212/135,405/212\}$ is attained by finite words and is a limit of distinct second-order accumulation points starting from $\{80/51,153/80\}$. The construction gives membership at every finite accumulation order. It also produces infinitely many different primes in the reduced denominators of exact larger ratios. This is a computer-assisted argument. The derivation and the verification code have not been independently reviewed or formalized in a proof assistant.

## The exact example

Use ordinary ternary Witt addition over $\mathbb F_3[t]$ with $t$ formal. Write $U(w)$ for the last-coordinate response of $(1,w,0)+[t]$. The interior $w$ is read from low to high coordinate index. Define
$$
d=\operatorname{ord}_t U(w),\quad e=\operatorname{ord}_t(U(w0)-U(w)),\quad r=e/d .
$$
We represent each trapped pair by its smaller member $p$, with larger member $3/p$. All small members in the construction lie below $\sqrt3$, so distinct small members represent distinct families.

Use the words $A=$ `0101101`, $B=$ `011`, $C=$ `01010110101`. Concatenate the seed `102011001101` with $ABC$. The 33-digit result is

`102011001101010110101101010110101`

| Step | Interior length | $d$ | $e$ | $e/d$ |
|---|---:|---:|---:|---:|
| Seed | 12 | 270 | 432 | $8/5$ |
| Append $A$ | 19 | 6,912 | 9,720 | $45/32$ |
| Append $B$ | 22 | 29,160 | 41,472 | $64/45$ |
| Append $C$ | 33 | 3,297,024 | 6,298,560 | $405/212$ |
| Append 1 | 34 | 6,298,560 | 9,891,072 | $212/135$ |

A different seed is used for exact attainment because the sequence below approaches its limit strictly. No shortest-word claim is made.

## Starting at 153/80

Use the smaller member $x=80/51$ of the starting pair. The previous exact word for $153/80$ becomes the following word for $x$ after appending a single 1.

`120101011010110101101010101101011`

For inputs produced here, two suffixes act on the smaller ratio as follows.

| Suffix | Digits | Map | Fixed point |
|---|---|---|---|
| $S=C1$ | `010101101011` | $S(p)=4/3+p/6$ | $y=8/5$ |
| $T=ABC1$ | `0101101011010101101011` | $T(p)=40/27+p/18$ | $x=80/51$ |

Both maps take $[x,y]$ into itself. They are strictly increasing, with $T(y)<S(x)$. The proof of the carry rules below checks the input conditions on every iteration.

Apply $S$ a total of $n$ times and then apply $T$. The final 1 of $T$ selects the smaller member. Omitting it gives the larger member. We obtain
$$
p_n=T(S^n(x))=\frac{212}{135}-\frac{4}{2295\cdot6^n},
\qquad R_n=3/p_n\ \downarrow\ 405/212 .
$$
Here $S^n(x)=y-(y-x)/6^n$ and $y-x=8/255$. The smaller member's error divides by six each time. The last step at the limit is $T(y)=40/27+4/45=212/135$, which introduces $212=4\cdot53$.

## Why the order is at least three

Let $F$ be the set of smaller ratios attained by trapped families. Write $F^{(0)}=F$ and let $F^{(j+1)}$ be the limit points of $F^{(j)}$, using sequences of distinct real numbers. Let $E$ be all images of $x$ and $y$ under finite compositions of $S$ and $T$, including the empty composition. Both seeds are exact, so $E\subseteq F$.

For any such composition $H$ the following sequences consist of distinct points of $E$.
$$
H(T^k(y))\longrightarrow H(x),\qquad
H(S^k(x))\longrightarrow H(y).
$$
Indeed the inner sequences converge strictly and $H$ is injective and continuous. Thus every member of $E$ is a limit of distinct members of $E$. Induction gives $E\subseteq F^{(j)}$ for every finite $j$. In particular every $p_n$ belongs to $F^{(2)}$ and their limit belongs to $F^{(3)}$. This shows why assigning it a last order of three would be misleading. The same statement transfers to the larger ratios by the continuous inverse pair of maps $p\mapsto3/p$.

Even the orbit of the starting point $x$ alone has no isolated points. In that orbit one can use $H(T^k(S(x)))\to H(x)$. Its closure contains $y$, since $S^k(x)\to y$.

## Why infinitely many primes occur

The exact larger ratios paired with $T^k(y)$ satisfy
$$
R_k^*=\frac{765\cdot18^k}{8(50\cdot18^k+1)}\quad(k\ge1).
$$
The first two are $405/212$ and $3645/1906$, with $1906=2\cdot953$. Both 53 and 953 are prime.

Set $N_k=50\cdot18^k+1$. Suppose only finitely many primes divided the $N_k$. Neither 2 nor 3 divides any $N_k$. Include 17 in that finite list and choose a positive $k$ divisible by the multiplicative orders of 18 modulo each listed prime and modulo $17^2$. These orders exist by coprimality. Then $N_k\equiv51$ modulo every listed prime, so only 17 could divide it. But $N_k\equiv51\pmod{17^2}$, so 17 occurs exactly once. This contradicts $N_k>17$. Only the fixed primes $2,3,5,17$ can be removed by cancellation against the numerator. Infinitely many primes therefore survive across the reduced denominators. This does not assert a fresh prime at every iteration.

## Verification of the suffixes

This section describes the checks in blocks.py. The C++ programs independently provide the small prefix data used to start both orbits. The rest uses weighted polynomial arithmetic. In particular the full series up to degree 9,891,072 was not expanded.

### Carry rows

Use lifts $0,1,-1$ for the input $b_i$ and integral lifts $u_i$ of the response in coordinate $i$, with $u_0=t$. Define
$$
 F_i(b,z)=\frac{(b+z)^{3^i}-b^{3^i}}{3^i},\qquad f_{b,i}=F_{i+1}(b,z)-F_i(b,z).
$$
At the next coordinate $n$, define
$$
 R_j=\frac{t^{3^{n+j}}}{3^{n+j}}-\sum_{i<n}F_{n+j-i}(b_i,u_i),\quad
 a_0=R_0,\qquad a_j=R_j-R_{j-1}\ (j>0).
$$
The ghost equations give the response $a_0$ modulo 3. At the empty interior the rows are $f_{0,j}(t)-f_{1,j}(t)$. Subtraction shows that reading $b$ sends row $j$ to $a_{j+1}-f_{b,j}(a_0)$ using any integral lift of the response in the argument. The change on a zero is $a_1-a_0^3/3$. A lift change by a multiple of 3 leaves comparisons invariant since taking a cube gains at least one digit of precision.

Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$. The order of a row is its first degree outside that subgroup. Keep fractional coefficients until they are combined or bounded away. For a zero the first possible correction power is $g_0(i)=3^i$. For a unit the leading power has a unit coefficient and is
$$
g_b(2s)=2\cdot3^s,\qquad g_b(2s+1)=4\cdot3^s .
$$
For clarity, the coefficient argument is included here. Index 0 follows by expansion. At a unit, up to an identical sign at the two levels, the coefficient of $z^l$ in $F_i$ is
$$
\frac1l\prod_{h=1}^{l-1}(1-3^i/h).
$$
For $l>1$ in the indicated range, if $\lfloor\log_3(l-1)\rfloor+v_3(l)<i$ the difference vanishes modulo 3. In the even case through $2\cdot3^s$ only the endpoint escapes this test. Its sole denominator with valuation $s$ is $h=3^s$. In the odd case through $4\cdot3^s$ the exceptions are $3^{s+1}$ and the endpoint. At the former, the two top denominators $3^s$ and $2\cdot3^s$ gain an extra factor of 3 through $1+1/2$. At the endpoint the sole top denominator is $3^{s+1}$. At both endpoints the higher product minus the lower one is $-2\cdot3^s$ modulo $3^{s+1}$, giving a unit after division by $l$. The linear term cancels.

### Conditions carried from one block to the next

Write $m$ for the current response order and $q$ for its ratio. Require all odd rows $a_{2i+1}$ to have exact order $3^i q m$ with unit leading coefficient, and all positive even rows $a_{2i}$ to have order at least $3^i c m$. Use the two ranges

| Range | $q$ | $c$ |
|---|---|---:|
| H | $[14/9,8/5]$ | $1$ |
| L | $[7/5,64/45]$ | $14/15$ |

The script establishes the following transitions for inputs satisfying those conditions.

| Read | Input | Output $(d,e)$ with $n=qm$ |
|---|---|---|
| $A$ | H | $(16m+6n,36m)$ |
| $B$ | L | $(3n,6m)$ |
| $C1$ | H or L | $(216m,288m+36n)$ |

For $C$ alone the last two response orders in the $C1$ computation are $96m+12n$ and $216m$. The latter is strictly below twice the former, so it equals the change order at $C$ by $U(w1)=U(w0)-U(w)-U(w)^2$.

After $A$ the ratio is $18/(8+3q)$, and after $AB$ it is $(8+3q)/9$. Both lie in L for inputs in H. Appending $C1$ then gives $T(q)$ in H. Directly appending $C1$ to H gives $S(q)$ in H. The word `102011001101` starts in H at $8/5$. The word $12\,C\,1\,A$ starts in L at $24/17$ and $C1$ takes it to $80/51$ in H.

### How the finite checks suffice for infinitely many repetitions

For a block of length $l$ let $d_j$ denote the order just before digit $b_j$, indexed from 0. At the end the possible sources for row $i$ are the incoming row $i+l$ and the corrections of orders $g_{b_j}(i+l-1-j)d_j$. When $i$ increases by two, these bounds triple for incoming rows and unit corrections and multiply by nine for zero corrections. For the two seeds use the two empty-interior terms instead of the incoming bound. The functions check_rows and check_seed verify that at $i=1$ the unique minimum is a unit correction of the required order. At $i=2$ the lower bound suffices. These checks propagate to every positive row by parity. The inequalities are affine in $q$, so verifying both endpoints covers each interval.

The remaining problem is the actual response orders $d_j$ inside the blocks. The function verify checks these by exact expansion of the corrections. In units of $m/90$ each previous unknown incoming row contributes a variable $z_j$ with its stated lower weight. Row zero has exact weight 90, and row 3 has exact weight $270q$. At stage $j$, collect any fractional monomials in the accumulated corrections with incoming row $j$. The aggregate is integral since the actual response and the other terms are integral. The code checks that all these monomials have weight at least the stated bound, and strictly above the largest possible row-3 weight when $j=3$. This preserves both exact leading variables. Other unknowns can take any higher order.

Each leading monomial uses only $z_0,z_3$. The code checks every competing term is later at its smallest possible weight than the proposed lead at its largest. To make the bounds strict the $C1$ test splits the ranges at increments of $1/90$. In particular the leading powers for $C$ and $C1$ are $z_0^{96}z_3^4$ and $z_0^{216}$ up to units. No independence of the series represented by the variables is assumed.

For a correction starting at power $g$ of a series with lower weight $d$, output through weight $K$ needs the series only through $K-(g-1)d$. The script determines inclusive cutoffs backward and verifies the predicted leading weights forward, using rational coefficients and integer lifts. Packed exponents use 16 bits per variable with a checked total-degree bound. Thus the checks prove the stated block rules uniformly over the certified input ranges.

## Reproduce

Use Python 3.9 or later, GNU C++17 and GMP. Keep assertions enabled. The two trace files are included so the Python checks can be run by themselves. The C++ traces use the integral ghost equations by repeated cubing, with a divisibility check at each coordinate. Each output line records prefix length, order and leading coefficient, followed by the final change order. Carry-free coefficient packing uses 128-bit lanes with an explicit size bound.

~~~sh
g++ -std=c++17 -O3 trace.cpp -lgmpxx -lgmp -o trace
g++ -std=c++17 -O3 trace17.cpp -lgmpxx -lgmp -o trace17
./trace > new5.txt
./trace17 > new17.txt
diff -u verified.txt new5.txt
diff -u seed17.txt new17.txt
python3 blocks.py > new-checks.txt
diff -u checked.txt new-checks.txt
python3 families.py
~~~

The CSV contains the approach sequence followed by the exact examples $T^k(y)$. Import the word and ratio columns as text to preserve all digits.

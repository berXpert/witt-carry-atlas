# Why binary Witt families can drop together

For a binary vector $x$ of length $m$, the experiment tracks the least degree of a nonzero term of

$$
u_j=(x+(t,0,\ldots,0))_j-x_j,\qquad j=m-1.
$$

Addition inside the parentheses is 2-typical Witt addition over $\mathbb F_2[t]$. We keep $t$ formal and number the coordinates starting at zero. A silent vector has $u_j=0$. The final digit $x_j$ cancels. All vectors with $x_0=0$ are silent for $j\ge1$.

## The two branches

Fix $x_0=1$ and a prefix ending just before $x_j$. Write $v_0,v_1$ for the next responses $u_{j+1}$ when $x_j$ is respectively 0 or 1. Then

$$
v_0+v_1=u_j.
$$

Indeed, in the integral ghost recurrence, changing the digit changes the contribution from position $j$ by
$-((1+U_j)^2-1-U_j^2)/2=-U_j$, where $U_j$ lifts $u_j$. Reduce modulo 2. All earlier contributions are unchanged.

If the parent has order $d$, the two branches have identical coefficients below $d$ and opposite coefficients at $d$. This leaves exactly two possibilities.

* If a lower term appears, both orders drop to the same value.
* Otherwise one order stays at $d$ and the other increases.

Every active response is nonzero. For $j\ge1$ its highest term is $t^{2^j-1}$. The direct contribution from $(1+t)^{2^j}$ gives this term after the pure $t^{2^j}$ cancels. By induction each intermediate contribution from position $i$ has degree at most $(2^i-1)2^{j-i}\le2^j-2$.

## Why order 3 occurs only at length 3

Write $A_i,B_i,C_i$ for the coefficients of $t,t^2,t^3$ in $u_i$. Thus $(A_0,B_0,C_0)=(1,0,0)$. Use the binary digits as integer lifts and lift each coefficient of $u_i$ to 0 or 1 in $U_i$. The Witt ghost equations give

$$
u_j\equiv \frac{t^{2^j}}{2^j}
-\sum_{i<j}\frac{(x_i+U_i)^{2^{j-i}}-x_i^{2^{j-i}}}{2^{j-i}}\pmod 2.
$$

Combine the terms before reducing. The exact integral addition polynomials satisfy the equality before reduction. Replacing an output by a lift differing by a multiple of 2 changes its $2^r$-th power by a multiple of $2^{r+1}$, by repeated squaring. This justifies the chosen lifts.

The linear equation gives $A_1=1$ and $A_{j+1}=(1+x_j)A_j$ for $j\ge1$. If all intermediate digits are zero, the order is 1. Otherwise let $k\ge1$ be the first subsequent position with $x_k=1$. Then $A_i=1$ exactly through $i=k$.

The following coefficient details use ordinary integer arithmetic before reduction for the terms with denominator 2. For $j\ge2$, the quadratic equation is

$$
B_j\equiv-\sum_{i<j}x_iB_i-
\frac{1}{2}\sum_{i<j}(2^{j-i}-1)x_i^{2^{j-i}-2}A_i\pmod 2,
$$

with $0^0=1$. We have $u_1=t$. For $2\le j\le k+1$ the second sum contains only $i=0,j-1$, and its half is $2^{j-1}$. Thus $B_i=0$ through $k+1$, and $A_iB_i=0$ everywhere. For $j\ge k+2$ the second sum contains only $0,k$ and its half is odd. Hence $B_{k+2}=1$ and $B_{j+1}=(1+x_j)B_j$ for $j\ge k+2$.

In the cubic equation the mixed products $A_iB_i$ vanish. The coefficient $\binom{2^r}{3}/2^r$ is odd in the 2-adic sense for $r\ge2$ and zero for $r=1$. Therefore

$$
C_j=\sum_{i<j}x_i C_i+\sum_{i\le j-2}x_iA_i
\quad\text{in }\mathbb F_2.
$$

At $j=k+1$ with $k\ge2$, the two terms $x_k C_k$ and $x_0 A_0$ cancel since $C_k=1$. For $k=1$, we instead get $u_2=t^3$. At $j=k+2$ the order is 2 because $B_{k+2}=1$. From then on, both $B_j$ and $C_j$ are multiplied by the same factor $1+x_j$ at each step. Whenever $B_j$ vanishes, $C_j$ also vanishes. That excludes order 3 at every length $m\ge4$.

## Numerical checks

The binary enumeration used the ghost recurrence modulo $2^{20}$ before division. The cutoff in degree started at 64 and doubled for unresolved prefixes until 8,192. Every active case had a leading term by degree 4,224. A second implementation using integer packing checked every order through length 12, then 262 paths to length 20 including the largest orders. The two calculations agreed.

The accompanying CSV counts full vectors, including both choices for the final coordinate. The three comparison columns refer to the order of the preceding coordinate for the same vector. They are blank for silent vectors and at the initial length. The table below counts only active vectors in the last four columns.

| Length | Maximum | Distinct orders | Lower | Same | Higher |
|---:|---:|---:|---:|---:|---:|
| 2 | 1 | 1 | — | — | — |
| 3 | 3 | 2 | 0 | 2 | 2 |
| 4 | 5 | 3 | 4 | 2 | 2 |
| 5 | 6 | 5 | 4 | 6 | 6 |
| 6 | 10 | 7 | 4 | 14 | 14 |
| 7 | 14 | 10 | 4 | 30 | 30 |
| 8 | 26 | 13 | 20 | 54 | 54 |
| 9 | 34 | 20 | 36 | 110 | 110 |
| 10 | 40 | 28 | 48 | 232 | 232 |
| 11 | 66 | 41 | 120 | 452 | 452 |
| 12 | 96 | 54 | 212 | 918 | 918 |
| 13 | 176 | 87 | 464 | 1,816 | 1,816 |
| 14 | 264 | 121 | 888 | 3,652 | 3,652 |
| 15 | 432 | 168 | 1,828 | 7,278 | 7,278 |
| 16 | 640 | 228 | 3,552 | 14,608 | 14,608 |
| 17 | 1,056 | 346 | 7,152 | 29,192 | 29,192 |
| 18 | 1,792 | 488 | 14,304 | 58,384 | 58,384 |
| 19 | 2,560 | 679 | 28,632 | 116,756 | 116,756 |
| 20 | 4,224 | 938 | 57,192 | 233,548 | 233,548 |

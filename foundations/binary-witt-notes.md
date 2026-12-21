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

If the parent has order $d$, the two branches have identical coefficients below $d$ and different coefficients at $d$. This leaves exactly two possibilities.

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

## Formal verification and further consequences

[Milestone 09.3](../lean/STATUS.md#milestone-09-results) proves the branch identity and the order-three exclusion using genuine Witt addition. At the parent order one coefficient is zero and the other is one. Additive negation in characteristic two fixes both bits. The [branch theorem](../lean/WittCarryAtlas/Binary/Branches.lean) identifies the one child with the second response $B(w)$. With $e=o(B(w))$, both children drop exactly for $e<d$. For $e=d$ the zero child rises. For $e>d$ the one child rises. Each parent that does not drop contributes one unchanged and one rising branch, so these two counts agree for any finite collection of parents.

### A seven-state proof through degree three

Let $R_j$ be normalized ghost $j$ of the integral difference row, with $R_0$ the integral response. The [row update](../lean/WittCarryAtlas/Witt/Normalized.lean) is

$$
R'_j=R_{j+1}+F_j(b,U)-F_{j+1}(b,U),
\qquad F_j(b,U)=\frac{(b+U)^{2^j}-b^{2^j}}{2^j}.
$$

For $j\ge2$ the difference is negligible modulo 2 through degree three. At $b=0$ both powers start at degree at least four for a zero-constant lift. At $b=1$, setting $N=2^j$, the three scalar coefficients of the difference are $0,-N/2,-N(N-1)/2$. All are even. The same estimate at the empty word and induction give $R_j\equiv0$ through degree three for every $j\ge2$.

The [certified table](../lean/WittCarryAtlas/Binary/CubicTable.lean) therefore stores just the head modulo two and twice the next row modulo four. These entries represent terms through degree three only. A zero in the head column means order greater than three.

| State | $R_0$ modulo 2 | $2R_1$ modulo 4 | Append 0 | Append 1 |
|---:|---|---|---:|---:|
| 0, start | $t$ | $t^2+2t^3$ | 1 | 2 |
| 1 | $t+t^3$ | $t^2$ | 1 | 3 |
| 2 | $t^3$ | $2t^2+2t^3$ | 4 | 5 |
| 3 | $0$ | $2t^2+2t^3$ | 5 | 5 |
| 4 | $t^2$ | $0$ | 4 | 6 |
| 5 | $t^2+t^3$ | $0$ | 5 | 6 |
| 6 | $0$ | $0$ | 6 | 6 |

The [transport proof](../lean/WittCarryAtlas/Binary/CubicRows.lean) uses lift stability to select representatives of the response coefficients. It verifies the head update modulo four after multiplying by two, and the auxiliary update modulo eight after multiplying by four. This keeps the half-integral terms until they can be combined.

### Exact low-order counts

For $n=m-2$ interior digits, the [population theorems](../lean/WittCarryAtlas/Binary/Counts.lean) give $2^{n+1}$ silent vectors. Among active vectors the following counts include both terminal choices.

| Order | Interior word | Full count |
|---:|---|---:|
| 1 | All zeros | $2$ |
| 2 | $0^a1b0^c$ for arbitrary bit $b$, with $a,c\ge0$ | $4\max(n-1,0)$ |
| 3 | The singleton `1` | $2$ if $n=1$, otherwise $0$ |

For order two the first one has $n-1$ possible positions when $n\ge1$, and the following bit is free. An order above three has only two possibilities. If the interior ends at its first one, both children have order two. Otherwise every continuation stays above three. The table does not determine the exact orders within this last class.

## Numerical checks

Run `python3 -B foundations/binary_regression.py` from the repository root. The script checks the population identities against the archive through length 20. It recomputes all 2,047 active interiors through length 12 with the packed integer ghosts through degree 96. The default example in `binarycheck.py` stops at degree 75, where its zero label includes 11 unresolved active interiors at length 12. Their actual orders are 80, 84 or 96.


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

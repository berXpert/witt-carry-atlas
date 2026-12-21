# Two legal ternary suffixes generate every projective map modulo powers of three

[Operator connection](operator-bridge.md) · [Checker](operator_bridge.py) · [Output](operator-results.txt) · [Block laws](../../lean/WittCarryAtlas/Ratios/Blocks.lean)

**Research proof.** This argument starts from the verified rational block laws. The group calculation, cycle classification and real limit are new deductions in these notes and await independent review. They require no conjecture about zero steps or centered coefficients.

## What is being measured?

Use columns $(e,d)^t$, so the slope is $r=e/d$. For $n\ge1$ let $R_n=\mathbb Z/3^n\mathbb Z$. To reduce an order pair, first divide out the common power of three, then identify columns differing by a unit in $R_n$. This gives a point of the projective line $\mathbb P^1(R_n)$. It consists of the $3^n$ points $[r:1]$ and the $3^{n-1}$ points $[1:3u]$. The second chart matters whenever the reduced denominator is a multiple of three.

An invertible matrix over $R_n$ is considered up to a common **unit** scalar. The resulting group is $\mathrm{PGL}_2(R_n)$. The claim is about a single suffix working on every admissible input at the chosen precision. No prescription of the common scale of the unreduced orders is implied.

## 1. Two fixed words

Read the following labels from left to right in the order of appending. They stand for blocks of digits, not the response polynomials $A_w,B_w$.

| Label | Blocks | Digits | Matrix after removing common scale |
|---|---|---:|---|
| A | $G_4,F_2,F_5$ | 45 | $A=\left(\begin{smallmatrix}7&281\\4&160\end{smallmatrix}\right)$ |
| B | $G_6,F_2,F_5$ | 49 | $B=\left(\begin{smallmatrix}7&1180\\4&672\end{smallmatrix}\right)$ |

Here $G_k$ appends $0(10)^k110101$ and $F_k$ appends $0(10)^k1101011$. For $s=2^k$, the [unreduced laws](../../ratios/rational/rational-witt.md#2-the-block-operations-used-in-the-proof) give

$$
L_{F_k}=\begin{pmatrix}36&96(s-1)\\0&54s\end{pmatrix},\qquad
L_{G_k}=\begin{pmatrix}0&54s\\12&32(s-1)\end{pmatrix}.
$$

Multiplying $L_{F_5}L_{F_2}L_{G_k}$ gives exactly $2^9 3^7$ times the displayed matrix for $k=4,6$. Remove that common scalar **before** reducing. The remaining determinants are $-4,-16$, both units at three. Hence even for long strings there is no further common factor of three from the matrix action on a primitive column.

[Admissibility](../../lean/WittCarryAtlas/Ratios/Admissible.lean) includes the seed 121 and every unit-ending interior word with $4/3<r<2$. The endpoint $r=2$ has extra conditions. The strict guard for $G_k$ is $5s+12r>32$, automatic at $k\ge2$ in this domain. Every output restores interior admissibility. Thus **all positive strings of A and B are legal**, and one can start from 121.

## 2. The full group at every precision

**Claim.** At each $n\ge1$, the forward strings of A and B generate $\mathrm{PGL}_2(R_n)$.

At fixed precision this is a finite group. Positive powers of a generator include its inverse and the identity. It is therefore legitimate to use inverses in a proof of generation. The actual suffixes emitted by the [search](operator_bridge.py) use only forward blocks.

The key exact relation is

$$
B=AN,\qquad N=\begin{pmatrix}1&8\\0&4\end{pmatrix}.
$$

Modulo three, $A$ permutes the four projective points cyclically, $2\to\infty\to1\to0\to2$, and $N$ acts by $r\mapsto r+2$ fixing infinity. Their subgroup has order divisible by four and three. It is contained in the faithful permutation group on four points. The only index-two subgroup of the symmetric group is the alternating group, which contains no four-cycle. Hence the subgroup has order 24 and is the full projective group.

Now lift from $n$ to $n+1$. The kernel of reduction consists of $I+3^n X$ with $X$ a two-by-two matrix over $\mathbb F_3$, modulo scalar matrices in $X$. Multiplication adds the classes. This vector space has dimension three.

By the geometric sum,

$$
N^{3^n}=\begin{pmatrix}
1&8(4^{3^n}-1)/3\\0&4^{3^n}
\end{pmatrix}.
$$

The valuation of $4^{3^n}-1$ is $n+1$. Start at $4-1=3$, then cube at each step. The linear term of $(1+u)^3-1$ is uniquely lowest when $3\mid u$. Thus the kernel contains a nonzero multiple of the upper matrix unit $E_{12}$ in the generated subgroup. Conjugation by lifts of the mod-three group supplies the lower matrix unit and a third independent direction. Explicitly, swapping coordinates supplies $E_{21}$, and conjugating $E_{12}$ by $\left(\begin{smallmatrix}1&0\\1&1\end{smallmatrix}\right)$ gives $\left(\begin{smallmatrix}-1&1\\-1&1\end{smallmatrix}\right)$, with nonscalar diagonal. These classes span the entire kernel. Surjectivity at the preceding level now proves surjectivity at the next one.

In particular the closure of the forward projective actions is $\mathrm{PGL}_2(\mathbb Z_3)$. This is a precision-by-precision statement. It does not give a single fixed finite suffix for every precision.

## 3. A single suffix cycles through all slopes

Let $X$ be an integral matrix with unit determinant at three. It acts as a single cycle at **every** level if and only if

$$
\det X\equiv2\pmod3,\qquad \operatorname{tr}X\not\equiv0\pmod3,\qquad
v_3((\operatorname{tr}X)^2-2\det X)=1.
$$

To see this, write $t=\operatorname{tr}X$, $u=\det X$. Modulo three a four-cycle has no eigenline and cannot have trace zero, since trace zero would make the square scalar. Nonzero trace and nonsquare discriminant $t^2-4u$ are equivalent here to the first two conditions. Conversely these conditions exclude a fixed point and a scalar square, giving a four-cycle.

By Cayley–Hamilton the coefficient of $X$ in $X^4$ is $t(t^2-2u)$. Under the first two conditions this is divisible by three. If it is divisible by nine the projective order at level two divides four, so the 12-cycle fails. Otherwise, after scaling by a 3-adic unit, $X^4=I+3Y$ with $Y$ a nonzero multiple of $X$ plus a scalar modulo three. It has no eigenline modulo three.

For each $h\ge0$, cubing shows that the scaled fourth power raised to $3^h$ is $I+3^{h+1}Y_h$ with $Y_h\equiv Y\bmod3$. This moves **every** primitive column at level $h+2$ since the displacement is nonparallel modulo three. Raising to an exponent prime to three preserves this first displacement. The period of every point at level $n$ is exactly $4\cdot3^{n-1}$, the number of points.

The criterion holds for A, B and the silver matrix $M=\left(\begin{smallmatrix}2&1\\1&0\end{smallmatrix}\right)$. Their respective values of $t^2-2u$ are $27897,461073,6$. For example, starting at $[2:1]$:

| Step | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A modulo 9 | 2 | $[1:6]$ | 1 | 0 | 8 | $[1:3]$ | 7 | 3 | 5 | $[1:0]$ | 4 | 6 |
| M modulo 9 | 2 | 7 | 6 | $[1:6]$ | 8 | 1 | 3 | $[1:3]$ | 5 | 4 | 0 | $[1:0]$ |

The cycles have different orderings. The trace invariant $(\operatorname{tr}X)^2/\det X$ is $-167^2/4$ for A and $-4$ for M. Thus no invertible linear change of coordinates over $\mathbb Q_3$ conjugates them projectively.

### Which other initial blocks work?

For $G_k,F_2,F_5$ with $k\ge2$, **exactly** $k\equiv4,6,10,12\pmod{18}$ work. To check, put $h=2^k/16$, $L=(2^k-1)/3$. After the same scalar division the matrix is

$$
\begin{pmatrix}7&h+56L\\4&32L\end{pmatrix},\qquad \det=-4h.
$$

For odd $k$, $L$ has valuation $-1$, so clearing the factor of three to get a primitive matrix gives a singular reduction. For even $k$, the determinant is 2 modulo three. The two tests on the trace $7+32L$ depend only on $2^k\bmod27$, and $2^{18}\equiv1\bmod27$.

| $k$ modulo 18 | 2 | 4 | 6 | 8 | 10 | 12 | 14 | 16 | 0 |
|---|---|---|---|---|---|---|---|---|---|
| Trace modulo 3 | 0 | 2 | 1 | 0 | 2 | 1 | 0 | 2 | 1 |
| $t^2-2u$ modulo 9 | 2 | 6 | 3 | 2 | 3 | 6 | 2 | 0 | 0 |

## 4. Simultaneous real convergence and ternary cycling

On the real interval the A map is $r\mapsto(7r+281)/(4r+160)$. It sends admissible inputs into the interior and has derivative $-4/(4r+160)^2$. Thus all iterates converge to

$$
\rho=\frac{\sqrt{27905}-153}{8}=1.755987165\ldots .
$$

For any fixed $n$ and target projective transformation modulo $3^n$, choose a forward string realizing it. Follow it with any multiple of $4\cdot3^{n-1}$ copies of A. This leaves the entire projective action unchanged at that precision, while the real output tends uniformly to $\rho$. In particular an arbitrarily small real neighborhood of $\rho$ contains realized ratios from **every** ternary projective class at every finite precision.

## 5. Reproduction

From the repository root run

~~~sh
python3 research/arithmetic/operator_bridge.py
python3 research/arithmetic/operator_bridge.py --matrix 2 1 1 0 --level 2
~~~

The checker verifies both integer products, tests the classification for $2\le k\le55$, follows three cycles through level nine and enumerates the full groups through level three. It checks exponent arithmetic and returns explicit positive words for two target matrices through level seven. The optional search uses a bounded two-sided breadth-first search, minimizing the number of A/B labels within the search radius. The length counts labels, which have unequal digit lengths. Exhausting the bound gives no nonexistence conclusion.

These computations use the proved block formulas. They do not expand the enormous Witt polynomials of the output words. See [recorded results](operator-results.txt).

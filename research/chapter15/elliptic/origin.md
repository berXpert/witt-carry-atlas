# Exactly which placements tie at the origin?

**Research deduction from the [C15.4 origin induction](../cartier/proof.md).**
For eligible $k$ the only nonsingleton fibers of $h\mapsto c_0$ are

* $\{1,3\}$ at $k=4$,
* $\{4,7,10,\ldots\}\cap[1,k-1]$ at each eligible $k\ge9$.

Thus C15.6 only requires distinguishing $c_1$ within the second family
for $k>10$. The stronger one-point question requires all placements.
For example, $h=1$ is just one above the common $c_0$ of the second family.

Let $L=\lfloor k/3\rfloor-1$, $R_t=27^t$ and
$U_t=\sum_{i=1}^{t-1}(R_i+2\cdot3^i)$. Subtract from $3c_0$ the common term
$$
 B=84+\sum_{j=4}^k6\cdot3^{j-1}+2\cdot3^k+
       \sum_{t=1}^L2R_t .
$$
Then $D=3c_0-B$ is as follows, restricting to $h<k$.

| Placement | $D$ |
|---|---:|
| $1$ | $U_{L+1}+3$ |
| $2$ | $0$ |
| $3$ | $3$ |
| $h\ge4$, $h\equiv1\pmod3$ | $U_{L+1}$ |
| $3t+2$, $t\ge1$ | $U_t-2R_t$ |
| $3t+3$, $t\ge1$ | $U_t+4R_t$ |

From the six-trit seeds the initial derivative order plus Cartier gap
is 87 for $h=1,3$ and 84 otherwise. Group the extra increments $e_j$
in equation (4) by triples starting at $j=3t+1$. Any remaining last
step at $j\equiv1$ adds zero extra. At the first index of a triple
the residual order is either $5R_t+2\cdot3^{t-1}$ (high) or $14R_t/3$
(low). This follows from the seeds 137 and 126 and the tripling of
the high excess. A negative digit in the first position leaves the
residual order rule unchanged. In the other two positions it switches
the subsequent triples to low. A low trajectory stays low. The seeds
for $h=2,3$ already start low.

By the cases following (6), an unexceptional triple has total
extra $3d-12R_t$, equal to $3R_t+2\cdot3^t$ when high and $2R_t$
when low. At $h=3t+2$ the middle extra is suppressed and the triple
contributes zero. At $h=3t+3$ the last extra complements the middle
one to $6R_t$. Subtracting the low contribution yields the table.

If $L=0$ direct substitution gives just the stated exception at four.
For $L\ge1$, $U_{L+1}\ge33$. The values $U_t-2R_t$ are negative
and strictly decreasing, since $R_t+2\cdot3^t<2R_t$ and $R_{t+1}=27R_t$.
The values $U_t+4R_t$ increase strictly and exceed 3. For $t<L$ they
are below $U_{t+2}\le U_{L+1}$, whereas for $t=L$ the value exceeds
$U_{L+1}+3$. This proves the list, with a single member of the
progression at six and seven.

[origin.py](origin.py) checks the formula and the full partition through
$k=100$ against the existing recurrence. It also checks all 33 measured
origin orders through $k=10$. Only the latter comparison uses observation
summaries. This is a research argument outside Lean.

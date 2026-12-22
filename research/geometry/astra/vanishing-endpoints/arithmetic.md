# Independent evaluation of the two 40-digit coefficients

All degrees in this note are inclusive. I use the [local ghost difference and notation](../two-run-excess/README.md#1-local-ghosts) and the [scalar tripling table](../../../../exploration/tripling.md). The endpoint comparison, the predicted cancellation and the two normalized S and D maps are not inputs to this computation.

## Raw update and its precision

For pairs $(1,x_j)$ put $s=3^{j-1}$, $X=O_j=t^{2s}P$, $Y=E_j=t^{4s}U$. Write $\mu_j=1-\sum_{i\le j}x_i$ using representatives $0,\pm1$. Primes advance a pair. For $j\ge3$, at normalized degrees through $6s$,
$$
\begin{aligned}
 P' &=P^3+t^{2s}(x_jP^4-U^2)+t^{4s}P^5+C_j t^{6s},\\
 U' &=U^3+t^{4s}U^4-x_{j+1}(P')^2-t^{6s},\\
 C_j &=\mu_{j-2}+(\mu_{j-1}-\mu_j-x_j)/3.
\end{aligned} \tag{A}
$$
The division uses integer representatives. Here is the derivation needed for the computation. Subtract the lower ghost variation at $t^3$ from the variation two indices later. Old terms enter with minus the scalar tripling difference $\Delta_k$. Use order-preserving lifts and additive congruence modulo $3\mathbb Z_{(3)}$ until divided coefficients cancel. Replacing the old lifted cube by evaluation at $t^3$ is legitimate by lift stability.

For $X'$ through $12s$ the new terms are
$x_j X^4+X^5-28x_j X^6/3-Y^2-Y^3/3$.
Only the older $E_{j-1}^9/3,E_{j-2}^{27}$ reach this window, right at the end. Their leading coefficients together with the two divided new terms give $C_j$ since $28\equiv1\bmod9$. For $Y'$ through $18s$ the new terms are $Y^4-x_{j+1}(X')^2-(X')^3/3$. The old $X^9/3$ cancels the divided cube at that degree and $O_{j-1}^{27}$ contributes $-1$. The other terms are later by the [tripling bounds](../g4-g5/endpoint.md#closing-the-strict-windows). This proves (A). In particular the older odd row remains a shared mathematical input to this test and the original G5 extension.

## Two starting rows

For earlier placement $h$, use $j=3h-1$ and $r=3s$. Run integer ghosts for the all-positive word of length $2j$ through $8s$. Its penultimate coordinate has constant one. Removing that constant gives $X$, while the last coordinate gives $Y$. Formula (A) needs both units only through $4s$ to compute the next units through $6s=2r$. Here $C_j=1$. [seed.cpp](seed.cpp) builds $P'$ and both choices of $U'$ by varying $x_{j+1}$. For $h=1$ read the initial rows directly from the small ghosts instead.

At $h=5$ this uses 28 digits and a cap of 12,754,584. At pair 15 the resulting odd unit and both even units each have 9,565,939 trits. All three rows were compared in full with actual integer ghosts for $h=2,3,4$.

## Sampling the last five pairs

[track.py](track.py) follows the signs from pair $3h$ through pair $3h+5$ separately as $(-,+,+,+,+,-)$ and $(+,+,+,-,+,-)$. The index $i$ in the program counts advances from the start. At each step let the incoming scale be $s$. For any unit $V$ abbreviate $V[d]=[t^{s+d}]V$. In the next row the same notation centers at $3s$. Track $d=0$ and signed powers of three with $|d|\le s$ in the next row. Recursion starts at the final positive offsets $9r,3r,\ldots,1$.

The run bounds and [low support](../two-run-excess/README.md#8-reconciliation-with-the-older-endpoint-calculation) give $P=-1+O(t^{2s/3})$, $U=\mu+O(t^{2s/3})$. Below degree $s$ the only possible nonconstant indices are $s-3^i$, $3^i\le s/3$. Set $K=P[-s/3]$, $K'=P'[-s]$. Write $m=\mu_j$, $x=x_j$, $x'=x_{j+1}$ and $Z=[t^{s+d}](xP^4-U^2)$. Formula (A) gives
$$
 P'[d]=P[d/3]+Z-\mathbf1_{d=s},\quad
 U'[d]=U[d/3]+m^4\mathbf1_{d=s}
       -x'(P'[d]+(K')^2\mathbf1_{d=s}).
$$
A noninteger argument means zero. The square of the first correction in $P'$ reaches exactly $4s$ and must be included. The following exhaust the requests for $Z$.

* At $d=-s$ use $x-m^2$. For $-s<d\le s/3$ the expansion gives $-xP[d]+mU[d]-\mathbf1_{d=s/3}U[-s/3]^2$.
* At the first early step and $d=s$, $x=-1$ and $U$ starts at degree at least $s$. Hence $Z=P[s]+K-U[0]^2$ from $P^3P$ and the square.
* When $x=1$, $m=\pm1$, write $W=U-mP^2$. In the cases using this substitution $W$ has order at least $s$. For $m=1$ the initial negative sibling supplies $W$. For $m=-1$ the preceding pair has boundary zero and its even unit $V$ starts at least at its scale $s/3$. Thus $W=V^3-t^{2s}$ through $2s$ by (A). The fourth power is later. Using $P^4-U^2=mP^2W-W^2$ gives $Z=mW[d]$ for $0\le d\le s/3$ and
$$
 Z=m\left(W[s]+P[0]W[0]+\sum_{k=1,3,\ldots,s/3}P[-k]W[k]\right)-W[0]^2
 \quad(d=s).
$$
The sum runs over powers of three. This substitution prevents an unnecessary request for a high individual coefficient. All required previous zero-boundary rows here are the negative provisional prefix or the positive continuation after it, whose bounds follow from the signed run recurrence. The program asserts its index and sign preconditions.

For an extra check of the [sample recurrence](classification.md), `raw_next` in [classify.py](classify.py) stops on the later path after three advances. At the final tie there, $s=9r$, $W[s]=b_h-1$. Combine $P[s/3]+U[s/3]=W[s/3]-K^2$ before taking the two cubes. Since $x'=-1$, the $-1$ from $P^5$ cancels $m^4$, leaving $W[s/3]-K^2+Z+(K')^2$. All lower requested offsets use the ordinary tracker.

## Wider calculation of the next input

The extra task is $b_5$, a single coefficient of a 32-digit word. This section is unnecessary for testing the 40-digit difference. Starting again at $j=3h-1$, $h=2,\ldots,5$, [frontier.cpp](frontier.cpp) computes $X'$ through $18s$ and the positive $Y'$ through $24s$. It reads the six variations from $O_{j-2}$ through $E_j$ from a separate integer run through $14s$. For $h=5$ that cap is 22,320,522. The older variations have constant one removed. A short row ending at its polynomial degree is padded by zeros.

Write $X_i=O_{j-i}$ and $Y_i=E_{j-i}$ in this paragraph. In addition to $X^3,Y^3$ the new terms are $-D_1(1,X)-D_0(1,Y)$ and $-D_1(1,Y)-D_0(1,X')$ respectively. The old terms are obtained from the following finite table of **negative** tripling differences. [scalars.py](scalars.py) checks the complete intervals with rational binomials.

| Lower index | Last checked power | Surviving terms in $-\Delta_k(1,Z)$ |
|---:|---:|---|
| 0 | 13 | $Z^9/3+Z^{10}+Z^{11}-5Z^{12}/3-Z^{13}$ |
| 1 | 27 | $Z^{21}+Z^{24}-8Z^{27}/9$ |
| 2 | 40 | $Z^{27}$ |
| 3 | 81 | $Z^{81}/3$ |
| 4 | 121 | zero |
| 5 | 243 | $Z^{243}$ |

For $X'$ insert $Y_1,X_1,Y_2,X_2,Y_3,X_3$ in order. The bound $o(Y_1)\ge5s/3$ from the positive S step cuts the first row after power ten. The final term uses only the negative leading coefficient of $X_3$. For $Y'$ only indices 0 and 2 contribute, on $X,X_1$ respectively, through powers 12 and 36. The older even inputs cost at least $28s$. The first later indices of each parity are excluded by $L_4=189$, $L_6=729$, $L_7=1701$, $L_8=2187$ and scaling $L_{k+6}=81L_k$. Direct and initial terms are later since $j\ge5$, with $L_{2j-2}/s\ge27$. The zero-base direct monomial also costs more. The widest unshifted input requested is the $Y^2$ term, needing $Y$ through $14s$.

Multiply the sums by nine and work modulo 27. The code checks division by nine coefficientwise, then compares the entire overlap with both narrower positive units. For the step after that use (A) again with scale $r=3s$, $C_{3h}=-1$. Build the odd unit through $6r$ and take a single dot product for the coefficient of its square there. The even unit at that degree is $b_h$. For $h=2,3,4$ this value was also obtained by direct integer ghosts.

## Arithmetic bounds and reproducibility

[The integer driver's compression analysis](../two-run-excess/replay.md#compression-bounds-and-the-wide-run) applies with the following changes to scratch builds only. The smaller build has cap $12\,754\,584<3^{15}$ and $12\,754\,585\cdot3^{60}<2^{119}$. The larger has cap $22\,320\,522<3^{16}$, so the large stored quotient is below $3^{16}$ and its binomial product below $3^{32}$. Both fit the designated slots. The product bound is $22\,320\,523\cdot3^{60}<2^{121}$. The age limit and hence the short-kernel bound are unchanged. The additional modular convolutions have at most $12s+1$ retained slots with modulus at most 27. The final dot products use signed 64-bit accumulators with fewer than $2(6r+1)$ terms of absolute value at most four. No floating-point arithmetic or probabilistic equality tests are involved.

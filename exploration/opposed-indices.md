# Every positive index occurs in the two-polynomial recurrence

[Derivation of the recurrence](opposed.md) · [Constructive checker](opposed_indices.py) · [Short witnesses](index_search.cpp) · [05.5 handoff](05-5.md)

**Paper result about a polynomial recurrence over $\mathbb F_3$.** The construction realizes every $j\ge1$ for both $f=1,2$. Its interpretation as an exact first order of a genuine Witt word still depends on the proposed comparison in [opposed.md](opposed.md). Milestone 05.4 proves that the open interval requires opposing contributions. It does not identify the next coefficient after they cancel.

## Why 4 and 5 were absent

The previous search stopped at 18 digits in the middle run. The new search found these shortest representatives. In each case insert the center $C$ into `12 0 C 0 21`. The outer runs make the two contributions oppose. The last two columns are predictions of the recurrence.

| $j$ | $f$ | Center $C$ | Length | Predicted $d/W$ | Predicted $d$ |
|---:|---:|---|---:|---:|---:|
| 4 | 1 | `12111212121111211222` | 20 | $2995/2592$ | 1,455,570 |
| 4 | 2 | `12121111222122112212` | 20 | $749/648$ | 1,456,056 |
| 5 | 1 | `121212111112121111112222` | 24 | $8989/7776$ | 13,105,962 |
| 5 | 2 | `121212121121121221121121` | 24 | $4495/3888$ | 13,107,420 |

Minimality here is a finite search result for the center length in the recurrence. The search takes the first digit $a=1$. Negating all digits negates $m_i$, preserves the homogeneous coefficients and the $T$ terms, and negates the $U$ terms. This does not change the selected $(f,j)$. If $m_i=0$ both choices of $h_i$ give the same update. These are the only reductions used.

## A linear description that also proves nonvanishing

Take a center of even length $2k$ in the notation of [the digit recurrence](opposed.md#computing-the-two-indices). The signs are $a,b_1,h_1,b_2,\ldots,h_{k-1},b_k$, $m_i=a-\sum_{t=1}^i b_t$ and $m_k=0$. Start with $E_1=V_0=0$. Define
$$
 X_i=E_i+T-m_i U,\qquad Y_i=V_{i-1}-aU.
$$
Direct substitution cancels the inhomogeneous terms. In the following update let $b=b_i$, $c=b_{i+1}$ and $h=h_i$.
$$
 Y_{i+1}=(1-abz)Y_i+hm_i z X_i,\qquad
 X_{i+1}=X_i-acY_{i+1}.
$$
Thus $M_i$ is the product of two matrices
$$
 M_i=
 \begin{pmatrix}1&-ac\\0&1\end{pmatrix}
 \begin{pmatrix}1&0\\hm_i z&1-abz\end{pmatrix}.
$$
Write $M=M_{k-1}\cdots M_1$. Reading out the first coordinate gives
$$
 E_k=(M_{11}-1)T-(m_1M_{11}+aM_{12})U.
$$
The subscripts on $M$ are one-based. This formula gives a short proof that $E_k$ cannot vanish for $k\ge2$. If both coefficients were zero, the first row of $M$ would be constant. Undo the final left shear. The new first row has degree at most $k-2$ since it is the first row before the entire last step. Subtracting the old constant row shows that the second row has degree at most $k-2$ too, since $ab_k$ is a unit. But $\det M=\prod_{i<k}(1-a b_i z)$ has degree $k-1$.

## Constructing an arbitrary index

For the rest of the argument take $a=b_1=1$ and start the center with `11`. The current state $(m_i,b_i)$ is $(0,1)$. Append pairs $h_i b_{i+1}$. A block returning the state to $(0,1)$ can be repeated or concatenated. In particular its center remains cancelled. The readout is $E_k=(M_{11}-1)T-M_{12}U$.

Three blocks suffice to start the construction. The table gives the coefficient of $z$ in the transfer of each block. The constant matrix is $I$ in each case, as one can check by multiplying the displayed step matrices.

| Block in reading order | Linear coefficient |
|---|---|
| `111111` | $H=\left(\begin{smallmatrix}1&0\\0&-1\end{smallmatrix}\right)$ |
| `111121` | $K=\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)$ |
| `1111111211` | $J=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ |

Here $H$ is a matrix, unrelated to the run factor. For example the shorter block `1211` contributes $J-H$, so prefixing it with the first block produces $J$.

**Induction.** Construct a returning block with transfer $I+z^j L$ modulo $z^{j+1}$ for each $L\in\{H,K,J\}$. For $j>1$ take $s=\lfloor j/2\rfloor$, $t=j-s$. Use the two shorter blocks for $A,B$ specified by
$$
 [K,J]=H,\qquad [H,J]=K,\qquad [H,K]=J,
 \qquad [A,B]=AB-BA
$$
in characteristic three. If their transfers are $P=I+z^sA+\cdots$ and $Q=I+z^tB+\cdots$, then
$$
 PQP^{-1}Q^{-1}-I=(PQ-QP)P^{-1}Q^{-1}
 \equiv z^{s+t}[A,B]\pmod {z^{s+t+1}}.
$$
Every inverse needed here can be produced by finitely many copies of a forward block. In the truncated polynomial ring, $P^{3^n}=I+(P-I)^{3^n}=I$ when $s3^n>j$. Thus $P^{3^n-1}$ supplies the inverse, and likewise for $Q$. This uses only the binomial theorem for $I$ and a single matrix. With column vectors the reading order is copies for the inverse of $Q$, copies for the inverse of $P$, then the block for $Q$, then the block for $P$. The result closes the induction.

**Readout.** Taking $L=K$ yields $E_k=z^j U$ through degree $j$. Taking $L=H$ yields $E_k=z^j T$ through the same degree. Both lower coefficients vanish in all smaller degrees, so both families occur at every positive index.

Consequently, if the proposed word comparison is proved, the set of ratios $d/W$ strictly between $9/8$ and $7/6$ will be exactly
$$
 \left\{\frac{37}{32}-\frac{1}{16 f\,3^j}:j\ge1,\ f\in\{1,2\}\right\}.
$$
The upper inclusion needs the opposed-word calculation. For the reverse inclusion use the returning blocks above, flanked by `12` and `21` with one zero on either side of the center.

## Checks and limits

~~~sh
python3 exploration/opposed_indices.py --limit 20
g++ -std=c++17 -O3 -Wall -Wextra exploration/index_search.cpp -o /tmp/index_search
/tmp/index_search 16
~~~

The Python check validates all three transfers at every index through 20 and independently checks the full two-polynomial recurrence on the constructed centers through index 5. It also runs the four short examples. The C++ search packs the two coefficients at each exponent in separate bit positions and enumerates reduced centers through 32 digits. Its limit of 16 pairs keeps all required degrees within the 32 positions. Both tests concern the index calculation. They do not evaluate millions of Witt coefficients or constitute a Lean proof.

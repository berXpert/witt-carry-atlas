# Linear positive rotations at all-ones anchors

[Controls](rotation.py) · [K9 parity obstruction](../k9/rotation.md) ·
[Cycle 40 power identity](../../mid40/README.md#a-nilpotent-first-coefficient)

Work with the K4 ratio through degree m. Hold the constant-zero
fiber pointwise and vary the fiber of constant $b=\pm1$. For
$t=3^r$ and $i=(3t-1)/2<m$ one can rotate at anchor i with at
most $24m$ positive pairs. The length is independent of the
parameter. This removes the iterated-logarithm loss for these
anchors alone.

Take two words in application order with common first three pairs
$$
 (b,b),\quad(-b,b),\quad(b,-b).
$$
Finish U with $(-b,-b)$ and V with $(-b,b)$. Both preserve
constants. A step p,q with incoming constant c acts by
$$
 \begin{pmatrix}
 1&p\\ -q(c+p)v&1+(p-pq(c+p))v
 \end{pmatrix}.
$$
On the held fiber the final $c+p$ vanishes, giving identical
matrices G for U and V. All block matrices are I modulo v.
On the active fiber multiplication gives
$$
 U=I+vE+v^2\begin{pmatrix}2&b\\-b&2\end{pmatrix}+O(v^3),
 \qquad V=I+vS+O(v^2),
$$
where E is the upper matrix unit and S exchanges coordinates.
The trace pairing of the first two coefficients of U is $-b$.
Thus by cycle 40, $U^t=I+(-b)^r v^i E+O(v^{i+1})$.

Let N be the least power of three exceeding m. Apply
$V^h,U^t,V^{2N-t-h}$ in that order for $0\le h<N$.
The exponents are nonnegative and the held action is
$G^{2N}=I$ through m. On the active fiber compare h and k.
For $j=3^{\nu_3(h-k)}$ the first variation of $V^{h-k}$ is a
unit times $v^j S$, since $S^j=S$. Moving that factor past
$U^t$ gives first difference at $i+j$ along $[S,E]$ up to a
unit. The common factors on either side reduce to I modulo v.
The projective difference there is nonzero because
$(1,-b)[S,E](b,1)^T=-2b$. This proves the exact first
difference whenever visible, and equality through m otherwise.
In particular the parameters prescribe all trits at slots
$i+3^a\le m$ by successive choice of their ternary digits.
There are $8N\le24m$ pairs. Padding contributes an active
baseline independent of h, so this statement concerns
differences between controls.

# C14.165 · Corrected pairs and the scalar tail bound

Astra Lean · Cycle 22, task 4 · `codex/lean-14-tail22` · base `b26ef9ed8012ea1964fbdef601babbfbf11aa1c9`

## Two pairs

[Tail.lean](Tail.lean) checks the algebra proposed in §§1 and 4 of the
28 December density handoff. In the alternating matrix
$$
\begin{pmatrix}
0&a&x&y\\
-a&0&z&w\\
-x&-z&0&b\\
-y&-w&-b&0
\end{pmatrix}
$$
the two diagonal pairs succeed separately when $a,b\ne0$.
`Chapter14.Tail.pair_test` evaluates the first-row determinant expansion
over all six entries in $\mathbf F_3$. The determinant is nonzero iff
$ab\ne xw-yz$. For $a=b=1$, `failures` counts 24 failures among all
81 cross blocks. This enumeration gives no arithmetic frequency.

`controls` checks both [C14.114 rectangles](../rank10/replay.txt).
The pair order here is $(47,59,61,71)$. The function `rectangle` swaps
the middle two coordinates back to archive order and drops the last
column. Both mixed pairs have nonzero entries in each control.

| Index | $(a,b,x,y,z,w)$ | Joint determinant |
|---|---|---|
| 13361113988104642 | $(1,2,2,0,1,1)$ | zero |
| 2060468364675442 | $(1,1,0,0,2,1)$ | nonzero |

The first completion disproves composition. The literals were copied
from the archive. Identifying a skew completion with an arithmetic
matrix still requires the local comparison and coordinate conventions.

For any invertible old block $D$, write the kernel equations as
$Dx=Ny$ and $Fx=Ey$, where $N=-C$ and $F=C^t$.
`corrected_step` proves triviality of this joint kernel iff
$F(D^{-1}(Ny))=Ey$ forces $y=0$. It needs only both inverse identities
and preservation of zero by $D,N$. For linear maps the latter test is
exactly trivial kernel of $E+C^tD^{-1}C$. Applying this after splitting
off a fixed radical requires the proposed rows to annihilate that radical.

## Tail cost

For order $m$ and nullity $d$, assume $m\equiv d\pmod2$ as supplied
by even alternating rank. With
$Z=(3^d-1)/2+3(m\bmod 2)$, `scalar` proves
$\min(4,Z)=4\mathbf1_{d>0}$ for all such naturals.
`sample` sums the resulting inequality over any finite list satisfying
parity. For a nonempty list, division by four times its size gives the
success fraction at least $1-\overline Z/4$. No estimate of the mean,
distribution theorem or unbounded family follows from this calculation.

## The 26-coordinate certificate

[Extended.lean](Extended.lean) checks the [C14.158](../rank21/README.md)
example at index 74184. The added prime and root pairs are $(3877,456)$
and $(18301,3230)$. `blocks` identifies the leading 24 coordinates
entrywise with [C14.161](../formal21/README.md) and checks dimensions.
Using its inverse, `elimination26` verifies cancellation of the lower
left block and the change in the last two coordinates
$$
\begin{pmatrix}0&2\\1&0\end{pmatrix}
\longmapsto
\begin{pmatrix}0&1\\2&0\end{pmatrix}.
$$
`final_inverse` checks the residual inverse against the last corner of
the supplied full inverse. `two_sided26` certifies rank 26 by checking
both full products. Extraction, root labels, the 28-prime support,
omissions, Selmer comparison and sections remain external.

## Replay

From the repository root with PARI/GP 2.19.1, Python 3 and Lean 4.30.0 run

```sh
sh research/chapter14/formal22/check.sh /tmp/witt14gp/gp
sh research/chapter14/formal22/check.sh --lean
```

The first command checks the retention and C14.158 transcripts plus
[the two new arrays](replay.txt), then regenerates [Data22.lean](Data22.lean)
and compares bytes. Both commands compile the previous Lean certificates
from their committed literals and the two proofs here with warnings as errors.
The second command skips GP and Python. Axiom reports use at most
`propext` and `Quot.sound`.

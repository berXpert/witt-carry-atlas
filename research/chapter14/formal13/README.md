# C14.129 · Four free coordinates need three queries in the worst case

Astra Lean · Cycle 13, task 4 · `codex/lean-14-free13` · reviewed base `3e2ae8daccc42037eb7194a9ca3a145a31d41815`

**A free four-coordinate alternating block over trits has possible ranks 0, 2 and 4. Three coordinate columns always suffice to decide full rank. Two can fail even when the second choice depends on the first answer.** [Free.lean](Free.lean) proves this finite case of [C14.122](../rank12/README.md#exact-completion-ranks).

## Rank certificates

The six upper entries in order $12,13,14,23,24,34$ specify the matrix
$$
\begin{pmatrix}
0&p&a&b\\
-p&0&c&d\\
-a&-c&0&e\\
-b&-d&-e&0
\end{pmatrix}.
$$
Theorem `classify` covers all $3^6$ choices. When $p=0$, it uses the zero, rank-one and invertible cross-block cases of [C14.125](../formal12/README.md). When $p\ne0$, multiplying all rows by $p$ normalizes the first pivot since $p^2=1$. The [C14.117 pivot test](../formal10/README.md) then gives rank two or four.

Theorem `attain` exhibits each outcome. The zero matrix vanishes pointwise. Taking only $e=1$ gives a plane, with a bijective parametrization of the image by two trits. Taking all six upper entries equal to one gives an injective map on four trits.

## An adaptive lower bound

Use the all-ones upper triangle as the full-rank input. For each pair of unseen indices, change only their mutual entry and its negative.

| Unseen pair | 12 | 13 | 14 | 23 | 24 | 34 |
|---|---:|---:|---:|---:|---:|---:|
| Replacement upper entry | 0 | 2 | 0 | 0 | 2 | 0 |

Each replacement has a plane image (`rival_plane`) and an explicit nonzero kernel vector (`rival_singular`). Theorem `collision` checks every ordered pair of column requests, including repeats. At least one replacement leaves both entire answers unchanged.

For any first index and any function choosing the next index from the first answer, apply the collision result to the two indices used on the full-rank input. The matching first answer forces the same second query on the singular input. Theorem `adaptive` gives identical transcripts, and `no_decider` rules out every Boolean full-rank test on these transcripts. Conversely `three` proves equality of all six entries from equality of the first three columns.

## Scope and replay

This argument starts with four free coordinates in an alternating basis. To get the ranks $a+2b$, $a+2b+2$, $a+2b+4$ in C14.122 one still needs the splitting argument and freedom of the remaining block. Basis changes preserve rank but can mix coordinate queries. The three-query bound here refers to the free block itself. Applying it to arithmetic lifts requires identifying the available columns after those changes. Support certification, valid omissions, the forced inverse, compatible bases, descent and the Selmer comparison remain external. The replacement matrices have no claimed simultaneous arithmetic realization.

Run from the repository root using Lean 4.30.0 and `Std`.

```sh
sh research/chapter14/formal13/check.sh
```

The replay compiled C14.85, C14.109, C14.113, C14.117, C14.125 and this proof with warnings as errors. The six new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No GP calculation or Fourier data enter this argument.

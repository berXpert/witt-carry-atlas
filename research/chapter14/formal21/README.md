# C14.161 · Schur elimination for the marked retained matrix

Astra Lean · Cycle 21, task 4 · `codex/lean-14-schur21` · base `5f12b497c4a7db5c148da70af56e881791fc84f1`

For the supplied [C14.150](../rank19/README.md#a-marked-replacement)
retained matrix $M$, Lean verifies a two-sided inverse $W$ of size 24.
Its lower-right block is exactly the [C14.157](../formal20/README.md)
inverse, in the same coordinates.

## Certificate

Write $M=\left(\begin{smallmatrix}U&B\\C&D\end{smallmatrix}\right)$
with the first four coordinates ordered as $11,23,397,347$.
[Schur.lean](Schur.lean) imports the C14.157 proof. The theorems in
`Chapter14.Retained` check the following on the [literals](Data21.lean).

* `dimensions` checks shapes and entries in $\{0,1,2\}$, so all dot
  products and subtractions use the full lists. Products reduce sums
  modulo three. Adding three before subtraction avoids natural-number
  truncation.
* `forced_inverse` identifies the top-left block with the independently
  supplied $U$ and verifies $UV=VU=I_4$ for the proposed pivot inverse.
* `elimination` computes $F=CV$, verifies $FU=C$ and checks that
  $D-FB$ equals the C14.157 matrix $S$. Subtracting $F$ times the
  upper rows from the lower rows therefore leaves $[0\ S]$.
* `corner` identifies the bottom-right block of $W$ with the previous
  inverse. `residual_inverse` rewrites both residual products and applies
  `Chapter14.Marked.left` and `Chapter14.Marked.right`.
* `left24` and `right24` verify $WM=MW=I_{24}$ directly.
  `connected` packages the full inverse together with its corner and
  both residual identities. The certificate gives rank 24 over
  $\mathbf F_3$ without any rank or parity assumption. The Lean
  statements use list products and identities for these fixed sizes.

## Replay

Run from the repository root with PARI/GP 2.19.1, Python 3 and Lean 4.30.0.

```sh
sh research/chapter14/formal21/check.sh /tmp/witt14gp/gp
sh research/chapter14/formal21/check.sh --lean
```

The first command [extends the C14.157 extraction](extract.gp), including
the scan through one million and the fixed high-mark witnesses. It checks
the prior transcripts and [four additional arrays](replay.txt), then
regenerates both Lean data files for byte comparisons. [generate.py](generate.py)
copies entries without doing modular arithmetic. Both commands compile
C14.157 and this proof with warnings as errors. The second skips GP and
Python. Axiom reports use at most `propext`.

## Arithmetic boundary

GP supplies $U$ at the fixed base and $M$ at the marked CRT representative
`smin`. The association of the arrays to local lifts and Tate labels,
their persistence along the CRT progression, and the prime and support
checks remain external. At index 164771, C14.150 supplies the two
distinct omitted primes on the 26-prime support.
[C14.114](../rank10/README.md#which-omissions-work) then gives full
obstruction rank 24. The [C14.71 comparison](../../signed/retention/README.md#parameters-and-the-rank-test)
and sections yield 3-Selmer dimension and rational rank two.
This single certificate leaves the unbounded claim C14.70 open.

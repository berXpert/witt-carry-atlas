# C14.153 · The final-row test on nineteen supplied coordinates

Astra Lean · Cycle 19, task 4 · `codex/lean-14-row19` · reviewed base `7cdce93296cfdcdda6d155769062822e25d3fe10`

**The final row at 228049 separates the leading kernel. The original and rejected rows both kill it.** [Pairing.lean](Pairing.lean) verifies the kernel, the shared zeros, all three pairings and the numerical rank implication on [supplied entries](Entries.lean).

## Kernel and row tests

Use the GP basis and ordering of [C14.146](../rank18/README.md#prescribed-block). For the leading $19\times19$ Schur block $C$, the proposed right-kernel vector is
$$
z=(2,1,2,2,2,0,0,0,2,1,1,0,0,1,2,2,1,2,1)^t.
$$
Theorem `witness` checks all nineteen equations $Cz=0$ and the last coordinate certifies $z\ne0$. Theorem `kernel` uses the first eighteen equations to prove $Cx=0\Rightarrow x=x_{19}z$ in one-based notation. Thus uniqueness up to scaling does not require a GP rank assertion.

For any trit row $v$, `criterion` proves
$$
(\forall x,\ Cx=0\ \land\ vx=0\Rightarrow x=0)\quad\Longleftrightarrow\quad vz\ne0.
$$
This tests independence of the first nineteen columns of the enlarged block, without reading its twentieth column. Theorems `shared`, `pairings` and `decisions` check the supplied cases.

| Final prime | Root | First eight entries | $vz$ | First nineteen columns independent |
|---:|---:|---|---:|---|
| 195997 | 63473 | All zero | 0 | No |
| 226871 | 18857 | All zero | 0 | No |
| 228049 | 83127 | All zero | 2 | Yes |

The second row is a prescribed candidate. No exact-support assertion is made for it.

## What the rank change needs

The numerical theorem `rank` takes the following ordinary linear algebra implications as explicit hypotheses for the enlarged rank $s$.

* $18\le s\le20$. Rank-nullity on the proved one-dimensional kernel gives rank eighteen for $C$, a submatrix of the enlargement.
* Independence of the first nineteen columns gives $s\ge19$. Dependence gives $s<20$ since one remaining column adds at most one rank.
* $s$ is even. This uses alternation in compatible dual bases and rank preservation under row and column scaling. It is essential to exclude nineteen.

With these inputs Lean proves $s=18$ for pairing zero and $s=20$ otherwise. The conversion of the GP block to this arithmetic setting remains external. In particular the forced block contributes four more ranks only after Schur elimination, and the support, omissions, section bounds and Selmer comparison are separate [arithmetic arguments](../rank18/README.md#exact-support). A prescribed final row does not certify the two residual quotients.

## Reproduction

Run from the repository root with PARI/GP 2.19.1 (512 MB stack), Python 3.9.6 and Lean 4.30.0.

```sh
sh research/chapter14/formal19/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed. [extract.gp](extract.gp) replays both C14.146 supports and all three trials, checks the leading eighteen-coordinate inverse separately and appends the [leading matrix](replay.txt). [generate.py](generate.py) converts each matrix trit 2 to subtraction and emits the vector and rows in transcript order. The pairings are recomputed in Lean. Extraction, translation, descent and primality certificates are outside Lean.

The full replay matched the archived transcripts and generated source. Use `--lean` to check just the supplied entries and proof. Both Lean files passed with warnings as errors. The seven axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. No discovery scan or Fourier data enter the test.

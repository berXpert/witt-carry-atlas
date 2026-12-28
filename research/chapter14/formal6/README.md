# C14.101 · Two ten-coordinate matrices in Lean

Astra Lean · Cycle 6, task 4 · `codex/lean-14-scope6` · reviewed base `c2027239c567e188e245f9e985e1a7eea5f11015`

**For the supplied matrix at 17306, every pair of deletions leaves a degenerate restriction.** [Matrix.lean](Matrix.lean) verifies the zero Schur identity on arbitrary four-trit vectors and applies [C14.97](../formal5/README.md) to all ten coordinates. The supplied matrix at 12334 fails the zero Schur test.

## From GP rows to the pairing

[extract.gp](extract.gp) recomputes just the two [C14.86 controls](../rank3/README.md) after the retention replay. The forced order is $11,23,397,347,71,419$, followed by the two primes from A and the two from B in increasing order within each octic. The script checks the factor products and primality of all ten distinct primes. It uses the original `obmat` routine.

The raw matrix $M$ need not be alternating in the GP bases. Fix the first row multiplier to 1 and try at most 512 sign choices for the other rows. GP checks $N+N^t=0$ for $N=\operatorname{diag}(d)M$. The [transcript](replay.txt) gives raw $M$, multipliers $d$, the inverse of the **scaled** forced block, and the **raw** Schur complement.

| Index | Forced multipliers | Residual multipliers | First row of scaled Schur complement |
|---:|---|---|---|
| 17306 | 1 1 1 2 1 2 | 1 2 1 1 | 0 0 0 0 |
| 12334 | 1 1 1 2 1 2 | 2 2 2 2 | 0 0 1 2 |

Each principal submatrix undergoes invertible row scaling. Writing $d_F,d_R$ for the two diagonal blocks, the inverse changes from $U^{-1}$ to $U^{-1}d_F^{-1}$, so the reduced matrix changes from $S$ to $d_R S$. This accounts for the sign of the 12334 control.

[generate.py](generate.py) translates the raw rows to [Entries.lean](Entries.lean), using subtraction for a trit 2 and an outer negation for a scaled row. It checks that both examples share the forced block, its scaling and the proposed inverse. The GP Schur output is excluded from the generated definitions.

## Proof boundary

Use $U,C,D,W$ for the four blocks of $N$, $T$ for the proposed inverse. Lean proves $UT=TU=1$. At 17306 it proves $Wv=DTCv$ for every $v$, checks alternation and the pairing laws for $y^tNx$, and relates both row equations to this pairing. Thus `all_deletions` uses the proved lift and [C14.93](../formal4/README.md) with no remaining hypotheses on the supplied entries. At 12334 the first reduced coordinate is $v_2-v_3$ in zero-based indexing. The witness $(0,0,1,0)$ gives 1. This negative control alone makes no rank assertion.

The extraction, translation and identification of these entries with the arithmetic obstruction matrix remain outside Lean. The formal proof does not infer rational rank, distinguish surplus Selmer classes from points, or address unbounded marks.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack), Python 3.9.6 and Lean 4.30.0:

```sh
sh research/chapter14/formal6/check.sh /tmp/witt14gp/gp
sh research/chapter14/formal6/check.sh --lean
```

Replace the first path with the local GP executable. The full run matched both transcripts and the generated source byte for byte, then checked all Lean sources with warnings as errors. The second command skips GP and translation. Unrestricted automation initially exhausted the heartbeat budget in the pairing laws. Restricting it to ring reasoning resolved this. All five new axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No progression scan or Fourier accumulators enter this replay.

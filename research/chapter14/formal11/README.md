# C14.121 · Rounding the rank after one missing column

Astra Lean · Cycle 11, task 4 · `codex/lean-14-round11` · reviewed base `b469aa82e21e9f538d00d477becc26eb09d91b5b`

[Round.lean](Round.lean) proves the one-column bounds and the even-rank rounding step of [C14.114](../rank10/README.md#rectangular-rule) separately. It verifies both four-by-three examples from the [mixed-support transcript](../rank10/replay.txt) without using their GP ranks as premises.

## Two independent steps

For a trit-linear map, rank $t$ means that its image has $3^t$ elements. The Lean predicate `Rank` asks for a duplicate-free list of exactly that length, with every output listed and each listed value attained. The proof works with image sizes directly.

1. **One additional column.** Let $T$ be the rectangle, and $S(x,k)=Tx+kv$ its completion. The old image occurs at $k=0$. The new image lies in the union of three translates of the old image, even if these overlap. The theorem `one_column` proves $3^t\le3^s\le3\cdot3^t$, hence $t\le s\le t+1$. Only the identity translation at zero is required. A zero map extended by one nonzero column gives ranks zero and one, showing that parity is an extra input.
2. **Even completion.** The theorem `round_even` uses just this interval and $s\bmod2=0$ to give $s=t+(t\bmod2)$. For $n$ residual primes, `predict` combines this with the supplied elimination and Selmer comparisons $u=4+s$ and $d+u=4+n$. It gives the full obstruction rank $u=4+t+(t\bmod2)$ and $d+t+(t\bmod2)=n$. The latter avoids truncated subtraction.

## Mixed controls

Both use retained row order $(47,61,59,71)$ and columns $(47,61,59)$. The two rows below have six residual primes, three from each octic.

| Progression index | Distinct outputs | Rectangular rank $t$ | Even completion $s$ | Full rank $u$ | Selmer dimension $d$ |
|---:|---:|---:|---:|---:|---:|
| 13361113988104642 | 9 | 2 | 2 | 6 | 4 |
| 2060468364675442 | 27 | 3 | 4 | 8 | 2 |

For the singular example the output at $(a,b,c)$ equals the output at $(a-c,b-c,0)$. Lean checks that the latter nine values are distinct. For the successful example Lean checks all 27 outputs are distinct. The theorems `singular` and `successful` then give the last three columns for **any** fourth column satisfying the completion rank and parity hypotheses.

## External calculations and replay

GP supplies the transcribed entries. Its computation of the forced block, all four full ranks, the two six-by-five ranks and the deletion tests remains external. For the Lean implications supply the completion's image-size certificate at some rank $s$, its evenness from alternation in compatible bases, the valid omission and Schur rank equation, and the C14.71 dimension comparison. The proof requires no numerical value of $s$ as an input. A singular completion alone cannot distinguish extra points from extra Selmer classes.

From the repository root with PARI/GP 2.19.1 (512 MB stack) and Lean 4.30.0 run

```sh
sh research/chapter14/formal11/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed, or use `--lean` for the standalone proof. The full replay matched the four mixed supports and 50 opposite-side deletion checks. Lean passed with warnings as errors. The seven axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. No Fourier data enter this replay.

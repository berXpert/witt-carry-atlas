# C14.105 · A successful deletion at 12334

Astra Lean · Cycle 7, task 4 · `codex/lean-14-scope7` · reviewed base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`

**The scaled 12334 Schur complement has rank two. Deleting the second residual prime of each octic leaves an invertible eight-coordinate principal minor.** [Positive.lean](Positive.lean) gives its two-sided inverse on arbitrary trit vectors and a conditional application of [C14.85](../formal2/README.md).

## From the supplied rows to a basis

Use [the generated blocks](../formal6/Entries.lean) and [row scaling of C14.101](../formal6/README.md). Write $T=U^{-1}$ for the common forced inverse checked there. For $v=(a_1,a_2,b_1,b_2)$ in residual order $A_1,A_2,B_1,B_2$, the theorem `formula` gives

$$
(W-DTC)v=(p,p,q,-q),\qquad p=b_1-b_2,\qquad q=-a_1-a_2.
$$

The image has basis $(1,1,0,0)$ and $(0,0,1,-1)$. In Lean, `rank_two` certifies this by injectivity of the coefficient map and equality of its image with the reduced image. Every pair $(p,q)$ is attained at $(-q,0,p,0)$. This is an explicit basis certificate using Lean's standard library.

## The eight-coordinate inverse

Delete $A_2,B_2$, retaining the forced six and $A_1,B_1$. Write $E(a,b)=(a,0,b,0)$ and $P(v)=(v_0,v_2)$ in zero-based indices. Then `reduced_pair` proves $P(W-DTC)E(a,b)=(b,-a)$. To solve the retained system with target $(z,w)$, put

$$
(h,k)=w-PDTz,\qquad (a,b)=(-k,h),\qquad u=T(z-CE(a,b)).
$$

Theorems `left` and `right` check both compositions with the actual minor, returning the six forced entries $u$ and the two retained entries $(a,b)$. This is the same omission as in the [C14.86 GP test](../rank3/frozen.gp).

## How the minor feeds C14.85

The certified minor is injective. Invertible row scaling preserves its rank, and a principal submatrix cannot have larger rank than the full matrix. The theorem `apply_dimension` takes this comparison as an explicit implication from injectivity to $8\le u$, where $u$ now denotes the full obstruction rank. With $g=10$ and $b=8$ the boundary $g=b+2$ is exact. Supply the section bound $2\le r$, Kummer bound $r\le s$ and [C14.71](../../signed/retention/README.md#parameters-and-the-rank-test) comparison $s+u=10$. C14.85 then gives rational rank $r=2$, Selmer dimension $s=2$ and $u=8$.

The extraction, translation, identification of the ten coordinates, rank comparison and arithmetic hypotheses remain external. No rank conclusion for 17306 follows from this minor.

## Replay

Run from the repository root with PARI/GP 2.19.1 (512 MB stack), Python 3.9.6 and Lean 4.30.0.

```sh
sh research/chapter14/formal7/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed. The full replay compares the retention and C14.101 transcripts, regenerates the supplied entries, and checks C14.85, C14.89, C14.93, C14.97, C14.101 and C14.105 with warnings as errors. Use `--lean` instead of a GP path to skip extraction and translation. No Fourier data or further progression search enter the replay.

The full run matched both transcripts and the generated source. All five new axiom reports used only `propext`, `Classical.choice` and `Quot.sound`.

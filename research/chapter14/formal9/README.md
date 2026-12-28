# C14.113 · The corrected entry under independent scalings

Astra Lean · Cycle 9, task 4 · `codex/lean-14-scale9` · reviewed base `7372effe6c87ccaac31746e43c591b24042dd3a3`

**In retained order $11,23,b,c$, scaling rows by $r$ and columns by $t$ multiplies the corrected entry by $r_4t_3$.** [Scaling.lean](Scaling.lean) proves that its nonvanishing survives every such change by units, and connects the [C14.106 test](../rank8/README.md) to the [C14.109 alternating minor](../formal8/README.md).

## Orientation and proof

Use one-based indices. With zero diagonal on the fixed block and $M_{12},M_{21}$ nonzero, the corrected entry in row $c$, column $b$ is
$$
z(M)=M_{43}-M_{23}M_{21}M_{41}-M_{13}M_{12}M_{42}.
$$
Each nonzero trit equals its own reciprocal. This explains the products in place of the two divisions. For $N=\operatorname{diag}(r)M\operatorname{diag}(t)$ the first correction term gains the factor $r_4t_3(r_2t_1)^2$ and the second gains $r_4t_3(r_1t_2)^2$. Both squares equal one.

1. `covariance` proves $z(N)=r_4t_3z(M)$ and `invariant` gives the nonzero equivalence. The polynomial identity needs only homogeneity under scalar multiplication and unit scalings. Its interpretation by pivot division requires the two nonzero pivots.
2. In the alternating normalization $M_{12}=1$, write $(a,b',g,d,e)$ for entries $13,14,23,24,34$. The theorem `sign` gives $z=-(e-ad+b'g)$. The minus sign arises because C14.109 uses the upper entry and C14.106 reads the lower one.
3. Each diagonal scaling is its own inverse over trits. Thus `injectivity` transfers injectivity in both directions. Applying C14.109, `bridge` proves that any independently scaled copy of the normalized alternating block is injective exactly when its corrected entry is nonzero. For an arbitrary matrix one must still establish this scaled alternating form.

## Two supplied controls

[entries.gp](entries.gp) recomputes the six-prime matrices for two archived $k=30$ indices, then keeps rows and columns $1,2,4,5$. The [transcript](replay.txt) lists all sixteen entries per minor. The Lean checks use the corresponding four coordinate expressions and prove their equality to scaled alternating blocks on arbitrary input vectors. Both examples use identity column scaling.

| $j$ | $(b,c)$ | Row multipliers | Raw $M_{43}$ | $(u,v)$ of C14.106 | $z$ | Minor |
|---:|---|---|---:|---|---:|---|
| 457 | 1787, 12373 | 1, 1, 2, 2 | 0 | 0, 1 | 1 | Injective |
| 3960 | 61, 1861 | 1, 1, 2, 1 | 2 | 2, 2 | 0 | Singular |

The extraction and transcription, descent, relation to the cubic residue, section bounds, and Selmer comparison remain external. A singular minor alone gives no rational rank conclusion. Neither example establishes existence at unbounded weight.

## Replay

From the repository root with PARI/GP 2.19.1 (512 MB stack) and Lean 4.30.0 run

```sh
sh research/chapter14/formal9/check.sh /tmp/witt14gp/gp
```

Replace the GP path as needed, or use `--lean` to skip GP. The retention and two-case transcripts matched, and C14.85, C14.109 and the new proof passed with warnings as errors. All five new axiom reports used only subsets of `propext`, `Classical.choice` and `Quot.sound`. The script uses the original descent routine and no Fourier data. It does not repeat the full C14.106 scan.

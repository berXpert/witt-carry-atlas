# Chapter 14 · Cycle 2, task 4 · The dimension threshold

Astra Lean · `codex/lean-14-scope2` · reviewed base `66c214da9de19b35d6b8de25944065587bdbbb7b`

[Dimension.lean](Dimension.lean) proves the [cycle 1 candidate](../formal1/README.md#one-candidate-lemma-for-the-rank-test) over natural numbers. Let $r$ be rational rank, $s$ the 3-Selmer dimension, $g$ the number of eligible primes, $u$ the obstruction matrix rank and $b$ the certified minor rank. The four **supplied** conditions are

$$
2\le r,\qquad r\le s,\qquad s+u=g,\qquad b\le u.
$$

Under these conditions, `Chapter14.gap` gives
$$
g=b+2+(s-2)+(u-b).
$$
Both differences are nonnegative even before truncation. Thus $g\le b+2$ forces $r=s=2$ and $u=b$ (`dimension`). In fact the joint conclusion is equivalent to $g=b+2$ (`boundary`). This equivalence concerns **all three equalities together**. Rank two alone need not force the other two.

| Numerical control | $g$ | $b$ | $u$ | $s$ | $r$ |
|---|---:|---:|---:|---:|---:|
| [C14.72](../../signed/retention/README.md#exact-fibres), three support sizes | 4, 6, 8 | 2, 4, 6 | 2, 4, 6 | 2 | 2 |
| One more prime beyond the four-prime block's threshold | 7 | 4 | 4 | 3 | 3 |

Lean checks each tuple against the inputs. More generally, `one_more` supplies $r=s=3$ and $u=b$ at $g=b+3$ for **every** natural $b$. This disproves a weaker numerical criterion even at even $b$. It makes no assertion that a fibre with those dimensions exists.

## Scope and replay

The [rank test](../../signed/retention/README.md#parameters-and-the-rank-test) still has to supply the specialization and Kummer bounds, the Selmer comparison, full support, and a valid matrix minor. The prime count $g$ differs in meaning from the full splitting weight. Neither analytic transfer nor unbounded successful specializations are part of this proof. C14.70 stays open.

Run from the repository root with Lean 4.30.0 and `Std` alone.

```sh
sh research/chapter14/formal2/check.sh
```

The replay passed with warnings as errors. The four axiom reports use only subsets of `propext`, `Classical.choice` and `Quot.sound`. The numerical counterexample uses no axioms. No GP, Fourier data or generated matrices are required.

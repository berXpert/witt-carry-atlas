# Family 389 transfer scout: involution-resolved rank

**Atlas pin:** `e11205190e3b1454f0d5f5bb19f906445ddb5986`. **External pin:** `a2bbc6fd79ca59f967fa6599169d1e688ca75185` (OpenAI Math, Family 389). Read-only research, January 1, 2027. No main, Lean, or other repository changes.

## 1. Evidence-backed transfer: the rank split has a symmetry type

[Paper VII.B, source §1, lines 135–181](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex#L135-L181) illustrates two matrices of equal rank whose involution-resolved kernel/cokernel traces differ. Its actual theorem (§1, lines 262 onward) is about limiting weighted measurements on marked arithmetic tensor curves. It requires specific tensor actions, section constructions, prime specializations, and regular limits. We do not have those objects in this finite ternary experiment and invoke none of that theorem. Instead use its simple linear-algebra lesson: compare ranks in the two eigenspaces on one fixed source.

The [Chapter 16 length-fifteen ledger](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter16/fifteen/ledger.txt) contains 1008 directly measured selected words. The [descendant transfer](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter16/descendants28/README.md) specifies the population and the formulas for all later descendants. On that population, form indicator matrices R (absolute order differs from its digitwise negative), N (normalized order differs), D=R−N and T=2N−R. Rows are prefixes of length k; columns are suffixes. Use field F3. Every indicator is invariant under reversal of **all** nonzero trits by exchanging 1 and 2. This says the maps intertwine the digit-negation involutions on the two sides. As 2 is invertible in F3, each map decomposes into even and odd blocks. Compare exact ranks (not traces reduced mod 3) separately; their sum is the original rank.

### Results at cut 10

Each pair is (even rank, odd rank).

| Length | R | N | D | T |
|---:|---|---|---|---|
| 15 | (8,5) | (8,5) | (2,0) | (8,5) |
| 17 | (10,6) | (9,6) | (3,0) | (11,6) |
| 19 | (10,6) | (9,6) | (3,0) | (11,6) |

The total ranks match [the existing Chapter 16 checks](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter16/descendants28/results.txt). New: in this population the signed advantage at 17 and 19 is carried entirely by the even sector. The odd parts of R, N and T are identical maps, not just equal ranks.

### Finite-seed proof for every generated length

Write the published factorization D=U⊗a−Σ Z_i⊗s_i, where U denotes the 184 unequal-depth seed words, four Z_i denote the normalized-gap seed subsets with four words each, a is the all-legal-suffix indicator, and s_i are the prescribed paths. For every word in U and each Z_i, negation of only its first ten trits stays inside that same set: 184+4×4 = 200 membership checks, no exceptions. In contrast each M_i (same-depth gap group, 159 words) has 99 partial-negation failures. Thus D is unchanged by negating only the prefix at cut 10 for every k≥0 two-digit descendant blocks. Since D is also globally invariant, its odd block vanishes for all k. For T=N−D the odd block is exactly that of N and R. This is a written conditional proof from the finite membership certificate and the already-published arithmetic factorization/coverage theorem. It is not a proof of the factorization itself, nor a universal statement on all word populations, nor a Lean-verified theorem.

The replay also checks both parity ranks and both joint row/column span ranks at all cuts at lengths 15,17,19; raw exact elimination provides an independent check of the sum of the parity ranks. We used a separate JS implementation for these counts and a Python implementation for the saved replay. The latter does not recompute original integral ghosts.

### Adversarial sample: new roots break the odd equality

The [expanded29 endpoint ledger](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter16/expanded29/endpoints.txt) contains one actual 4-word seed batch for each of the three added root classes A, B, C, and all 24 children. Verify the existing transfer on the 24 children, add each batch independently to the 1008 old parents, and compute length 17 cut 10.

| Added sample | R even/odd | N even/odd | D even/odd | T even/odd | D partial-prefix-sign failures |
|---|---|---|---|---|---:|
| A, equal depth | (11,7) | (10,7) | (3,0) | (12,7) | 0 |
| B, unequal below resonance | (11,7) | (9,6) | (4,1) | (12,7) | 8 |
| C, unequal above resonance | (11,7) | (9,6) | (4,1) | (12,7) | 8 |

All sample totals agree with the [published single-batch result](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter16/expanded29/README.md). The first-sample odd equality fails on classes B and C. Therefore the new identity cannot simply be generalized to arbitrary added roots. We have *not* replayed the expanded 320-parent census. Next: calculate phase profiles of the eight class unions in expanded29/check.py; determine if cancellation between classes restores odd equality in the full enlarged population and relate the answer to the partial-negation closure of the unequal-depth flag. A useful Lean target is generic decomposition under two involutions and conditional equality of odd blocks whenever D is prefix-even. The rank limit C16.55 remains open and this is a distinct flag comparison, not a proof of that limit.

## 2. Candidate transfer: exploit phase separation rather than reconstruct orientation

**Follow-up:** This candidate was subsequently tested; see [D13-result.md](D13-result.md) for the decisive negative result and certificate. The original proposed experiment below is retained as research history.

[Paper VII.B's same example](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.B/paper.tex#L135-L181) also suggests looking at phase-preserving kernels on a fixed source rather than arbitrary mixed maps. The [D13 direct measurements](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review13/README.md) already use seven invariant even linear forms plus the square of one odd form, b=(X659−X671)^2, to distinguish 1024 orbits without orientation marker or lookup. Direct seven outputs remain open there. [D13's counts](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/review13/expected.txt) report 1684 distinct pre-square signed codes: the b=0 classes contribute one each, b=1 two each. Hence there are exactly 364 classes with b=0 and 660 with b=1. Cardinality permits six even trits plus the same odd bit (729 per bin).

**Small decisive test:** from the already verified seven even forms, collect differences between distinct vectors whose b agrees, normalize each nonzero vector's first nonzero trit to 1, and mark that projective direction in F3^7. There are (3^7−1)/2=1093 possible directions. A rank-six linear reduction exists if and only if some direction is absent: choose its line as kernel. Otherwise this postprocessing class is impossible; do not claim a lower bound for new forms on raw X. The subsequent search would regenerate D11 rows and adapt D12's descending allocation with six even outputs, checking each b bin separately. D13's old certificate already distinguishes 1024 labels, so distinct codes within a bin are guaranteed. This is a falsifiable test not yet executed by this scout; the 1024 normalized D11 vectors are generated rather than supplied in the files read here. The seven-form direct problem remains open.

## 3. Additional reading guidance

- [Paper VII.A §1 Theorem (Sections at independent positions)](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/VII.A/paper.tex#L298-L375) constructs compatible quotient section spaces and coherent products at finite resolution. Atlas analogue: build block compression maps from the **common** source of all legal contexts before comparing cuts, rather than fitting separate quotients. For a finite multilinear tensor, the intrinsic kernel of a block is the intersection of contraction kernels over all complementary contexts. The cut rank is the resulting quotient dimension; for disjoint B,C the combined map annihilates K_B⊗V_C+V_B⊗K_C, hence factors through E_B⊗E_C. This standard finite-linear consequence is a design check to apply to Chapter 16 fixed witness/moving-length distinctions, not a new Atlas theorem. It does not establish the manuscript's geometric intersection rank law or exponential central rank. Test reuse of one contextual compression across all disjoint blocks rather than transferring separate fitted witnesses.
- [Paper XVIII §1, point and branches of the zero](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/XVIII/paper.tex#L190-L262) emphasizes that trajectories alone do not determine cohomological components; the construction uses a positive metric and orthogonal projections in complex vector spaces arising from elliptic curves. This is a useful warning for Ch18's orbit/contact distinctions, not a direct method over F3, where no comparable real positive-definite height has been built. [Paper XIV's regulator theorem](https://github.com/openai/math/blob/a2bbc6fd79ca/preprints/The-arithmetic-tensor-curve-December-30-2026/XIV/paper.tex#L243-L285) also needs weight −1 geometric coefficients, field covers and an elliptic calibration. The Atlas already develops residue pairing in its [D1 roadmap](https://github.com/berXpert/witt-carry-atlas/blob/e1120519/research/chapter18/duality/ROADMAP.md) and should not relabel that perfect pairing as a positive height or assume it is self-dual.
- No independent verification of the Family 389 headline statements was located. The finite parity experiment uses elementary linear algebra independently of their validity. No result about Chapter 20 dimension-one was inferred or tested, to avoid duplicating active work.

## Replay

Run `python3 replay.py > actual.json && diff -u expected.json actual.json`. Auxiliary input files `ledger.txt` and `endpoints.txt` are exact copies of pinned Atlas files linked above. The script checks the git blob hash of the first ledger and verifies the descendant controls. Alternatively from a checkout of the pinned Atlas commit run:

```sh
python3 /path/to/replay.py --ledger research/chapter16/fifteen/ledger.txt \
  --expanded research/chapter16/expanded29/endpoints.txt > actual.json
diff -u /path/to/expected.json actual.json
```

JSON rank arrays are in order R,N,D,T,column-union,row-union. No dependencies beyond Python 3.10+.

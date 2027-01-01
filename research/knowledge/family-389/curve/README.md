# Family 389 scout: graded root counts as a carry fingerprint

**Evidence:** finite exact computation, independently regenerated all 81 polynomials and independently verified using two different counting algorithms; no Lean theorem and no general injectivity statement.

## Origin and transfer

Read the pinned [Family 389 guide, Frobenius fixed points](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L187-L197), [intersection/spectrum reconstruction](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L492-L501), and [monodromy grades](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/guide.tex#L540-L573). The new paper's number-field geometry, cohomological form and analytic hypotheses are not assumed to apply here. The transferable measurement idea is to compare entire multiplicity layers, not merely distinct points or total multiplicities.

Atlas sources: [Chapter 15 carry conventions](https://github.com/berXpert/witt-carry-atlas/blob/ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb/research/chapter15/README.md#L18-L24), [three points](https://github.com/berXpert/witt-carry-atlas/blob/ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb/geometry/three-points.md#L35-L51). The 81 labels are integers 0–80 written as exactly four ternary trits, least significant first; 35 = 2201. Read coordinate 5 of the padded Witt ghost recurrence, shift t=1+s, and use reflection A(s)=G(s²). Every A has degree 242 and leading coefficient 2; G has degree 121.

For m≥1 and k≥1, let h(m,k) be the number of geometric roots of A in F_(3^m) with multiplicity at least k. A simple point-count is h(m,1); total multiplicity is sum_k h(m,k). The graded observation is the entire h(m,·) vector.

Because Q_m=s^(3^m)−s is squarefree (derivative −1), the degree of gcd(A,Q_m) counts distinct roots in F_(3^m). Divide A by that gcd, repeat, and read the degrees until zero. To avoid exponential polynomial sizes, compute s^(3^m) modulo A through iterated cubing. No enumeration of the enormous extension field is needed.

## Results

| Largest extension degree m | Point-count signatures | Weighted-count signatures | Graded multiplicity signatures |
|---:|---:|---:|---:|
| 1 | 2 | 19 | 31 |
| 3 | 8 | 40 | 50 |
| 6 | 31 | 65 | 70 |
| 12 | 55 | 77 | 78 |
| 18 | 66 | 79 | 80 |
| 19 | 67 | 80 | 81 |

Labels 38 and 44 have identical distinct-root and weighted counts throughout m≤19: three roots and total multiplicity 36. Their three multiplicities already differ over F3: 10,13,13 vs 12,12,12. The graded observation separates them.

**Minimum observation schedule:** for the 81 labels, allowing a subset of degrees 1–19 and reading the complete graded vector for each, exactly six field readings are necessary and sufficient. The three optima are {5,10,13,16,18,19}, {10,11,13,16,18,19}, and {10,13,15,16,18,19}. For the 3,240 pairs, each pair must be separated by a chosen degree. Remove supersets of separation masks; the seven minimal masks are {10}, {13}, {18}, {19}, {5,11,15}, {7,14,16}, {4,8,12,16}. Four singleton constraints force four measurements, another disjoint set forces a fifth, and the last two require at least one further measurement. Choosing 16 hits both, and choosing any of 5,11,15 hits their disjoint set. This is an exact minimum within the stated finite experiment; not a six-trit code, not a cost comparison with Chapter 15's trit readings, and not an all-width theorem.

## Replay

Run from this directory:
- `node frobenius-layers.mjs > spectra.json` — Node 18+, no dependencies; independently regenerates all 81 carry polynomials via integral ghosts and computes all graded signatures with GCD layers, asserting the entire count table.
- `python3 verify_minimum.py` — standard library; checks all 3,240 pair masks and the unique three optimal schedules.
- Optionally from the sibling independent directory, `python3 factor_control.py` — SymPy 1.14; computes the same signatures with a separate factorization method in z. The coefficient strings in centered-polys.json are the previously generated 81 G(z) values; compared byte-for-byte with the independent generator.

## Next question

Are graded layer counts sufficient for wider words? They are not injective on arbitrary monic polynomials: distinct irreducibles of the same degree have identical aggregate field-count layers. Prove or refute injectivity on each fixed-width Atlas carry family using fresh holdouts and exact arithmetic. If collisions occur, compare the identities of individual irreducible factors or higher-order local jets. Do not use this finite result as a dimension-one proof or as a predictor across zero-padding (the earlier static tags failed fresh holdout).

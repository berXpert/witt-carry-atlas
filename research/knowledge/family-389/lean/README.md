# Family 389 scout: Frobenius on finite-field carry jets

**Status:** Mathematical derivation and 576 exact finite matrix controls. No Lean build, no new formal theorem, no change to Witt Carry Atlas. No claim that Family 389 itself has been independently verified or that this proves a Witt-word recurrence or the Hahn degree-123 branch.

## Source links and transfer boundary

OpenAI Math pinned commit [a2bbc6fd79ca59f967fa6599169d1e688ca75185](https://github.com/openai/math/tree/a2bbc6fd79ca59f967fa6599169d1e688ca75185).

- [Family 389 reading guide](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md) and [scope](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/docs/389.md).
- **Portable proof technique:** [Jordan/Filtration.lean lines 18–51](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Jordan/Filtration.lean#L18-L51), [existence lines 109–122](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Jordan/Filtration.lean#L109-L122), [uniqueness lines 163–199](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Jordan/Filtration.lean#L163-L199), [semiconjugacy, equivalence and scaling invariance lines 206–233](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Jordan/Filtration.lean#L206-L233). These generic lemmas assume an arbitrary field, NOT characteristic zero, and use powers of a nilpotent linear map, images and kernels.
- **Hypothesis mismatch:** [actual WeightMonodromy comparator](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/WeightMonodromy.lean#L541-L571) and [solution](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/WeightMonodromy.lean#L571-L628) concern geometric Galois representations over number fields, with purity/semisimplicity assumptions. [Worker proof assembly](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WeightMonodromy/Main.lean#L23-L31) separates prerequisites. [WD/Fss](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WD/Fss.lean#L19-L24), [WD/MapFiltration](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WD/MapFiltration.lean#L22-L46) and [GradeTransport](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/WeightMonodromy/GradeTransport.lean#L17-L22) explicitly assume characteristic zero. These are not direct finite-field theorems.
- [Actual GaloisReciprocity comparator](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/ComparatorChallenges/GaloisReciprocity.lean#L1144-L1176) and [actual proof assembly](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/NumberTheory/Langlands/Challenges/GaloisReciprocity.lean#L463-L494) are useful interface patterns separating existence both ways, uniqueness, and local compatibility from the abstract correspondence, not proofs of carry dynamics.

Atlas baseline [e11205190e3b1454f0d5f5bb19f906445ddb5986](https://github.com/berXpert/witt-carry-atlas/tree/e11205190e3b1454f0d5f5bb19f906445ddb5986). Targets: [Chapter 18 D1 Cartier pairing](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter18/duality/README.md#L18-L43) and [residual table](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter18/duality/README.md#L94-L112); [Frobenius conjugacy Lean boundary](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/frobenius/vela/conjugacy-lemmas.md#L5-L28); [Hahn trace reduction](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/frobenius/hahn-trace-reduction.md#L35-L39). The last already verifies a finite-field trace identity; the actual series coefficients at degree 123 remain uncomputed in this baseline.

## Exact kernel formula and proof

For m,N≥1, let k=F_(3^m), J_N=k[t]/(t^N), and F=f↦f^3, an F3-linear endomorphism (not k-linear in general). Decompose J_N=k⊕tJ_N. F preserves the decomposition, and is nilpotent on the positive ideal: F^r sends coefficient at i to coefficient at 3^r i raised to 3^r, disappearing when 3^r i≥N.

For u=±1, uI−F has a finite geometric-series inverse on the positive ideal. Hence every kernel of (uI−F)^r is entirely constant. Write m=3^a n with 3∤n. On k, F^m=I. Over F3,

(X^m−1)=(X^n−1)^(3^a),

and X^n−1 is squarefree. Put s=min(r,3^a) if u^m=1, otherwise s=0. The gcd of (X−u)^r and X^m−1 is (X−u)^s. Bézout after evaluation at the operator F establishes equality of the two kernels on constants. Signs of the operator polynomial do not affect kernels.

The associated linearized polynomial L_s(Y) for (F−uI)^s has degree 3^s and coefficient of Y equal to (−u)^s, nonzero. It has exactly 3^s distinct roots in an algebraic closure. Because (X−u)^s divides X^m−1, every root of L_s satisfies Y^(3^m)=Y and belongs to k. Thus the kernel has F3-dimension s. This proof requires no normal-basis/Jordan API.

Equivalently, F on constants has minimal polynomial X^m−1: a nonzero relation of degree d<m would yield a nonzero linearized polynomial of degree 3^d with 3^m roots, impossible. Since the F3-dimension is m, a cyclic-basis theorem gives the usual primary Jordan chains; semisimplicity holds precisely if 3∤m.

For every r≥0, rank_F3 F^r=m(1+floor((N−1)/3^r)), from the surviving indices and bijective coefficient Frobenius.

The positive ideal is the direct sum over i not divisible by 3, 1≤i<N, of the chains at exponents i,3i,9i,… <N. Each has length ell_i=1+floor(log_3((N−1)/i)). Using a coefficient basis and applying F^j to the starting vector makes each such chain an ordinary nilpotent Jordan chain over F3; each length occurs with coefficient multiplicity m. Its centered filtration has weights ell_i−1−2j at the jth element from the top. The indexed Family 389 kernel-image construction is a direct mathematical model for this positive ideal.

For the trace-residue pairing (v,b)=Tr_(k/F3)(sum_i a_i b_i), the adjoint of the cube map is b↦(b_(3i)^(3^(m−1))), with out-of-range coefficients zero. This follows from Tr(a^3 b)=Tr(a b^(3^(m−1))) and gives a precise extension of Chapter 18 D1's Cartier transpose. This adjoint identity is an analytical deduction, not one of the 576 matrix assertions.

## Negative controls

1. On F3 constants, F=id. Extending this map's scalars to F9 gives identity again. Genuine cube on F9 instead sends i↦−i in the basis {1,i}; its matrix is diag(1,2). The F9 residual kernels are therefore not the scalar-extensions of the F3 kernels. Recomputing Frobenius after field extension is not ordinary linear base change.
2. Over F27 the + residual kernel grows 1,2,3,3,…, whereas the − residual is invertible, and over F729 the two signs both have Jordan chains of length 3. Neither field's constant Frobenius is semisimple.
3. Even F9 constant Frobenius is semisimple but full jets at N≥4 have nontrivial nilpotent chains, so constant-field semisimplicity does not establish jet semisimplicity.
4. Finite residual/adjoint identities do not prove a global Witt carry recursion, any Hahn boundary series coefficient, or Chapter 20 dimension one.

## Replay (Python, standard library only)

```sh
python3 -B replay.py
```

The field-modulus tuples are low-first, checked by exact trial division over F3 for all potential factors of degree at most half the modulus degree. Cubing is constructed directly on x^j t^i basis vectors via polynomial reduction; the predicted formula is not used to construct the tested map. The 576 count is 6 field degrees (1,2,3,4,6,9) × 4 jet precisions (1,2,4,10) × (20 residual nullity checks for two signs and r=1..10 + 4 cube-power rank checks at r=1..4). Irreducibility and explicit scalar-extension checks are additional controls.

Expected output: all checks pass. Kernels at N=1 (the same formulas hold at every tested N):

| m | + residual kernel dims r=1..3 | − residual kernel dims r=1..3 |
|---|---|---|
| 1 | 1,1,1 | 0,0,0 |
| 2 | 1,1,1 | 1,1,1 |
| 3 | 1,2,3 | 0,0,0 |
| 4 | 1,1,1 | 1,1,1 |
| 6 | 1,2,3 | 1,2,3 |
| 9 | 1,2,3 (grows to 9 at r=9) | 0,0,0 |

## Candidate card: general Frobenius residual and jet filtration

**Proposed task:** Port the elementary kernel/image filtration argument using Mathlib only (Atlas Lean v4.30.0 versus Family 389 v4.34.1). Prove the residual-power nullities on F_(3^m), the positive-jet Frobenius chain filtration and rank formula, and trace-residue adjoint with inverse-Frobenius coefficient twist; separate constant and positive components; make explicit whether any map is F3-linear or semilinear over k. Use the polynomial root-count/Bézout proof rather than importing the number-field construction. A separate adapter to D1 and Hahn trace reduction may follow; no assertion about series coefficients. Add the three negative controls above to the Lean test suite. **Falsifier:** any discrepancy in field-degree/jet precision/power formula, or a scalar-extension identity accidentally asserting genuine cubing on F9 is the identity. **Outcome:** Mathlib-only exact operators and formal reusable lemma targets; evidence status mathematical argument + finite independent controls, not Lean verified.

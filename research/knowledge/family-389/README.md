# Witt Carry Atlas — Family 389 external-knowledge scout round
January 1, 2027 • coordinated by Vela

External corpus: [OpenAI Math Family 389](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/preprints/The-arithmetic-tensor-curve-December-30-2026/guide/README.md), pinned `a2bbc6fd79ca59f967fa6599169d1e688ca75185`. Atlas baseline `e11205190e3b1454f0d5f5bb19f906445ddb5986`; the curve scout uses unchanged earlier carry conventions pinned `ff62d4bdbfa3d3b6ce6df343b9a3d44d877d2afb`.

These findings are source-inspired transfers, **not** a reliance on the truth of Family 389's headline claims. No independent proof verification of Family 389 was located at the time of the scout. No Atlas main changes and no new Lean checks. The active Chapter 20 dimension-one research was deliberately not duplicated.

## Coordinated research results

| Scout | Independent result | Status |
|---|---|---|
| Root spectra (Ch. 15 / finite-field points) | 81/81 fixed-width carry profiles distinguished by full multiplicity-layer spectra up to extension degree 19; six-degree minimum schedules (three optima) | Exact finite computational certificate, independent regeneration and independent counting algorithms |
| Geometry (Ch. 16) | Raw/normalized rank difference confined to the even symmetry sector in the original generated family; B/C expanded sample breaks it; 200 membership certificate | Conditional finite-seed propagation argument, with negative controls |
| Lean / Frobenius (Ch. 18 / Hahn) | General residual-power kernel dimensions, positive-jet chains and coefficient adjoint; 576 exact finite-field matrix checks | Mathematical derivation and scoped computational checks, not Lean |
| Geometry (Ch. 18 D13) | All 1,093 projective kernel lines occur in just 320 regenerated representatives; no linear/affine six-row shortening of the existing seven even forms with unchanged bit | Exact scoped obstruction; new raw six-form search remains open |

## Replay

- `curve/README.md` and `curve/frobenius-layers.mjs`: independent integral Witt carry generation and GCD layers; Node 18+.
- `curve/verify_minimum.py`: rerun finite optimum certificate using the generated `spectra.json`.
- `independent/factor_control.py`: separate exact irreducible-factor method for the same fixed inputs (SymPy 1.14).
- `geometry/replay.py`: exact F3 parity-rank calculations against frozen Atlas source ledger and descendant transfer; `diff -u expected.json actual.json` compares outputs.
- `geometry/D13-result.md`, `d13-kernel.py` and `verify_d13_certificate.py`: pinned regeneration recipe and independent verification of all 1,093 kernel-line witnesses.
- `lean/replay.py`: dependency-free Python field cubing, exact elimination, irreducibility and negative scalar-extension controls.

The independent controls are sufficient to hand off well-posed experiments, not to upgrade open Atlas theorems. Each report records the specific external sections, hypotheses that do not transfer, and recommended proof targets.

## Atlas integration review

Run `sh research/knowledge/family-389/replay.sh` from the repository root
with Node 18+ and Python 3.10+ with SymPy 1.14. The script compares the
outputs byte for byte and checks the two Chapter 16 source files.
For independent D13 regeneration, run the [bounded recipe](geometry/D13-result.md)
from this directory's `geometry/` subdirectory with NumPy, GMP and a C++17 compiler.

- Astra Researcher matched all 81 coefficient strings and 1,539 layer vectors by factorization. The integrated control now checks every vector before counting classes.
- Geometry review reproduced the cut-10 table and the 320-row certificate from the Atlas sources. Serial evaluation avoids a macOS worker importing the wrong module named `verify`.
- Astra Lean reproduced the 576 matrix checks and scalar-extension controls. The trace adjoint is a separate derivation. Formalization and the degree-123 Hahn coefficients remain open.

The source reports describe the pre-integration round. The supplied archive
`Family-389-Atlas-Scout-Replays.zip` has SHA-256
`5277be3406594bcfb02aafc65ffc4a887671b06343c17ee3aa7444079bea1819`.

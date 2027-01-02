# Chapter 21 checks and review record

[Chapter](README.md) · [Arguments](THEOREMS.md) · [Project catalog](LIBRARY.md) · [Open work](ROADMAP.md)

## Reproduce the short checks

From the repository root with Python 3.10 or later, leave assertions enabled. The last command also needs NumPy.

~~~sh
bash research/chapter20/run.sh quick
python3 -B research/chapter21/check.py
python3 -B research/chapter21/check_evidence.py
python3 -B research/chapter20/transforms/check.py
~~~

* The Chapter 20 check compares the depth-ten reconstruction and two 81-entry signature tables, including their inverse tables. Its bridge reads the Lean source. It does not invoke the kernel.
* [Exact examples](check.py) read the ordinary and modular tables, test the identity/swap collision, enumerate every prefix pair and outer word pair through length three, check 13 dyadic frames and the first-update discrepancy, invert 144 scalar probe pairs with rational roots, and check the positive-probe collision at 5, 9 and separation at 16. Some inputs are algebraic test states with no history constraint.
* [Evidence audit](check_evidence.py) verifies coefficient counts, timings and sampled-row metadata against the archived million-wide result. It runs the four optimizer, dependency, lazy-row and precision reports. It recomputes means and medians, checks the counts of matching losses and checks reported final parameter digests. The clock measurements and digests were recorded in the original experiments. This audit neither trains models nor regenerates digests from model files.
* The [transform replay](../chapter20/transforms/README.md) checks the 81-row partner example and the compressed calculation. Additional project-specific instructions are in the [catalog](LIBRARY.md).

For the original measurements see the [hardware, dependencies, data hashes and training commands](../chapter20/optim-dynamics/REPLAY.md), the [larger run](../chapter20/compact-path/LONG.md) and [raw tree measurements](../chapter20/rank-tree/results/large.json). The Shakespeare seeds are 35, 58, 81, 104, 127 and 150. The timing and larger checks use the first three. Independent timing sessions should keep their own controls.

## Who checked what

| Reviewer | Scope | Boundary |
|---|---|---|
| Astra Lean | Reviewed cancellation, fixed scale during differentiation, clipping order, equal starting state, the scalar optimum including zero cases and the paired inverse in C21.3. Proposed the [formalization order](ROADMAP.md). | Mathematical review. No new Lean declaration. |
| Astra Researcher | Independently checked the Chapter 20 pairing example, the two-response reconstruction and the convexity and two-point construction in C21.6. | The positive-probe collision allows arbitrary input moments. C21.7 is open. |
| Vela research | Replayed the optimizer and precision reports at `5f76ccc2`. Checked the seed-81 divergence, paired timing, W4 and FP32 boundaries. | Review of stored observations. No new training or hardware transfer claim. |
| Integration review | Replayed the sign-block, matrix rank and two-matrix basis examples. Checked tree storage arithmetic and the limits of product compilation. | Bounded examples supplement the linked research proofs. |

Formal statements remain listed in the [Chapter 20 Lean guide](../chapter20/lean/README.md). The new research arguments are separate. The [register](../CONJECTURES.md) records their status.

## Integration and package checks

Initial fetched main was `7c91cbed57000bd261484ec819092edbd95a63ec`. The integration branch advanced to `e6e44c0222a31061bcd17cb407a658ffafe8fb46` after the signed-entropy merge. The [17 original heads](LIBRARY.md) remain ancestors. Their experiments live under Chapter 20 to preserve data paths and provenance. Sixteen example scripts now look for adjacent projects before historical worktrees. Their paths were checked in the merged tree and in a simulated standalone layout. Earlier per-project notes describe the original checkouts.

All 378 distinct tests across the 15 installable projects passed in the integration review. The initial run passed 377 with the corpus-dependent test skipped. The complete 24-test rank-lm suite passed on rerun with the existing Tiny Shakespeare file. To repeat after installing the [local packages](LIBRARY.md), supply the pinned upstream nanochat directory and `rank-lm/dist/shakespeare.txt`. Run from the repository root, one process per suite to keep their example modules separate.

~~~sh
export NANOCHAT_DTYPE=float32 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1 TOKENIZERS_PARALLELISM=false
export PYTHONPATH="$PWD/research/chapter20/optim-dynamics/dist/upstream"
for tests in research/chapter20/*/tests; do
  (cd "$(dirname "$tests")" && python3 -B -m unittest discover -s tests) || exit 1
done
~~~

Generated models, environments, upstream code and corpora stay outside Git. The package reports use tracked records. Use the individual replay guides when a calculation needs local inputs.

## Knowledge Index receipt before a pull request

The [publisher](../../.github/knowledge-index.md) follows first parents. Test both the actual topic head and the prospective merge. The latter has the topic tree and the current main as first parent. Its final receipt must describe the whole assignment in a single diff. Use a complete checkout and a current publication whose manifest points at the base. Stop and reconcile if main advances.

~~~sh
set -eu
for test in .github/scripts/test_*.py; do python3 -I "$test"; done
base=$(git rev-parse origin/main)
head=$(git rev-parse HEAD)
previous=$(git rev-parse origin/atlas-knowledge-index)
git merge-base --is-ancestor "$base" "$head"
preview=$(git commit-tree "$(git rev-parse "$head^{tree}")" -p "$base" -p "$head" -m 'Chapter 21 merge preview')
for source in "$head" "$preview"; do
  out=$(mktemp -d)
  python3 -I .github/scripts/knowledge_index.py --sha "$source" --previous "$previous" --out "$out"
  python3 -I .github/scripts/knowledge_index.py --verify --sha "$source" --out "$out"
  echo "$out/receipts/$source.json"
done
~~~

Compare the preview's parent, statuses, paths and both blob IDs with `git diff --raw -z --no-abbrev --no-renames "$base" "$head"`. This assignment adds or modifies paths only. Check C21.1 through C21.8 in the catalog, full source-line coverage and unchanged Lean files. After merge use the actual main SHA and compare the published receipt's changes with the preview. The generated merge identifier, date and subject can differ. The publisher checks integrity and discoverability. It does not certify any mathematical result.

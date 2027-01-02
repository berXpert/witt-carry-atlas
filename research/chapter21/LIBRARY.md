# A reader’s guide to the matrix and learning experiments

Start with **what you can observe**. If every record already has a key, use `wittmatrix`. If you can query entries, try `wittdiscover` for discrete rules or `witthier` for low-rank trees. If you can only apply an operator to vectors, start with `wittprobe`. For a trained model, decide whether you need to preserve its predictions, its next update or its entire continuation. Each requires a different check.

## Query a product with $2^{128}$ rows

From the repository root, in a Python environment with NumPy 1.23 or later, run the following example.

~~~sh
cd research/chapter20
PYTHONPATH=matrix-lib python3 -B - <<'PY'
from wittmatrix import Matrix, Words

rows = Words(64, depth=9)
cols = Words(64, depth=9, side="suffix")
scores = Matrix(rows, cols, [1] * 10)
similarity = scores @ scores.T
assert similarity.shape == (2**128, 2**128)
assert similarity[35, 58] == 680547445706587879503432663461830971930
print(similarity.plan())
PY
~~~

Each 64-letter word over four symbols has a nine-trit key on each axis. The score is one plus the length of the common prefix of the two keys. The query takes the dot product of rows 35 and 58 over all $4^{64}$ columns. The plan `('Profile', 'Diagonal', 'Profile')` works because both middle axes use the same key. The diagonal stores just $3^9 = 19{,}683$ multiplicities. With two different keys per middle record, the [joint counts](../chapter20/matrix-lib/RESULTS.md) can cost much more. Reading an arbitrary explicit vector still takes time proportional to its length.

## Where to look

Links open the integrated sources under [Chapter 20](../chapter20/README.md). Each head identifies the historical commit that supplied that project. For example, `git show 14aa36a9:research/chapter20/matrix-lib/README.md` opens the original matrix library guide.

### Exact rules and changes of basis

| Project | Head | What worked and where it stopped |
|---|---|---|
| [transforms](../chapter20/transforms/README.md) | `28dc82d8` | The [replay](../chapter20/transforms/check.py) still needed eight scalar compositions for a 2 × 2 product. Grouping index ratios reduced the 81-row modular square to 85 dot products. |
| [implicit](../chapter20/implicit/README.md) | `c4a22958` | At depth nine the cancellation matrix on length-243 words has rank 19,683 modulo three. Its [square has rank one](../chapter20/implicit/operators/collapse.md). At length 250 the square has rank 6,492. |
| [matrix-lib · wittmatrix](../chapter20/matrix-lib/README.md) | `14aa36a9` | [Weighted products](../chapter20/matrix-lib/RESULTS.md) retain their factors. Query entries or apply a power to sums grouped by key. |
| [discovery · wittdiscover](../chapter20/discovery/README.md) | `5aa44a32` | A shuffled two-axis tree took [1.40% of entries to learn](../chapter20/discovery/FINDINGS.md). Verification read the remainder. The search declined ordinary shared-partner counts. |
| [basis · wittbasis](../chapter20/basis/README.md) | `ed9f5edc` | [Fourier coordinates on cycles](../chapter20/basis/FINDINGS.md) expose small frequency blocks. Verifying symmetries of a dense input still scans it. |
| [common-basis · wittcommon](../chapter20/common-basis/README.md) | `4cabf3e3` | Two matrices predicted [52 other unit multipliers](../chapter20/common-basis/UNIT.md) modulo 81. A nonunit gave 53% relative error in the frozen partition. The [structured encoder–decoder](../chapter20/common-basis/FINDINGS.md) gained speed at width 1,024 and lost at 64. |

### Learning and using a hierarchy

The million-wide tests used structured, generated operators of width 1,048,576. A full float32 array would occupy 4 TiB. The figures cover different stored objects and exclude working memory.

| Project | Head | What worked and where it stopped |
|---|---|---|
| [rank-lm · wittrank](../chapter20/rank-lm/README.md) | `b249d1df` | [Allocating rank to sensitive modules](../chapter20/rank-lm/FINDINGS.md) improved mean character perplexity from 8.88 to 8.27 at equal size. The larger dense Transformer reached 7.88. |
| [rank-tree · witttree](../chapter20/rank-tree/README.md) | `3c074dda` | A [tree with rank-one sibling interactions](../chapter20/rank-tree/FINDINGS.md) used 168 MiB of coefficients, a 24,966-fold reduction. All outputs were computed and 32 rows independently checked. Dense time at this size remains unknown. The online tree trailed flat corrections on text, 8.316 versus 8.270. |
| [learn-tree · witthier](../chapter20/learn-tree/README.md) | `236f823a` | [Independent axis shuffles](../chapter20/learn-tree/FINDINGS.md) took 0.02117% of the dense entry count in requests. The exact solver rejected all six smaller [noise controls](../chapter20/learn-tree/ROBUST.md) at 0.1% noise. |
| [probe-tree · wittprobe](../chapter20/probe-tree/README.md) | `0b850e2d` | Given symmetry, [197–199 forward vectors](../chapter20/probe-tree/FINDINGS.md) including five checks sufficed on three trials. Tying the two directions yielded 94 MiB of state. |
| [tree-algebra · wittalgebra](../chapter20/tree-algebra/README.md) | `4dca5e0d` | The [313 MiB product](../chapter20/tree-algebra/FINDINGS.md) supports direct diagonal queries. For one vector, two packed applications won, 53.80 versus 65.39 ms. |
| [tree-planner · wittplan](../chapter20/tree-planner/README.md) | `57e4e67a` | A [shared basis for eight diffusion steps](../chapter20/tree-planner/FINDINGS.md) cut application time from 39.61 to 15.46 ms. Setup moved the projected crossover to about 185 applications. |

### Preserving future learning

These CPU studies use the nanochat GPT architecture with custom training loops. Compare perplexities within a matched tokenizer, split and schedule. Lower is better.

| Project | Head | What worked and where it stopped |
|---|---|---|
| [learn-coords · wittlearn](../chapter20/learn-coords/README.md) | `9462e893` | At the step-300 switch, [gradient-derived axes](../chapter20/learn-coords/FINDINGS.md) beat equal-norm balancing in nine of nine character runs on one Shakespeare split. |
| [moving-basis · wittmove](../chapter20/moving-basis/README.md) | `821aee3e` | A [full rotation on the larger model](../chapter20/moving-basis/FINDINGS.md) nearly preserved logits. The next logit update had only 45–54% of the fixed model’s magnitude. |
| [trajectory · wittpath](../chapter20/trajectory/README.md) | `aa396c73` | [Execution scales](../chapter20/trajectory/FINDINGS.md) preserved six final parameter digests. Reserving [half an even share per block](../chapter20/trajectory/BUDGET.md) improved compact Shakespeare perplexity from 104.880 to 100.241. Against dense, wins split three apiece. |
| [compact-path · wittstep](../chapter20/compact-path/README.md) | `0d2c21e8` | [Suffix execution](../chapter20/compact-path/FINDINGS.md) recovered nine compact endpoints. [WikiText-2](../chapter20/compact-path/LONG.md) left the best rank allocation unresolved. A [search for exact signed copies](../chapter20/compact-path/ORBITS.md) found zero removable copies in 62,880 observations. |
| [optim-dynamics · wittdyn](../chapter20/optim-dynamics/README.md) | `5f76ccc2` | [Compare optimizer implementations](../chapter20/optim-dynamics/FINDINGS.md) against the compact reference. Check the continuation losses and final weights separately. |

## Running the integrated packages

For all 15 installable projects, use a fresh Python 3.12 environment. From `research/chapter20`, pass the local packages together so pip can resolve their pinned dependencies. The first two projects above have standalone instructions.

~~~sh
python3 -m pip install ./matrix-lib ./discovery ./basis ./common-basis \
  ./rank-lm ./rank-tree ./learn-tree ./probe-tree ./tree-algebra ./tree-planner \
  ./learn-coords ./moving-basis ./trajectory ./compact-path './optim-dynamics[lm,bench]'
(cd matrix-lib && python3 -B -m unittest discover -s tests)
(cd optim-dynamics && python3 -B -m examples.report)
~~~

Run examples from their own project directories. Where historical replay commands refer to a sibling worktree, use the adjacent project, for example `prev=../compact-path` from `optim-dynamics`. The report reads tracked records. Retraining needs the [pinned environment, upstream source, data](../chapter20/optim-dynamics/REPLAY.md) and [earlier checkpoints](../chapter20/compact-path/REPLAY.md). Generated `dist/` assets are separate from the source tree. Use a scratch copy for runs that replace recorded results.

# Witt Carry Atlas working agreements

## Branches and worktrees

Use one branch and one worktree per assignment. Keep the primary checkout on
`main`. Start each new cycle from the integrated, fetched `origin/main`.
Record the starting SHA. Parallel investigations may share that starting
commit. If a task depends on a pending result, name the dependency and wait
for its integration or explicitly agree on a different base.

| Owner | Branch pattern | Sibling worktree example |
|---|---|---|
| Astra Researcher | `codex/astra-<topic>` | `../witt-astra-two-perturbations` |
| Vela | `codex/vela-<topic>` | `../witt-vela-nonlinear-term` |
| Astra Lean | `codex/lean-<milestone>` | `../witt-lean-10-3` |

Use short lowercase topics with hyphens. Use the same suffix after
`codex/` and `witt-`. Keep historical branches and existing temporary
worktrees under their original names. Choose durable sibling directories
for new local worktrees. A managed worktree or an isolated GitHub branch
with a separate scratch directory serves the same purpose when the client
manages checkouts. Do not create a duplicate checkout for the same task.

Example for a new local assignment, run from the primary checkout on main
after checking the status and available names. Stop on unexpected changes
or divergence and preserve the existing work.

```sh
git status --short --branch
git worktree list
git fetch origin --prune
git merge --ff-only origin/main
git rev-parse HEAD
git worktree add -b codex/astra-two-perturbations ../witt-astra-two-perturbations main
```

## Ownership and integration

- Agree on separate files before parallel work. Astra Researcher owns the
  assigned investigation directory, e.g. `research/frobenius/astra/`.
  Vela maintains the synthesis and shared research indexes. Astra Lean
  handles assigned formal milestones. Research tasks leave Lean unchanged
  unless explicitly requested.
- Record the base, evidence, exact cutoffs, reproduction commands, failed
  guesses and open assumptions. Distinguish finite checks, research
  arguments, independent reviews and Lean theorems. See
  [the claim register](research/CONJECTURES.md).
- Commit each coherent result and report the branch, SHA and checks. Follow
  the assignment's publication and merge instructions. Publishing a branch
  and merging into main are separate steps.
- Before integration, fetch again, review the diff and run affected checks.
  Prefer a merge commit preserving both histories and cited SHAs. Never
  force-push over another contributor. Reconcile shared indexes during
  integration. Verify the resulting main includes both heads.
- Keep the previous worktree until its work is integrated and its status
  is clean. Remove only an authorized, clean, finished worktree. Start the
  next assignment on a fresh branch.

See [the research handoff](research/HANDOFF.md) for active assignments.

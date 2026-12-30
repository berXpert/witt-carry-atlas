# Atlas Researchbot: single-shot discovery queue

The deterministic queue generator is separate from the AI research scouts.

- The GitHub Actions workflow runs only after a successful trusted main
  Knowledge Index publication (or a manual dispatch on main). It writes
  only `atlas-research-queue`, never main, the Index, the research feed,
  or a researcher's branch. It has no external API calls or paid model keys.
- A cloud scout, scheduled independently, reads that queue at a low cadence.
  One attempt, one candidate, small bounded compute, then stop. The Mac
  is not involved. Do not spawn recursive work or farm out further tasks.
- The queue is a suggestion mechanism, not a claim that a question is open,
  that a cited statement is correct, or that a mathematical connection is valid.
  A scout checks the current source, existing work, and evidence before testing.

The regular research entry point is
[`research/knowledge/scouts/README.md`](../research/knowledge/scouts/README.md).
Along with the queue and the exact citations, the reviewed files there become
searchable through the next ordinary Knowledge Index publication on main.

## Candidate generation and integrity

The generator resolves an immutable knowledge-index publication commit and
requires its manifest source SHA to be the exact requested main source SHA.
All indexed file object IDs and paths are checked against that source Git
tree. Its receipt chain must match the first-parent sequence; it verifies
the hash, byte count and scope of every catalog shard and every selected
passage shard, then compares each selected passage to the actual source bytes.
A stale, corrupt or unrelated index fails closed. A previous queue whose
source is not on current first-parent main also fails closed.

The initial scope is abstract Witt carry, encoding/protection and Frobenius:
Chapters 15–19 and `research/frobenius/`. The central open-question registries
`research/OPEN-QUESTIONS.md` and `OPEN-QUESTIONS.md` supply explicit question
paragraphs or list items with a question mark and an in-scope linked target.
This is an intentionally conservative, heuristic parser, not a full inventory
of every conjecture or a semantic proof-status detector. No indexing of
arbitrary external material or factoring directions is intended.

The most recent 12 non-bootstrap first-parent receipts identify added,
modified and renamed material. Evidence or the linked problem must occur in
that window, or the problem/evidence path pair must survive in the previous
queue. A bootstrap with no ordinary receipts may search the whole in-scope
catalog. The lexical ranking uses at least two shared mathematical-domain terms,
including a discriminating term, cross-chapter separation, local context around
the linked question target, and a modest recency bonus. Roadmaps, freezes,
handoffs and open-question documents are not evidence passages. Every proposal carries the exact original question and evidence
lines, blob IDs and match terms. No heuristic score is evidence of a theorem.

Up to 24 candidates are published, at most two per target and two per evidence
file. The full SHA-256 candidate ID is the hash of the source question text,
linked problem path and its Git blob SHA, and exact evidence text and path,
not the clock or the publication SHA. It remains stable when unrelated
commits move main; changed problem source or passage text yields a new ID.
An unrelated edit elsewhere in an evidence file does not change the ID when
the selected passage text is identical. Unfinished unchanged pairs can survive later
receipt windows, but this is a bounded priority queue rather than an
unbounded backlog.

## Local reproducible replay

From a checkout with complete main ancestry (Git + Python 3.10+, no nonstandard
modules):

```sh
git fetch origin main atlas-knowledge-index
source_sha=$(git rev-parse origin/main)
publication_sha=$(git rev-parse origin/atlas-knowledge-index)
python3 -I .github/scripts/test_research_queue.py
out=$(mktemp -d)
rmdir "$out"
python3 -I .github/scripts/research_queue.py --source "$source_sha" \
  --publication "$publication_sha" --out "$out"
```

Use `--previous <immutable queue publication SHA>` after fetching an earlier
generated queue to exercise continuity. The output is only `queue.json`.
Do not commit generated data to main. On real live runs a queue must match
current main and the current knowledge-index manifest; a stale snapshot may be
read as provenance, but should **not** launch a new scout.

## Queue schema 1

`queue.json` contains the repository name, `sourceSha`,
`indexPublicationSha`, `indexManifestSha256`, source date, receipt window,
policy limits, counts, active holds and ordered `candidates`. Each entry has:

- `id` (64 hexadecimal characters), `state: "queued"`, and lexical priority;
- `question`: exact registry path, inclusive first/last lines, text, file
  blob SHA, text SHA-256 and immutable GitHub URL;
- `problem`: linked target path, topic, file SHA and source URL;
- `evidence`: exact passage and locator as above, topic and indexed file kind;
- `match`: shared lexical terms, changed-path receipt SHAs and retrieval method;
- `instruction`: short bounded-test guidance, not authority to change the repo.

Consumers must resolve the generated queue ref to an immutable publication
commit and pin all reads to it. GitHub Actions does not run scouts or claim
candidates, and the generated queue does not track actual chat thread state.

## Ledger and manual holds

The main-branch ledger is `research/knowledge/scouts/ledger.json`:
```json
{
  "schema": 1,
  "records": [
    {
      "id": "scout-2026-12-30-example",
      "status": "finding",
      "sourceSha": "<exact main source SHA>",
      "problemPath": "research/chapter16/probe/README.md",
      "relatedProblemPaths": [],
      "evidencePath": "research/chapter15/erasure/README.md",
      "reportPath": "research/knowledge/scouts/example.md",
      "summary": "A scoped finite result; no general theorem claimed.",
      "candidateId": "<full id when generated by the queue>"
    }
  ],
  "holds": [
    {
      "pathPrefix": "research/chapter18/knowledge-jet/",
      "reason": "Owner records an active researcher here",
      "until": "2027-01-03"
    }
  ]
}
```

This example uses placeholders, not actual source IDs. The supported record
statuses are `finding`, `negative`, `refuted`, `superseded`, and `reviewed`.
They suppress the recorded candidate ID and unchanged problem/evidence **file
version** pairs; the generator resolves their original blob IDs at each record's
pinned main source, including any optional `relatedProblemPaths`. Unchanged
negative results are valuable and should not be repeated. A change in the
precise question or evidence or underlying source files may justify new work,
subject to review of prior results. No status implies Lean verification.
Each record must link a report tracked in current main. To avoid concurrent
draft merge conflicts, the shared ledger holds only existing seeds and
manual holds; new scout PRs add one independent JSON record at
`research/knowledge/scouts/records/<id>.json` containing the individual
record object (the same fields as an element of `records`). File basename
must equal the record's `id`. The generator reads base ledger records, then
these files in sorted order, and rejects duplicate IDs across both sources.
Append new records rather than discarding history or editing shared
`ledger.json`. For example, a draft for candidate ID `abc123... ` can add
`reports/...` plus `records/scout-abc123....json` (use the actual full ID,
not these placeholders).

Holds exclude both problem targets and evidence paths under the listed prefix.
They are explicit owner/team overrides, not guessed thread activity. A hold
with no `until` is indefinite; dated holds are evaluated inclusively using the
pinned source commit's UTC date, so they take effect or expire on a new main
snapshot. Scouts also check current activity and defer a claimed topic instead
of racing a regular investigator.

## Scout operation and draft review

At the start of a scheduled run:

1. Pin the generated queue commit; verify its source is current main and its
   `indexPublicationSha` is the current immutable knowledge-index publication.
   If not, skip until the queue catches up. Consider only an explicit,
   in-scope queued candidate whose problem remains unresolved.
2. Search all periods/states (open, draft, merged, closed **unmerged**) for
   the full candidate ID in PR bodies, reports/ledger, and the corresponding
   deterministic scout branch. A candidate already attempted or claimed isn't
   repeated without relevant evidence changes or an explicit reviewer decision.
   Check active research assignments and explicit holds. Do not infer idle
   status from a missing hold.
3. Pick a single candidate. Fetch the two pinned source passages and check
   newer material to avoid a recently resolved question. Record the precise
   hypothesis, test and control plan before doing one bounded attempt.
   A scoped proof, exhaustive finite witness or useful negative outcome may
   be documented; state precisely what was checked, limits and open issue.
   No recursive tasks, no large brute-force runs, no proof-status inflation.
4. Document the result in a new Markdown report under
   `research/knowledge/scouts/` and add only one unique append-only record
   file `records/<id>.json` referencing the exact source and candidate ID.
   Do not append to or change the shared ledger. Use reproducible code where practical.
   With authorized candidate-draft publication only, use a separate branch
   `scout/<first-16-hex-of-id>`, and a **draft PR** targeting main. Include
   "[atlas-scout:<first-12-hex>]" in the title and
   `<!-- atlas-scout-candidate:<full-64-hex-id> -->` in the body, plus scope,
   citations, actual checks, negative controls, limitations and next step.
   Recheck duplicates immediately before creating the branch or PR.
   Never push main, force-push, open multiple PRs for the same candidate,
   promote proof status automatically, or auto-merge.
   If draft publication is not authorized, retain the report for manual review.
5. A regular researcher or owner reviews the draft. Merging reviewed material
   makes it visible to the following Index publication; the ledger then
   suppresses repeat attempts on unchanged inputs. Closed-unmerged candidates
   remain attempted according to PR history; the queue is just a list of
   suggestions, not a mechanism to reopen them. The scheduler can silently
   skip candidates already attempted on every run.

The pilot is deliberately modest: one research attempt a few times weekly,
private notification or candidate draft only on meaningful evidence, no
observable claim of mathematical progress merely because the queue ran.


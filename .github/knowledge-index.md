# Atlas knowledge index publication

The workflow `.github/workflows/knowledge-index.yml` runs after pushes to `main`
(including merges and direct commits) and can be manually dispatched **on main**.
It uses only Git and Python's standard library, performs tests and a complete
output integrity check, and publishes to **`atlas-knowledge-index`** only. It
never writes to `main` or `atlas-research-feed`; publication uses an ordinary,
non-force push, rejects divergent prior main lineage, and verifies main has not
been superseded. Repository-write workflow permissions are scoped to the
publication job. PR/fork code does not trigger this publishing workflow.

Every publication is pinned to a single immutable source commit. All tracked
UTF-8 `.md`, `.lean`, `.tex` sources are indexed, including root and older research
material independent of the roadmap indexes. Build/dependency/cache areas,
symlinks, submodules and other tracked file types are metadata-only, not passage
corpora. The inventory includes the Git blob/object ID and size for every tracked
path. A non-UTF-8 selected source or a line beyond the shard budget fails the
build; it is never silently truncated. Lean declarations are **textual name
matches, not elaborated or verified theorem/dependency information**.

The index is deterministic, uses overlapping line windows, exact contents and
line references, and keeps JSON shards below 1.5 MB. It includes an additional
bounded catalog of excerpts, declaration/claim names and 48 discriminating
normalized keywords per passage. Keyword retrieval is lexical discovery, not
exhaustive full-text/substring search; the passage shard retains the full text.
No paid model calls or third-party indexing service are needed.

## Reproducible local build (from repository root)

```sh
python3 -I .github/scripts/test_knowledge_index.py
out=$(mktemp -d)
python3 -I .github/scripts/knowledge_index.py --out "$out"
python3 -I .github/scripts/knowledge_index.py --verify --out "$out"
```

The generator uses source Git object bytes rather than mutable working-tree
files. It writes into a fresh/empty output directory, including `manifest.json`,
`shards/`, `catalog/`, `receipts/`. `--previous <publication-commit>` reuses an
existing generated snapshot from Git and catches up every first-parent main
commit since its source SHA. Complete main history is needed for this mode.
On first publication the workflow uses `--bootstrap-base 45150b6e8d4b4475708aa041af8f517b8f9cce1c`, preserving the dashboard baseline and capturing any main commits between it and activation. The revision must lie on the first-parent lineage.
`--tree-json` is a local-only option for a partial clone: a full, non-truncated
GitHub recursive tree response for the exact source commit is cross-checked
against Git path/object identities before using blob sizes. CI does not need it.

## Schema 1

- `manifest.json`: `schema`, source `sha`, `date`, `source` repository name,
  counts `documents`, `chunks`, `declarations`, and lists `files`, `shards`,
  `catalogs`, `receipts`. `files` records path, kind (`Markdown`, `Lean`, `TeX`,
  `Inventory`), chapter (or empty string), Git object `sha`, `bytes`, `lines`,
  shard paths, plus title and extracted names for indexed sources. Inventory-only
  paths have zero indexed lines and no passage shards. Text documents with no
  lines also have no passage shards. Chapter is inferred only when the path
  contains a chapter number; cross-cutting work is left unlabeled.
- Each shard descriptor has `path`, `count`, `bytes`, `sha256` of exact JSON.
  `shards/*.json` contains `{schema:1,sha,chunks:[...]}` with `path`, 1-based
  inclusive `first`/`last` lines, `kind`, `chapter`, `title`, `content`, `names`.
  `catalog/*.json` contains `{schema:1,sha,entries:[...]}` with the same locator
  keys but no content; instead, `shard`, `excerpt` and `keywords`.
- Each receipt has `{schema:1,sha,parent,date,subject,kind,counts,changedCount,
  changes:[...]}`. Summaries in the manifest include `path` and omit detailed
  `changes`. A change records status `added`, `modified`, `deleted`, `renamed`
  or `other`, path, optional old path, old/new object IDs (null where absent).
  Rename detection uses Git's similarity heuristic; the IDs show exact object
  identities. The first receipt is a `bootstrap` inventory at the pinned initial dashboard snapshot, not fabricated retrospective history. Later `commit` receipts record
  first-parent diffs, one receipt per commit, and retain prior receipts byte for
  byte; if Actions coalesces queued invocations, the next successful build
  catches up the intervening first-parent sequence. A stale/rewritten lineage
  fails closed instead of silently dropping history.

## Consumers and evidence

Resolve the generated branch ref to its **publication commit**, then fetch
manifest and artifacts by that commit's immutable raw URL. `manifest.sha`
points to the separate **source main commit** used for citations such as
`https://github.com/berXpert/witt-carry-atlas/blob/<source-sha>/<path>#L<first>-L<last>`.
Verify the SHA and descriptor SHA256 before consuming each shard; never mix
live branch snapshots. The catalog may be loaded independently of larger
passage shards. Retain a previously valid snapshot clearly labeled as stale if
refresh fails; do not overwrite the last verified snapshot with partial data.
A receipt is Git provenance only: a merge does not prove a conjecture. Formal
proof status, reviewed computational witnesses and unverified claims retain
separate evidence states.

# Research feed

The [workflow](workflows/research-feed.yml) publishes one file,
`research-feed.json`, on `atlas-research-feed`. From a full checkout at
the repository root, these commands run offline and do not publish.

```sh
python3 -I .github/scripts/test_research_feed.py -v
python3 -I .github/scripts/research_feed.py > /tmp/atlas-feed.json
python3 -I .github/scripts/research_feed.py 4a3ef22d95360e1f5dc652f12b6bd0bc33feb470 > /tmp/atlas-k8.json
```

## Schema 1

The top-level `sha`, `date` (ISO committer date) and `subject` describe the
source commit. The generator resolves the revision once and reads committed
blobs. `docs` still maps repository paths to Markdown strings.

- The six original global indexes and `research/CONNECTIONS.md` are required.
- For each numeric `research/chapterNN/`, include both `README.md` and
  `ROADMAP.md` when present. Include `ROADMAP.md` one track directory below
  that level. Track names use ASCII letters, digits, underscores and hyphens.
  Deeper files and experiment READMEs stay out.
- Selected files must be regular, nonblank UTF-8 files.

Two additive maps contain records with the same `sha`, `date` and `subject`
fields. Each identifies the latest change on the source commit's first-parent
history, counting a merge when its tree differs from its first parent for
that path. A shallow checkout cannot establish this history and fails the build.

- `chapter_activity.chapter15` covers the entire `research/chapter15/` tree,
  including code, deletions and experiments. Keys preserve leading zeros.
  A shared index edit alone updates no chapter. A merge may update several.
- `doc_activity` uses the exact keys of `docs`. Use it for individual indexes
  or tracks. A proof-only change can advance a chapter while its README stays
  unchanged.

## December 28 replay and consumer checks

At source `4a3ef22`, compare with feed commit `eebff30`. The 22 original
documents and snapshot metadata are unchanged. The rebuilt feed has 29
documents across 18 chapters and global indexes. It adds Connections, four
chapter READMEs (15–18) and two track roadmaps.

| Check | Expected activity SHA prefix |
| --- | --- |
| Chapter 14, cycle 24 | `cf95f1e` |
| Chapter 15 | `3a31126` |
| Chapter 16 | `1e5f693` |
| Chapter 18 and contact-class roadmap, K8 | `4a3ef22` |
| Chapter 18 duality roadmap, D8 | `81c7010` |

After publication, check the feed's source SHA and paths first. Verify dashboard
ingestion separately against that same SHA. A consumer should group paths by
chapter, retain both track paths, and avoid counting two indexes as two
chapters. Compare activity SHAs between polls. Older snapshots without the
maps have unknown chapter activity. Using the top-level date for every chapter
would assign unrelated work to them.

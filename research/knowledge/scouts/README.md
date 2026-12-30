# Atlas Researchbot: bounded cross-chapter research scouts

The research bot is a companion to human-directed investigations, not another continuous proof engine. GitHub maintains the generated candidate queue; a scheduled scout investigates at most one candidate in a bounded run off the project's development computer. A candidate is a retrieval suggestion, not evidence.

## For regular research threads

1. Read the [initial scout ledger and holds](ledger.json), the append-only `records/` directory (created by future merged scout PRs), and individual reports below, including scope, provenance, negative controls, and unproved next steps. The [full Atlas index](https://github.com/berXpert/witt-carry-atlas/tree/atlas-knowledge-index) includes these Markdown sources once merged.
2. Check [open pull requests](https://github.com/berXpert/witt-carry-atlas/pulls) for candidate Atlas Researchbot reports before beginning a related investigation. Draft reports are explicitly unreviewed; use their exact source commit and candidate ID instead of assuming they apply to the current main.
3. Consult the generated [research queue](https://github.com/berXpert/witt-carry-atlas/tree/atlas-research-queue) for queued connections. Investigate a different candidate if a thread or draft already owns that line of work. A time-limited hold in the ledger can defer a path while a researcher is active.
4. Review and reproduce a scout's result before merging. The scout cannot merge its own PR, and merge does not turn an empirical finding or conditional proof into a formally checked theorem. A negative result can be as valuable as a construction. Preserve it and its exact scope.

## Initial entries

| Scout | Source connection | Evidence and remaining question |
|---|---|---|
| [Final-digit-sensitive erasure](2026-12-30-tensor-active.md) | Chapter 15 → Chapter 16 | Finite exclusion: at least four active readings in a possible seven-set; exact minimum open. |
| [Sparse context compression](2026-12-30-protection-context.md) | Chapter 18 → Chapter 17 | Finite exclusion for one feature supported on at most two common context coordinates; dense feature open. |
| [Real Hahn-branch trace](2026-12-30-hahn-trace.md) | Chapter 18 → earlier Frobenius work | Algebraic reduction with synthetic controls; actual degree-123 traces open. |

Future scout PRs add a uniquely named report and one uniquely named JSON entry under `records/`, rather than editing the shared ledger; concurrent candidate PRs can therefore be reviewed independently. The records are source-version-specific. Changes to a problem or evidence source can make a new candidate worth investigating; unchanged pairs already recorded must not be repeated. Do not edit a previous report to hide a failed attempt. Add correction or supersession evidence with explicit provenance.

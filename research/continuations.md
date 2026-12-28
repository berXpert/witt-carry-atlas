# Resuming the early Atlas

[Research map](../RESEARCH.md) · [Current roadmap](ROADMAP.md) · [Original questions](../OPEN-QUESTIONS.md) · [Evidence register](CONJECTURES.md)

The [retrospective](../RETROSPECTIVE.md#working-map) uses numbered milestones through 12 and chapters from 13 onward. These roadmaps keep that distinction. Cycle 1 means the first proposed continuation under this format. Historical searches, Lean milestones and signed-study sections keep their original numbers.

**Start with [Chapter 14](chapter14/ROADMAP.md#resume-here--cycle-2)** to investigate the difference between ten certified examples and a uniform rank-two argument. The other three briefs can be taken independently. For the original carry questions, [04](chapter04/ROADMAP.md) and [07](chapter07/ROADMAP.md) meet the later work on descent and exceptional zeros.

| Roadmap | Subject | Next question |
|---|---|---|
| [Milestone 01](chapter01/ROADMAP.md) | Orders and cancellation | Which leading cancellations can be recognized after one coefficient is erased? |
| [Milestone 02](chapter02/ROADMAP.md) | Locality and precision | How much input precision is necessary to determine one chosen output coefficient? |
| [Milestone 03](chapter03/ROADMAP.md) | The signed append rule | Can the cancelling sign be recovered without reconstructing the response? |
| [Milestone 04](chapter04/ROADMAP.md) | Ternary carry rules | Does every descent arise from the known three-digit suffix, and when is the next zero predictable? |
| [Milestone 05](chapter05/ROADMAP.md) | Opposed centers | What forces the minimum center length at index twelve in family one? |
| [Milestone 06](chapter06/ROADMAP.md) | Trapped returns | What forces a trapped word to exit after a zero gap? |
| [Milestone 07](chapter07/ROADMAP.md) | First exceptional zero | For a unit-ending tie of depth h, must the order after zero be strictly below 3h/2? |
| [Milestone 08](chapter08/ROADMAP.md) | Scale and divisibility | Can the arbitrary-length divisibility certificate be extended beyond e = 72 toward 756? |
| [Milestone 09](chapter09/ROADMAP.md) | Prime-specific leading laws | How do target distances change when the leading-order label depends on the prime? |
| [Milestone 10](chapter10/ROADMAP.md) | Rational realization | Which scale first realizes a prescribed ratio? |
| [Milestone 11](chapter11/ROADMAP.md) | Frobenius and local geometry | Which hypotheses are still needed to formalize the one-step tripling endpoint? |
| [Milestone 12](chapter12/ROADMAP.md) | Prescribed cancellation | Which observations distinguish high finite contact from an exact signed identity? |
| [Chapter 13](chapter13/ROADMAP.md) | Elliptic curves and signed reconstruction | Which hypotheses are required to transfer the signed extraction law from controls to a new comparison? |
| [Chapter 14](chapter14/ROADMAP.md) | Signed vanishing and higher cancellation | Can both excesses remain bounded at exact rank two as the full weight grows? |

## Starting a thread

1. Follow [AGENTS.md](../AGENTS.md). Fetch current main, record its SHA and check later changes to the cited claims. Use one isolated branch and worktree per assignment.
2. Read the handoff and open question. Select one numbered task from the current cycle. State the domain, hypotheses and prediction before extending a census.
3. Replay the specified control first. Record missing prerequisites or the first mismatch. A copied transcript and a fresh replay have different evidence value.
4. Save the proposed result and any checks together. Preserve failed predictions. Link the claims used, with exact assumptions and versions of external results.

## Returning a result

| Field | What to report |
|---|---|
| Scope | Milestone or chapter, cycle, task number, starting SHA and final commit |
| Question | Exact statement and original prediction |
| Evidence | Distinguish finite ranges, research proof, conditional result, independent review, formal theorem and unresolved claims |
| Replay | Commands, dependencies, input bounds, expected output, observed differences and skipped checks |
| Decision | What was answered, what remains open, and the smallest next test that would change the conclusion |

On integration, preserve the original numbered questions under a results heading. Put the next tasks under one `## Resume here · Cycle N` heading in the same file. Keep the sections `Research handoff`, `Open questions` and `Replay` current. The research feed reads numbered chapter roadmap files on each push to main. Its content is public.

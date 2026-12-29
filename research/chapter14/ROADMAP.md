# Chapter 14 · Signed vanishing and higher cancellation

[Research index](../signed/README.md) · [Claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation) · [Manuscript](../manuscript/chapter-14.md) · [Earlier chapters](../continuations.md)

**Can both signed excesses stay bounded while the total splitting weight grows without bound at exact rational rank two?** This is [C14.70](../OPEN-QUESTIONS.md#after-the-single-curve-and-specialization-audits). Start with the [cycle 31 tests](#resume-here--cycle-31). Cycle 1 audited the arguments through §14.9.12. The original section and claim numbers remain in force.

## Research handoff

**Current priority.** [Cycle 22](#cycle-22-results--2026-12-28-utc) grows the number of primes in an invertible restriction. Under the stated research inputs, a positive proportion in specified binary boxes have growing splitting weight, zero excess and rational rank between two and twelve. The remaining alternating matrix has order at most ten. The [cycle 23 audit](#cycle-23-results--2026-12-28-utc) fixes the family and its averaging measure. The [cycle 24 comparison](#cycle-24-results--2026-12-28-utc) gives a sufficient order-four test using at most four entries at a time. The [cycle 25 test](#cycle-25-results--2026-12-29-utc) missed both pooled thresholds. A symmetric bound succeeded retrospectively. The [cycle 26 comparison](#cycle-26-results--2026-12-29-utc) passed the frozen symmetric test. For a single witness, a nonnegative support event suffices. The [cycle 27 construction](#cycle-27-results--2026-12-29-utc) prescribes a matching on four primes before the final factor-count condition. The [cycle 28 review](#cycle-28-results--2026-12-29-utc) allows any invertible quartet and gives an eleven-factor cap in lower bands under stated inputs. The [cycle 29 audit](#cycle-29-results--2026-12-29-utc) removes the rounded sieve input. The [cycle 30 results](#cycle-30-results--2026-12-29-utc) give sharp moment bounds on the capped family and a separate positive supply of corrected pairs with at most fifteen factors. The open step is to control the counts on the same fractions.

**Earlier route.** The [cycle 8 review](#cycle-8-results--2026-12-28-utc) keeps the primes 11 and 23 in the rank test while placing large weight on an omitted prime. The parent line now has an exact example at $H=3^{60}+3$. The [cycle 9 results](#cycle-9-results--2026-12-28-utc) include a six-prime example at $3^{60}+5$ and a binary sieve argument giving rank at most 14 for each target. The [cycle 10 audit](#cycle-10-results--2026-12-28-utc) lowers that upper bound to 12 and gives an eight-prime example at $3^{60}+7$. The [cycle 11 results](#cycle-11-results--2026-12-28-utc) include a ten-prime example at $3^{60}+9$ and a twelve-factor bound counting multiplicity. The [cycle 12 results](#cycle-12-results--2026-12-28-utc) give exact completion ranks and narrow the range of repeated primes. The [cycle 13 results](#cycle-13-results--2026-12-28-utc) allow two primes at the same cutoff in the averaged nullity law. The [cycle 14 argument](#cycle-14-results--2026-12-28-utc) extends this to the whole nullity path, including slowly growing lengths. The [cycle 15 results](#cycle-15-results--2026-12-28-utc) give limiting full-rank probabilities and a rank-two example with eighteen support primes. The [cycle 16 results](#cycle-16-results--2026-12-28-utc) show that the local primality factors preserve the rank limits and give an eighteen-prime example at $H=3^{13}+103$. The [cycle 17 results](#cycle-17-results--2026-12-28-utc) include a 26-prime example with a three-lift saving and a comparison of 706 simultaneous-prime hits with common-height weights. The [cycle 18 replacement](#cycle-18-results--2026-12-28-utc) preserves the observed columns and weight 102 while certifying rank two on a new 26-prime support. The [cycle 19 replacement](#cycle-19-results--2026-12-28-utc) carries the large mark inside the retained minor and gives rank two at $H=3^{60}+103$. The [cycle 20 argument](#cycle-20-results--2026-12-28-utc) proves admissibility for every qualifying replacement and gives a conditional family under Schinzel’s Hypothesis H. The [cycle 21 split](#cycle-21-results--2026-12-28-utc) gives rank two at weight $3^{60}+105$ on 28 primes. The next objective is to obtain even residual support and maximal obstruction rank together. The [weight-one moment computation](family8/README.md#separate-trace-count-for-the-minimum) is a separate C14.74–75 experiment.

At [536c036](https://github.com/berXpert/witt-carry-atlas/commit/536c036e222338e3afb6a20a9cffad9ac38b3f85) three statements have different scopes. C14.56 gives simultaneous growth of the two signed analytic degrees at rank two in the non-CM setting. C14.72 supplies ten distinct rational fibres covering k = 1 through 12 with exact rank two and zero excess. C14.73 reaches unbounded weights with zero excess but gives rank intervals. The missing step for the Hesse approach to C14.70 is to retain exact rank two for unbounded k. One successful fibre at each of infinitely many k would suffice. Other approaches to C14.70 may allow nonzero bounded excess.

Read the [cycle 30 handoff](../HANDOFF.md#chapter-14--cycle-30) and the earlier §14.9.10–12 entry, then [the finite examples](../signed/retention/README.md#exact-fibres) and the last paragraph of the sieve argument. The first task below is independent of the other three. Use [the project conventions](../../AGENTS.md) and record a fresh base SHA when starting.

## Evidence and dependencies

Write H for the **full** weight of the eligible split multiplicative primes in the comparison being used. The analytic excess for each sign is its signed degree minus H. Keep the algebraic comparison with the Tamagawa set separate, including its possible additive contributions. Use the conventions of the [local audit](../signed/boundsreview/README.md) and the [analytic comparison](../signed/lowered/README.md).

| Claim or section | What the repository establishes | Limit to preserve |
|---|---|---|
| [14.1–3](../signed/README.md) and [14.10](../signed/balanced/README.md) | The original twist comparisons, higher cancellations and finite extraction criteria supply controls. | C14.5 uses supplied inputs. C14.13 is formal on integer lifts. Neither verifies the rank or analytic hypotheses. |
| [14.6](../signed/sha97/README.md) and [14.9.1–3](../signed/rank97/README.md) | The cubic comparison distinguishes 91 and 97. C14.59 records the groups and the period input. | This addresses the earlier cubic question. Do not reopen it as an unsolved rank calculation. |
| [C14.52, 55–56](../signed/nonvanish/README.md) | The manuscript gives a research argument for simultaneous unbounded finite degrees at exact rank two. | The size of the excess over the full weight can still vary. External mathematical review remains outstanding. |
| [C14.60–66](../manuscript/README.md) and [C14.78–79](../signed/lowerreview/README.md) | The single-curve comparison, specialization and independent lower-level review give tests and a worked control at conductor 6838. | Internal review of the symbol argument does not settle the sequence problem. |
| [C14.69](../signed/excess/README.md) and [C14.71–73](../signed/retention/README.md) | The generic rank, the exact rational examples and the sieve bounds are separate results. | Rank lies in the interval 2–24 on the parent line and 2–41 on each fixed marked surface in the respective constructions. Neither interval forces two. |
| [C14.74–75](../signed/excessone/README.md) and [C14.76–77](../signed/sectiondivision/README.md) | Both excesses are odd and at least three on the original triples. Two other examples have excesses (3,3) and (3,7). | Distinguish the larger family, the period input and the full-image hypothesis. The examples do not supply unbounded weights. |

The [claim map](../manuscript/evidence.md) and the [formalization inventory](../signed/formal/README.md) identify the verification boundary. No proof of C14.70 is claimed here.

## Open questions

- C14.70 · Is there an exact-rank-two sequence with unbounded full weight and both excesses uniformly bounded? On the Hesse route, what is the missing uniform implication between C14.71 and C14.73?
- C14.74–77 · Can the original triples attain simultaneous excess three at unbounded weights? Which parts of the excess-one analysis require the larger family?
- C14.61 and C14.65 · After [C14.80](comparison2/README.md), can the rational unramified group vanish at full analytic excess two with matching prime sets and the signed inequality?
- C14.38 · What can be established for the original CM twist family? The non-CM argument does not settle this separate question.

## Replay

From the repository root, use PARI/GP 2.19.1 with a 512 MB stack available for the first check. The independent second check uses Python 3.9+ with assertions enabled. Each can run on its own.

```sh
sh research/signed/retention/check.sh "$(command -v gp)"
sh research/signed/lowerreview/check.sh
```

The first compares with [the retention transcript](../signed/retention/replay.txt). Count twelve parameter rows and ten distinct fibres. The rows for k = 2 and 3 coincide after the index, as do k = 10 and 11. The final weight is 1,594,328. The second compares levels 526 and 6838 against [its own transcript](../signed/lowerreview/replay.txt), including 11,088 upper edges. A successful replay only verifies the computations in that script.

For the other two checks see [the combined guide](../../CHECKS.md#signed-nonvanishing-cubic-sha-and-primitive-interpolation). Record whether saved Fourier accumulators were used. Keep dependency versions, the exact command line, the first mismatch and any skipped checks in the return.

## Return to the next cycle

Preserve this roadmap's task numbers once a thread has cited them. Move completed briefs under a dated results heading when advancing the cycle. Record the reviewed SHA, claim IDs, proof dependencies, finite ranges, controls and remaining obstruction. Update the central registers only for accepted changes. In particular, C14.70 stays open unless a proof or counterexample addresses every quantifier.

## Cycle 1 results · 2026-12-28 UTC

All four audits reviewed fetched main `e3e891459c6ff0aee17ff70e0726c35a382574c0`.
These are internal reviews and replays. No claim status changed.

| Task and commit | Result | Remaining limit |
|---|---|---|
| 1 · [Rank retention](rank1/README.md) · `a6709f5` | C14.69, 71–73 give ten distinct exact fibres through $k=12$. The final full weight is 1,594,328. | The sieve bounds the number of residual primes. It does not force a minor of order $g-2$. C14.70 stays open. |
| 2 · [Excess comparison](comparison1/README.md) · `c1197e7` | C14.60–66, 78–79 force both excesses to equal one at 6838. Omitting 13 raises the analytic order to two. Layers 0–5 and 11,088 upper edges matched. | Even with matching sets the signed inequality may need a separate reverse bound. |
| 3 · [Family boundaries](family1/README.md) · `ae4e567` | C14.74–77 separate the eleven lower-bound checks from the two larger-family examples. All four Fourier rows regenerated and matched. | Only the weight-one example attains (3,3). Its period input remains external. |
| 4 · [Formal scope](formal1/README.md) · `6e1e101` | C14.5 and C14.13 map to three checked Lean sources. The audit states a proposed rank lemma. | No Lean theorem establishes the arithmetic inputs or the unbounded sequence. |

### Original cycle 1 briefs

1. **Rank retention.** Identify the missing uniform step for C14.70. Read research/chapter14/ROADMAP.md and research/signed/retention/README.md at the current main SHA. Replay the ten fibres for k = 1 through 12 and account for the repeated pairs of rows. Write down exactly what C14.69, C14.71, C14.72 and C14.73 imply about rational rank and full weight. State a sufficient lemma for unbounded k, then either justify it or isolate the first unsupported implication. Return a dependency table, replay log and a proposed next test. Additional finite fibres alone cannot close C14.70.
2. **Excess comparison.** Audit when the algebraic and analytic excesses use the same set of primes. Compare C14.60–66 with C14.78–79 and replay research/signed/lowerreview/check.sh. Trace the 6838 example back to the stated inputs. Return a table of hypotheses, including additive contributions and omitted primes, and the first case for which equality needs another argument. Keep internal review distinct from outside validation.
3. **Family boundaries.** Determine what the two finite examples actually establish about simultaneous excess three. Read C14.74–77, research/signed/excessone/README.md and research/signed/sectiondivision/README.md. Separate the original prime triples from the larger family. Return an implication diagram, a check of both example scopes and a precise remaining question for unbounded weights. Record any dependence on a period or full-image assumption.
4. **Formal scope.** Audit the formal inputs cited in Chapter 14. Trace C14.5 and C14.13 to their Lean statements, then compare their hypotheses with those used in C14.70–73. Return a declaration-to-claim map, one candidate lemma statement and a list of arithmetic inputs that remain external. Do not promote a finite check or a conditional implication to a formal proof of the sequence problem.

## Cycle 2 results · 2026-12-28 UTC

Reviewed base `66c214da9de19b35d6b8de25944065587bdbbb7b`. The coordinator incorporated Chapter 18 at `e472897` before editing the shared registers. See the [replay commands](../../CHECKS.md#chapter-14--cycle-2).

| Task and commit | Evidence | Limit |
|---|---|---|
| 1 · [Rank retention](rank2/README.md) · `13878aa` | C14.82–83. At $k=1$ the screen over $0≤j≤30000$ certified 27 supports. All 162 pairs agreed with elimination. Deleting one prime per octic suffices under the component hypotheses. | 19 exact ranks of two. Eight Selmer dimensions of four leave rank open. The partial factorizations can miss supports. |
| 2 · [Excess comparison](comparison2/README.md) · `ce33333` | C14.80–81. With matching full sets and the signed inequality, excess one forces equality even below the prime count. At 1474 and 6838 the ordinary dimensions are 0 and 2, but the rational unramified dimensions are both 1. | Research proof using external parity, period and Fitting results. The next possible gap is two. |
| 3 · [Family boundaries](family2/README.md) · `82953a1` | C14.84. Four control trits are 1, 1, 2, 0. The first triple needs raw indices 6 and 10 in layers 2 and 3. | The direct budget exceeds 574 trillion updates. Neither target trit has been evaluated. |
| 4 · [Formal scope](formal2/README.md) · `0b7bcb2` | C14.85. Lean proves the numerical boundary and a counterexample at one more prime for every minor size. | Matrix rank, Selmer comparison and specialization remain inputs. |

**C14.70 stays open.** The new rule chooses which minor to test. Producing unbounded marks with both the requisite support and a nonsingular minor remains the missing step.

### Original cycle 2 briefs

1. **Rank retention.** On one explicit C14.73 progression certify the four forced primes and look for four distinct residual primes. Record the search cutoff, including misses. Test all six residual pairs by adjoining each to the forced block. Compare with the Schur complement in [task 1](rank1/README.md). Separate finding support from proving a surviving pair for unbounded marks.
2. **Excess comparison.** Keep 6838 as a positive control. For matching full sets and analytic excess one, investigate the case where the ordinary dimension does not exceed the prime count. Test the rational unramified group before inferring equality. Report any missing image or local hypotheses.
3. **Family boundaries.** For the smallest archived original triple, bound the precision and cost needed to detect the coefficient at $H+3$ in both signs. Check the extraction on the two larger-family controls first. Record the period input and distinguish insufficient precision from a zero coefficient.
4. **Formal scope.** Formalize the [conditional dimension lemma](formal1/README.md#one-candidate-lemma-for-the-rank-test) on natural numbers. Test the boundary $g=b+2$ and show why $g=b+3$ alone does not suffice. Keep matrix rank, specialization and analytic transfer as supplied inputs.


## Cycle 3 results · 2026-12-28 UTC

All four assignments started at fetched `36a6a103c44a2a9a380b4c3952a7710a1698dd97`.
See the [combined replay](../../CHECKS.md#chapter-14--cycle-3) and the [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Task and commit | Result | Scope |
|---|---|---|
| 1 · [Fixing a second pair](rank3/README.md) · `aca65b8` | C14.86. After fixing 71 and 419 as well, the screen over $0≤i≤30000$ certified 16 supports. Ten give rank two and six give Selmer dimension four. | The cases at 12334 and 17306 have the same weight 16 and split $2+2$ but different Selmer dimensions. Partial factorization can miss supports. |
| 2 · [Excess two](comparison3/README.md) · `d86533c` | C14.87. At conductor 4720 the two full weights are one and both signed degrees are three. The rational unramified dimension is two. | The example gives equality. The possibility of a strict gap remains open. |
| 3 · [Degree-four tests](family3/README.md) · `7aa2271` | C14.88. The direct moment and lower prefix tests agreed on all four controls. The direct budget fell to 239,341,095,227,664 updates. | Neither target trit on the first triple was evaluated. The lowered level still has over $5·10^{22}$ Manin edges. |
| 4 · [Deleting coordinates](formal3/README.md) · `c142d5b` | C14.89. Lean proves the projection criterion for a supplied radical plane and checks both orders of each support choice. | The Tate calculation, section supports and matrix interpretation remain external. |

**C14.70 remains open.** Prescribing a successful pair increases the forced rank by two and the number of prescribed primes by two. The residual sieve bound stays at 24. The matched examples show why controlling the remaining prime count and weight alone does not certify the final minor.

### Original cycle 3 briefs

1. **Rank retention.** Compare $j=6313$ and $6847$ on the fixed progression. Express the surviving cross-octic entry using the four forced primes and one retained prime on each side. Identify which local data can be fixed in advance. Test whether forcing another pair merely moves the same support problem to the remaining factors. Record any search limits and failed cases.
2. **Excess comparison.** At full analytic excess two with matching sets, test the C14.80 dichotomy on a concrete example. Certify the image, both weights and the rational unramified group independently of the desired equality. Keep 1474 and 6838 as controls. Distinguish a missing certificate from a strict gap.
3. **Family boundaries.** Seek a cheaper degree-four test on the first original triple. Compare a lower-level computation and direct moment extraction with the C14.84 budget. Reproduce the zero and nonzero controls and state which period and precision hypotheses survive any shortcut.
4. **Formal scope.** Formalize the linear algebra step of C14.83. Under a two-dimensional radical hypothesis relate nondegeneracy on the retained coordinates to injectivity of projection on the deleted pair. Test opposite and same-octic deletions. Keep the section and Tate inputs external.

## Cycle 4 results · 2026-12-28 UTC

The four assignments began at fetched `9d9c92b8d38f5128412706124c38d364ac037da8`.
Integration includes Chapter 18 cycle 30 at `cf26492`. See [checks and limits](../../CHECKS.md#chapter-14--cycle-4).

| Task and commit | Result | Remaining limit |
|---|---|---|
| 1 · [Independent descent](rank4/README.md) · `9efa5c9` | C14.90. The sections are independent modulo doubles on both weight-16 controls. Rank is at most two plus the 2-rank of a specified cubic ray class group. | Both 512 MB PARI attempts exhausted the stack. The ray class ranks are unknown. At 17306 the interval remains 2–4. |
| 2 · [Excess two without ordinary classes](comparison4/README.md) · `5deb3d7` | C14.91. At $t=-2661$ the ordinary rational 3-Selmer group vanishes, but two transferred classes span the unramified group. Both weights are 28 and both signed degrees are 30. | The layer-four primitive valuation 50 alone is inconclusive. Equality here uses the parent at 4528 and external arithmetic inputs. |
| 3 · [Minimum conductor](family4/README.md) · `ec56051` | C14.92. Of 89 weight-one triples through the archived cutoff, $(13,227,1423)$ minimizes the conductor. Independent reverse enumeration agrees. | The direct budget still exceeds one trillion updates. Both degree-four trits remain unknown. |
| 4 · [All two-coordinate deletions fail](formal4/README.md) · `1fa50eb` | C14.93. Ten distinct radical vectors suffice to force degeneracy. Lean checks the four-dimensional zero pairing. | Identifying the radical and lifting the residual vectors in C14.86 require arithmetic and block calculations outside this proof. |

**C14.70 remains open.** A failed minor cannot distinguish extra rational points from nontrivial 3-torsion in the Tate–Shafarevich group. The independent bound identifies a sufficient test, but it has not certified rank two at 17306.

### Original cycle 4 briefs

1. **Rank retention.** On the six-prime progression compare the two weight-16 controls using a rank bound independent of the obstruction matrix. Can a second descent distinguish extra rational points from extra Selmer classes at $i=17306$? Record model sizes, certification limits and inconclusive results. Keep the question at unbounded marks separate.
2. **Excess comparison.** At excess two, derive necessary conditions for a vanishing rational unramified group. Try the primitive Fitting bound at the first layer where all marked local obstructions die. Test the case with ordinary dimension at most the prime count and no visible unramified section. Separate an actual vanishing certificate from absence of known points. Use 4720 as a positive control.
3. **Family boundaries.** Search for smaller conductors within the original triple conditions at weight one. State the cutoff and justify every local condition. Compare the best certified candidate with the C14.88 budget before attempting both signed moments. Keep the larger-family controls separate.
4. **Formal scope.** Extend C14.89 to the failure case. Show that more than nine radical vectors prevent a nondegenerate restriction after two deletions. Check a four-dimensional example and state which arithmetic inputs would be needed for the weight-16 controls.

## Cycle 5 results · 2026-12-28 UTC

All four assignments began at fetched `9bbacc3f80a0f0da3b9930f557f477ace2288886`.
See the [combined replay](../../CHECKS.md#chapter-14--cycle-5) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Task and commit | Result | Limit |
|---|---|---|
| 1 · [Real signs and local square classes](rank5/README.md) · `d31b2dc` | C14.94. The two real places add at most one to the ordinary 2-rank. The extra dimension occurs at $s=2$ and a separating unit rules it out at $s=6$. The dyadic test also factors out the even-root prime. | Local classes matched at 12334 and 17306. The global class and signature tests on those cubics remain open. |
| 2 · [Equal Selmer dimensions, different ranks](comparison5/README.md) · `aff0221` | C14.95. At $75/47$ and $-171/70$ the projection rank is one and the ordinary 3-Selmer dimension is two. Rational ranks are zero and two respectively by separate certificates. | Both have full weight 28 and signed degrees 30. The comparison uses the conductor-4528 parent and external arithmetic inputs. |
| 3 · [Streaming the signed moments](family5/README.md) · `db0209e` | C14.96. All 432 control entries match. At the minimum, a 32,768-term prefix and five high blocks check the generator. A single-process estimate is about 1.3 years, mostly generating coefficients. | The estimate depends on the implementation and machine. Neither degree-four trit at the minimum was computed. |
| 4 · [Kernel lift](formal5/README.md) · `c80febb` | C14.97. Lean lifts four residual coordinates into the radical and applies C14.93 with nonzero coupling in the control. | The pairing laws, block compatibility, inverse and zero Schur identity remain inputs for 17306. |

**C14.70 stays open.** The new pair shows why identical ordinary and signed Selmer dimensions alone cannot determine rational rank. At the weight-16 control 17306 the certified rank interval remains 2–4.

### Original cycle 5 briefs

1. **Rank retention.** Separate the real-sign contribution to the C14.90 ray class bound from the ordinary cubic class group. Test the necessary unit signatures and the local square classes on a tractable smaller Hesse control first. State which certificates scale to 12334 and 17306. Keep any heuristic class estimates separate.
2. **Excess comparison.** Vary the specialization from the 4528 parent while preserving the local identification of the unramified group. Compare the two local projections in C14.91 with a case of lower projection rank. Record what this determines about ordinary Selmer and what further evidence would certify rational rank.
3. **Family boundaries.** On the C14.92 minimum, design a bounded-memory moment computation. Verify a short block against the existing coefficient generator and recover both larger-family controls. Measure coefficient generation separately from accumulation and give a realistic full-run estimate before scaling.
4. **Formal scope.** Formalize the kernel lift used at 17306. Given an invertible forced block and a zero Schur complement, construct an injection from the four residual coordinates into the radical. Combine with C14.93 and check a nonzero coupling block. Keep the GP data and arithmetic identification external.

## Cycle 6 results · 2026-12-28 UTC

The four assignments began at fetched `c2027239c567e188e245f9e985e1a7eea5f11015`.
See the [combined replay](../../CHECKS.md#chapter-14--cycle-6) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Task and commit | Result | Limit |
|---|---|---|
| 1 · [Dyadic prime](rank6/README.md) · `8012786` | C14.98. A totally positive generator shows that the even-root prime is a double in all four ray groups. All four characters survive at $s=2$, all eight at $s=6$. | The two large character counts remain unknown. This local test does not improve the rank bound at 17306. |
| 2 · [Zero projections](comparison6/README.md) · `b96257e` | C14.99. An auxiliary point at $-75/11$ distinguishes ordinary 3-Selmer dimensions two and four. Independent points prove ranks two and four at $69/38$ and $4815/176$, respectively. | Both curves have full weight two and signed degrees four. Varying the second mark while retaining the required local data remains open. |
| 3 · [Cache comparison](family6/README.md) · `ba38dbd` | C14.100. The extra cache saved 14,798 trace calls on spaced samples and none on five adjacent blocks. Both strategies reproduced 432 control entries and survived cold restarts. | Keep the dense cache for now. A full sequential run still looks like a year or more on one process. Neither minimum-conductor moment was computed. |
| 4 · [Concrete matrices](formal6/README.md) · `5b9c731` | C14.101. Lean proves every two-coordinate deletion fails at 17306 and checks a nonzero Schur entry at 12334 for the supplied matrices. | The extraction, translation and arithmetic identification remain external. |

**C14.70 stays open.** The auxiliary point gives a way to test an obstruction without already knowing the rational rank. The rank-two witness has bounded weight. The separate weight-16 control at 17306 still has rank in 2–4.

### Original cycle 6 briefs

1. **Rank retention.** Test whether the even-root dyadic prime survives modulo doubles in the ray group, starting with the two small controls. Compute which quadratic characters remain after imposing its local condition. Separate class group certification from tests that can work on the large cubics without a full group computation.
2. **Excess comparison.** Seek a projection of rank zero from the same 4528 parent. With two split marks, identify the obstruction that distinguishes ordinary dimensions two and four. Use the existing rank-one and rank-two projections as controls and record cutoffs and inconclusive cases.
3. **Family boundaries.** Reduce the repeated cost of large-prime traces in the C14.96 stream. Compare two bounded cache strategies on identical windows and both controls, counting calls, peak memory and elapsed time. Include a restart test. Require a new cost estimate before any full moment run.
4. **Formal scope.** Connect the lift theorem to a finite matrix example with six forced and four residual coordinates. Check the zero Schur identity from supplied entries, including the change to compatible bases if required. Use 12334 as a negative control and keep the arithmetic identification external.

## Cycle 7 results · 2026-12-28 UTC

All four assignments started at fetched `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`.
See the [combined replay](../../CHECKS.md#chapter-14--cycle-7) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Task and commit | Result | Limit |
|---|---|---|
| 1 · [Local solubility](rank7/README.md) · `a95d7f2` | C14.102. All ray characters give locally soluble coverings on the four controls. At $s=2,6$ the 2-Selmer dimensions are four and five. The pairing gives rank upper bounds two and three. | Two independent points were verified on each. The ray group at 17306 is still unknown. |
| 2 · [Varying the second mark](comparison7/README.md) · `827721f` | C14.103. For each fixed $k≥0$, the specified weight-$3^k$ Frobenius conditions with two zero projections and a nonzero auxiliary test have prime density $3^{-k-4}$. | Exact split support was verified for $k=0$ through $12$. Eight of the thirteen targets have rank zero. |
| 3 · [Grouping large primes](family7/README.md) · `cd2f3e5` | C14.104. Grouping large primes saved 14,065 of 2,000,282 trace calls on two sequential spans at the minimum. Both schedules reproduce all 432 control entries. | The two spans do not give the minimum's moments. |
| 4 · [Positive control](formal7/README.md) · `bb44c9e` | C14.105. Lean proves rank two for the supplied reduced matrix at 12334 and checks an inverse after deleting $A_2,B_2$. | The application of C14.85 assumes the comparison of ranks and the arithmetic inputs. |

**C14.70 remains open.** Prescribing the two prime conditions does not control additional split primes or produce independent rational points for unbounded weights. The separate weight-16 control at 17306 still has rank in 2–4.

### Original cycle 7 briefs

1. **Rank retention.** Test whether the surviving ray characters on the small controls yield everywhere locally soluble 2-coverings. Compare the resulting independent upper bounds with explicit points. Identify which local or global information would still be needed at 17306.
2. **Excess comparison.** For the common mark 401, ask whether the auxiliary point can give a nonzero entry at primes of arbitrarily large splitting weight with both old projections zero. Separate conditions on the prime from existence of a specialization with precisely the required split set and independent points. Record the first missing implication.
3. **Family boundaries.** Test a schedule grouping indices by large prime factor against ordinary descending order, preserving exact Horner rounding. Measure trace reuse on representative sequential spans and verify both controls. Give a bounded memory and I/O budget before any full run.
4. **Formal scope.** Complete the positive 12334 control by certifying the rank of its reduced matrix and a successful deletion from the supplied entries. State precisely how the resulting minor feeds C14.85 and leave the arithmetic inputs external.

## Cycle 8 results · 2026-12-28 UTC

The 28 December proposal changed the priority to testing the fixed pair on the original parent line. All four assignments began at fetched `f4711f55c852cbb5c566cda2b901262e8594cd53`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-8) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Revised assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Allow three B-side factors](rank8/README.md) · `2bbeae5` | C14.106. One corrected cubic residue matched 45 full matrices. Thirty certify rank two, including six of eight held-out supports. The largest success has $H=3^{45}+7$. | The raw entry misclassified 14. Failure leaves 3-Selmer dimension four and rational rank unresolved. |
| 2 · [Audit the digit lift and transfer](comparison8/README.md) · `bc28366` | C14.107. Both progressions are admissible. A refinement fixes $H=3^k+3$ for distinct prime values. GP independently checked all twenty residual primes, local data and sections on ten fibres. | Schinzel’s Hypothesis H would give the required prime pairs. Admissibility alone does not. |
| 3 · [Replay and extend the proposal](family8/README.md) · `1503f37` | C14.108. All 318 steps of the nine supplied certificates passed. A separate GP search reached $k=60$ at $j=13131$. The separate trace model gives exactly 505,707,366,781 calls including the prefix. | The ten examples use C14.71 and level-32 transfer. No full minimum moment was evaluated. |
| 4 · [Formalize the fixed block](formal8/README.md) · `43769a7` | C14.109. Lean verifies invertibility up to scaling, the corrected entry criterion and conditional rank conclusions on four and six primes. | The arithmetic comparison, rank of a containing matrix, basis identification and transfer remain external. |

**C14.70 stays open.** For $A_h=11p$ and $B_h=23q$, omitting $p,q$ leaves the fixed invertible pair. For $B_h=23bcd$, omitting $p,d$ leaves one corrected entry to test. Fixing two successful roots in advance returns to simultaneous primality for the two remaining quotients. Allowing the factors to vary requires control of that entry. If $p$ is composite, a congruence on its product alone cannot guarantee the desired weight.

### Original cycle 8 briefs and deferred work

The original rank, 401 and 12334 tasks remain available. The family task now has exact whole-pass call counts and both control counts. Timing by prime size and a cache benchmark remain separate follow-ups.

1. **Rank retention.** At $s=6$, try to exhibit a third independent point by searching the residual covering classes after the pairing test. Record the search bounds, the map to the curve and an independence check. Separate any parity assumption from point evidence.
2. **Excess comparison.** For the two prescribed marks in C14.103, analyze the remaining quartic factor after imposing the congruences. Test whether local conditions can force it to be nonsplit when prime. Isolate the needed sieve or prime-value hypothesis and keep rank attainment separate.
3. **Family boundaries.** Profile the remaining trace calls by prime size and cofactor on sequential spans. Bound the savings from perfect reuse across tiles before committing to a larger cache. Compare against the measured costs and reproduce both controls.
4. **Formal scope.** For the supplied 12334 system, give a Lean certificate for the full image dimension using the forced inverse and the reduced basis. Connect this dimension directly to C14.85 and list the remaining external arithmetic assumptions.

## Cycle 9 results · 2026-12-28 UTC

All four assignments began at fetched `7372effe6c87ccaac31746e43c591b24042dd3a3`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-9) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Five B factors](rank9/README.md) · `d7be74b` | C14.110. Three variable lifts and a fourth evaluation row recovered all eight full ranks. Four supports certify rational rank two. At target 30 the successful case has weight 205,891,132,094,660. | The other four have 3-Selmer dimension four. The partial factorization screen can miss supports. |
| 2 · [Second-prime density](comparison9/README.md) · `4ddb4d7` | C14.111. With root 35 at 61, primes admitting a successful B root have density $2/9$, or $1/18$ when also 5 modulo 9. The choice 311 gives exact rank two at $H=3^k+5$ for $k=1,30,60$. | Density concerns the choice of a prime. Simultaneous primality of the remaining quotients is still open. |
| 3 · [Binary sieve](family9/README.md) · `22b1df4` | C14.112. For each fixed target, varying both numerator and denominator gives infinitely many parent-line parameters with at most 14 distinct residual primes and rank in 2–14. Five worked cases force weight independently of quotient primality. | Internally reviewed research argument. The earlier bounds 24 and 41 count multiplicities in different parameter ranges. No even-support or maximal-rank guarantee follows. |
| 4 · [Scaling invariance](formal9/README.md) · `c3638d1` | C14.113. Lean proves the corrected test invariant under independent unit scalings and verifies success at $j=457$ and cancellation at $j=3960$. | Extraction, transcription, descent and arithmetic comparison remain external. |

**C14.70 stays open.** An even number of residual primes allows a maximal minor. Its determinant still depends on mutual evaluations. The two worked cases with two residual primes per octic have different Selmer dimensions. The finite examples and prime densities do not yet control this determinant for unbounded weights.

### Original cycle 9 briefs

1. **Rank retention.** Allow five distinct factors of $B_h/23$ with $A_h/11$ prime. Derive a four-coordinate test after eliminating 11 and 23 and omitting one prime per octic. Compare it with full matrices on held-out supports, including cases where individual entries cancel.
2. **Existence.** Fix a B-side prime and root as in C14.106. Determine which Frobenius conditions on a second B-side prime force the corrected residue to be nonzero. Check compatibility with the exact-weight progression. Separate prime density from the remaining factorization requirements.
3. **Weight without a prime quotient.** Force a high-weight divisor of $A_h$ directly as in C14.73. Determine which residual support sizes can still admit the required minor and compare the best available sieve bound with that requirement. Give a worked case and identify the first missing implication.
4. **Formal scope.** Bridge C14.106 and C14.109 by proving invariance of the corrected nonzero test under independent row and column scalings. Check a supplied successful case and a cancellation case against GP entries, keeping the descent inputs external.

## Cycle 10 results · 2026-12-28 UTC

All four assignments began at fetched `10d3a1ec2ba208e1b738b36e845e1be25e8efe46`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-10) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Mixed residual supports](rank10/README.md) · `ac781da` | C14.114. After a valid omission per octic, remove any one reduced column and round the rectangular rank up to even. Four supports with six or eight residual primes passed 50 deletion checks. Two certify rank two. | An exponent divisible by three can invalidate the omission. The two failures leave rank in 2–4. |
| 2 · [Fourth-prime density](comparison10/README.md) · `1cf732d` | C14.115. With a nonzero first pivot, fourth primes admitting a successful B root have density $2/9$. For the chosen triple a subclass of density $4/27$ allows exact weight $3^k+7$. Full matrices certify rank two at $k=1,30,60$. | Prime densities do not control simultaneous primality of the two remaining values. |
| 3 · [Weighted sieve audit](family10/README.md) · `15945de` | C14.116. An exact integral enclosure puts the sufficient threshold below 11.794. For each fixed target the binary sieve gives infinitely many rational parent parameters with rank in 2–12 and zero excess. | Internal research argument using external sieve and transfer theorems. Only the numerical inequalities are machine checked here. |
| 4 · [Second elimination](formal10/README.md) · `a44fc27` | C14.117. Lean verifies the pivot and no-pivot cases up to scaling, including rank four at $(30,11295)$ and rank two at $(3,11086)$ for the reduced matrices. | Choosing the pivot, transcribing the entries and identifying the arithmetic matrix remain external. |

**C14.70 stays open.** The sieve now leaves at most twelve distinct residual primes. Even support would allow the final minor to have order at most ten. Obtaining that parity and a nonzero determinant together for unbounded marks remains the gap. The [signed count](family10/README.md#primitive-ratios-and-the-parity-gap) concerns the radical of the residual product.

### Original cycle 10 briefs

1. **Rank retention.** For mixed residual supports after four forced marks, recover the full rank using only the retained rows and all but one retained lift. Test the rule at six and eight residual primes, including failures, and state which multiplicities permit omission.
2. **Existence.** Fix three B roots with a nonzero first pivot in C14.110. Determine the density of fourth primes admitting a successful completion using the adjusted cocycle of C14.111. Check compatibility with prescribed weight and identify the remaining specialization problem.
3. **Sieve review.** Independently audit C14.112 against the general weighted sieve hypotheses, including the numerical threshold and reduction to primitive ratios. Test whether the integral bound in the sieve theorem improves 14. Determine what additional distribution information would control parity of distinct support.
4. **Formal scope.** Prove the second elimination step of C14.110 in Lean for the four-coordinate alternating block, including the case of no pivot among the first three coordinates. Check supplied examples of success and cancellation.

## Cycle 11 results · 2026-12-28 UTC

All four assignments began at fetched `b469aa82e21e9f538d00d477becc26eb09d91b5b`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-11) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Missing columns](rank11/README.md) · `8f77bc4` | C14.118. One missing column worked in 36 placements at ten and twelve residual primes. Two missing columns gave an exact rank in 67 of 146 placements. | Identical observed arrays occur at full ranks ten and twelve with different prime labels. |
| 2 · [Rank increases](comparison11/README.md) · `4da525f` | C14.119. The density of primes admitting a rank increase depends on the reduced nullity. Three new rows complete a zero block of size three. Full rank eight gives rational rank two at $H=3^k+9$ for $k=1,30,60$. | Counting primes and counting individual roots give different probabilities. Finding the remaining prime pair for unbounded targets is open. |
| 3 · [Parity correction](family11/README.md) · `fc7c3e0` | C14.120. The sieve gives infinitely many primitive parameters per fixed target with at most twelve residual factors counted with multiplicity. Outside negligible sets, the parity changes only for an exponent two on exactly one side. | The middle range of square divisors and two restricted signed sums remain uncontrolled. The rank ceiling stays at 12. |
| 4 · [Rounding in Lean](formal11/README.md) · `b4e5814` | C14.121. Lean proves the one-column inequalities separately from even-rank rounding and verifies the supplied rectangular ranks two and three. | Evenness of the completion, elimination, transcription and arithmetic identification remain external. |

**C14.70 stays open.** The [signed estimate](family11/README.md#the-missing-signed-estimate) would give a positive share of even supports. A nonzero determinant on suitable specializations is a separate requirement. The counts for a fixed block do not show that both conditions occur together.

### Original cycle 11 briefs

1. **Rank retention.** Test the rectangular rank rule at ten and twelve residual primes, including singular examples. Determine whether two missing columns can ever be handled with the same information. Give sufficient conditions or indistinguishable controls.
2. **Existence.** For an arbitrary fixed reduced block, compute the density of B primes admitting a root that raises its rank by two. Use the joint translations of the radical classes, include a block without a pivot and distinguish counting primes from counting roots.
3. **Parity.** In C14.116 isolate the signed sums that would give even distinct support with positive relative frequency. Compare parity before and after removing repeated prime factors, bound the contribution from the square divisors accessible at the proved level and identify the remaining range. Keep determinant nonvanishing separate.
4. **Formal scope.** Formalize the rounding argument in C14.114, separating the one-column rank inequalities from the even-rank hypothesis. Verify a successful and a singular mixed example from supplied rectangular entries and record any external rank calculations.

## Cycle 12 results · 2026-12-28 UTC

All four assignments began at fetched `e6419552126ddee2522d81a361bdd2993674d310`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-12) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Completion ranks](rank12/README.md) · `ab99b6b` | C14.122. With $h>0$ unseen columns, $h-1$ additional lifts always suffice and can be necessary. The adaptive order used 41 lifts against 45 on eight controls. | The interval describes alternating matrices. Realization with fixed prime labels is separate. |
| 2 · [Nullity distribution](comparison12/README.md) · `72d3c4a` | C14.123. Sampling pairs uniformly or eligible primes followed by uniform roots gives the same limiting nullity law. Preferring a rank increase changes the law. | The last prime bound goes to infinity first. Neither a common cutoff nor residual factorization is covered. |
| 3 · [Cofactor determinant](family12/README.md) · `4687720` | C14.124. Grouping slopes modulo the cofactor reduces the upper endpoint for the unresolved repeated prime from exponent 7/2 to 3 up to logarithms. | The unsigned estimate leaves both signed sums open. |
| 4 · [Two hidden columns in Lean](formal12/README.md) · `17bcc1b` | C14.125. Lean verifies determined ranks two and four, and identical observations allowing both ranks. | Normalized four-coordinate blocks only. Arithmetic transport is external. |

**C14.70 remains open.** A positive probability for a nonsingular block before imposing the residual factorization does not supply even support and maximal obstruction rank on the same sifted parameters. The rational rank ceiling stays at twelve.

### Original cycle 12 briefs

1. **Rank retention.** Generalize C14.118 to several unseen columns. Identify the exact interval of completion ranks and determine how many further lifts suffice to certify or exclude maximal rank. Test an adaptive choice on the mixed controls and record a worst case.
2. **Existence.** Starting from the independent rows of C14.119, determine the distribution of the final nullity when several new B primes and roots are chosen successively without requiring a rank increase at each step. Compare prime and root sampling, state the order of limits and test explicit controls. Keep the factorization of the residual quotients separate.
3. **Parity.** Audit the multiplicity cutoff and uniform twist count of C14.120. In the middle range, test whether summing over the cofactor or exploiting the octic structure improves the bound. Give explicit intervals and keep unsigned square counts separate from the signed cancellation needed for even support.
4. **Formal scope.** Formalize the two-missing-column criterion of C14.118 on a tractable alternating block. Certify both a determined case and two completions with identical observations but different ranks. List the assumptions needed to transport this to the arithmetic matrices.

## Cycle 13 results · 2026-12-28 UTC

All four assignments began at fetched `3e2ae8daccc42037eb7194a9ca3a145a31d41815`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-13) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Optimal queries](rank13/README.md) · `ca064e7` | C14.126. The projection test is necessary and sufficient for fixed queries. Adaptive decisions save one worst-case lift in 95 of 338 archived starts. | The adversary can choose any alternating completion. Arithmetic realizability may constrain the answers. |
| 2 · [Two simultaneous primes](comparison13/README.md) · `58d9234` | C14.127. The two-step nullity law holds on average at equal cutoffs under C14.119, using an unconditional almost-all-fields estimate. | The equal-cutoff estimate for every first history uses GRH. Residual factorization remains open. |
| 3 · [Projective collisions](family13/README.md) · `a6bf9c8` | C14.128. The upper endpoint for the remaining double prime falls to $X^3(\log X)^{1/2+\epsilon}$. The largest power loss in the separate counts is $2/3$. | The joint square test still allows one pair per large root class. The signed estimate is missing. |
| 4 · [Four free coordinates in Lean](formal13/README.md) · `db04ce2` | C14.129. Lean certifies ranks zero, two and four and proves that even adaptive strategies need three columns in the worst case. | The coordinates belong to the free block. A change of basis can mix the available arithmetic queries. |

**C14.70 remains open.** The averaged argument samples primes and roots before imposing the factorization of the two octic values. It gives no joint guarantee of even support and maximal obstruction rank on the sifted pairs. The rank ceiling remains twelve.

### Original cycle 13 briefs

1. **Rank retention.** For a partial rectangle in C14.122, determine the least number of further coordinate lifts sufficient in the worst case. Is the projection test necessary for a fixed query set? Compare adaptive and fixed strategies exhaustively on small blocks and revisit the eight mixed controls.
2. **Existence.** For two added B primes, quantify the uniformity needed to replace the iterated limits in C14.123 by growing simultaneous bounds. Track field degrees, ramification and discriminants. Give a provable range of separated cutoffs and distinguish any conditional improvement. Test equal windows without assuming independence.
3. **Parity.** Independently audit C14.124. For cofactors above $X^2$, test whether counting occupied root classes across cofactors or exploiting the two octics together can save a power. Record the exact loss and the signed estimate still needed if the method stalls.
4. **Formal scope.** Extend C14.125 to the free alternating block on four unseen coordinates from C14.122. Certify ranks zero, two and four and an explicit worst case for coordinate queries. Separate basis changes and arithmetic assumptions from the finite argument.

## Cycle 14 results · 2026-12-28 UTC

All four assignments began at fetched `b14612eed364c772da6818fade787834ab8d18c2`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-14) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Adaptive savings](rank14/README.md) · `8351713` | C14.130. The maximum gap is unbounded across alternating matrices. A saving of two first occurs in size twelve, with seven fixed queries versus five adaptive. | No archived arithmetic start tested here saves two. |
| 2 · [Simultaneous prime paths](comparison14/README.md) · `d3c28b9` | C14.131. At a common cutoff $X$ the whole nullity path follows the limiting chain up to vanishing total variation error when $\log(t+1)=o(\sqrt{\log X})$. | Uses C14.119 with fixed starting data. Exact residual support is unconstrained. |
| 3 · [Balanced square count](family14/README.md) · `995db99` | C14.132. Counting the cofactor and square together saves a factor $X^{16/45}$ on average over specified additive shifts. | At zero shift the sieve upper bound matches the guaranteed mass. The missing discrepancy and signed sum remain open. |
| 4 · [Adaptive strategy in Lean](formal14/README.md) · `1fc40c2` | C14.133. Lean proves three adaptive versus four fixed queries for the six-coordinate Pfaffian test. | The determinant identity and arithmetic transport are external. |

**C14.70 remains open.** Sampling a long sequence of primes before prescribing the residual octic factorization leaves the joint arithmetic problem unresolved. The rank upper bound on the sifted family stays at twelve.

### Original cycle 14 briefs

1. **Rank retention.** Determine how large the gap between fixed and adaptive worst-case costs in C14.126 can be. Give a bound in terms of the dimension and coordinate multiplicities of the projected space. Find or exclude savings of two in small realizable matrix states and test the archived controls with more hidden columns.
2. **Existence.** Audit the cyclic cubic reduction in C14.127. Extend the equal-cutoff argument to any fixed number of B primes by tracking which varying primes ramify in each inducing field and bounding the multiplicity of exceptional histories. Compare with a three-step equal-window control and keep exact support separate.
3. **Parity.** Audit the collision estimate in C14.128 and focus on the worst range near $w=X^{8/3}$. Test a joint count of cofactor and repeated prime using the square congruence or an average over twists. State the gain over the trivial pair count and the signed estimate still needed.
4. **Formal scope.** Formalize the first strict adaptive saving of C14.126 for the six-coordinate support-four case, or a self-contained finite reduction to it. Exhibit the fixed-query obstruction and the adaptive strategy. Specify which changes of coordinates preserve the query model.

## Cycle 15 results · 2026-12-28 UTC

All four assignments began at fetched `b760d5453bd9503b6c3511f47042190de7446653`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-15) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Arithmetic realization](rank15/README.md) · `4781a1c` | C14.134. The maximum saving is two at sizes 12, 14 and 16. An eighteen-prime rank-two example gives a size-twelve start costing seven fixed or five adaptive lifts. | The costs allow all alternating completions. Both omitted primes were verified for one example. |
| 2 · [Endpoint law](comparison15/README.md) · `08205bb` | C14.135. At matching parity the limiting full-rank probabilities are 63.90% under either uniform rule and 69.04% when preferring a rank increase. | The endpoint estimate requires $t\to\infty$ and $t\log X=o(X^{1/7777})$. No conditioning on residual factorization. |
| 3 · [Fourier blocks](family15/README.md) · `d888d66` | C14.136. At zero shift a five-column determinant controls any one block of up to $T^{7/5-\delta}$ modes per prime at the balanced scale. | Summing all remaining blocks loses the saving. The signed estimate is still missing. |
| 4 · [Projective plane in Lean](formal15/README.md) · `932fa9c` | C14.137. Six weight-three lines cover every reply center. No line has weight four. Lean also verifies the quotient witnesses. | Minimax, coordinate transport and the arithmetic example are external. |

**C14.70 remains open.** The endpoint probabilities concern the prescribed block before specialization. The [conditioning requirement](comparison15/README.md#conditioning-on-residual-factorization) and [high frequencies](family15/README.md#outstanding-estimate) describe two distinct obstacles. The rank ceiling for the unbounded-weight sifted family stays at twelve.

### Original cycle 15 briefs

1. **Rank retention.** Optimize the adaptive saving at fixed matrix size under C14.130. Determine the largest gap in size twelve, or give certified upper and lower bounds. Test whether a gap of two occurs in larger arithmetic rectangles with explicitly verified omissions.
2. **Existence.** Audit the uniform character bound and exceptional histories in C14.131. For growing lengths of matching parity, compute the limiting full-rank probability for each rule and bound convergence from fixed starting data. Compare with finite equal-window paths. State what is missing to condition on residual factorization.
3. **Parity.** Check the gap argument of C14.132 and attack the zero-shift discrepancy directly. Separate low and high frequencies of the square congruence, give a provable range of savings and quantify the outstanding estimate at the balanced scale. Preserve the signed correction.
4. **Formal scope.** Formalize the projective-plane step in the size-twelve example of C14.130. Certify the coverage by lines of weight three and exclusion of weight four, and identify the minimax and coordinate assumptions required to infer the query gap.

## Cycle 16 results · 2026-12-28 UTC

All four assignments began at fetched `18591e11f15d0d014a2f528163273269d5f95118`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-16) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Query gaps and higher mark](rank16/README.md) · `e74cfae`, `8688f4a` | C14.138. Three and four saved lifts first occur at sizes 20 and 26. The size-twelve arithmetic gap of two persists at full weight 1,594,426 with both omissions prime. | Larger gaps are proved in the alternating completion model. |
| 2 · [Local primality factors](comparison16/README.md) · `7645d0b` | C14.139. The local multiplier depends on the prime and its root count, independently of the chosen root. The rank limits survive local reweighting for fixed denominator. | Common-height weighting is treated for fixed sample size. Actual simultaneous prime counts remain conjectural. |
| 3 · [Disjoint Fourier blocks](family16/README.md) · `f82f41d` | C14.140. A power saving holds for up to $T^{1-\eta}$ blocks of combined length at most $T^{4/3-\eta}$ per prime. | Cauchy–Schwarz on the high frequencies gives an upper bound larger than the sifted mass by a factor of order $T^{5/8}$. |
| 4 · [Kernel in Lean](formal16/README.md) · `a372fb4` | C14.141. Lean verifies the normalized kernel of the C14.134 rectangle. Any singleton omission passes the fixed projection test and every pair fails. | The game and arithmetic transport remain external. |

**C14.70 remains open.** The local ratios preserve the limiting probabilities of 63.90% and 69.04% at matching parity under the stated sampling rules. To infer existence via those probabilities one still needs control of the actual residual factorization and its correlation with rank. The sieve route still needs signed cancellation and maximal rank together.

### Original cycle 16 briefs

1. **Rank retention.** Find the smallest matrix size permitting a saving of three. Sharpen the bounds beyond size sixteen by classifying weighted projective covers or unavoidable collisions at the first drop. Test whether the size-twelve arithmetic construction survives replacing the weight mark by a higher one. Certify both omissions for any claimed example.
2. **Existence.** Audit the C14.135 endpoint extension. For a fixed number of sampled B primes, compute the local factors for simultaneous primality of the two residual octics along the induced CRT progression. Determine which depend on root choices and whether weighting by these factors preserves the rank probabilities. Separate local densities, conjectural prime counts and uniformity in the sample size.
3. **Parity.** Independently check the five-column determinant and exceptional conics in C14.136. Test whether averaging the high frequencies across input pairs or using multiple disjoint frequency blocks saves a power at zero shift. Quantify any loss relative to the sifted mass and retain the signed correction.
4. **Formal scope.** Extend C14.137 to the initial projected space in the arithmetic rectangle of C14.134. Verify the kernel parametrization after row scalings and the fixed-query projection test on the eight forms. State which game and arithmetic comparisons remain external.

## Cycle 17 results · 2026-12-28 UTC

All four assignments began at fetched `9990d6755e25d3a8f6d28c0b1ebd6e8c8ecd2ef8`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-17) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Exact support](rank17/README.md) · `0f51c62` | C14.142. A 26-prime support with two ECPP-certified omissions realizes the size-twenty start. Ten fixed or seven adaptive lifts suffice and are optimal in the alternating game. | Weight 102, obstruction rank 22, Selmer dimension four. Rational rank lies between two and four. |
| 2 · [Common height](comparison17/README.md) · `08866c3` | C14.143. The weighted endpoint limits hold for growing $t$ with $\log t=o(\log\log X)$. At numerator bound 20 billion, 458 of 706 distinct simultaneous-prime hits have a full prescribed minor. | The finite counts do not supply the uniform prime-count estimate for moving progressions. |
| 3 · [Fourier projection](family17/README.md) · `5bec335` | C14.144. Summing by residue class first removes the earlier power loss. A positive kernel gives a sufficient test on distinct values and primes. | The complete upper bound is still of order the sifted mass. The required cancellation is open. |
| 4 · [Weighted planes in Lean](formal17/README.md) · `178b909` | C14.145. Every reply center admits maximum line weight five or six in the respective constructions. Lean verifies the quotient witnesses. | Global minimax bounds and arithmetic realization are external. |

**C14.70 remains open.** The [last-coordinate test](rank17/README.md#changing-the-final-prime) suggests how to retain the saving while raising the obstruction rank to 24. The [height experiment](comparison17/README.md#finite-simultaneous-prime-counts) uses separate six-prime supports. Its 458 successes certify rank two under C14.71.

### Original cycle 17 briefs

1. **Rank retention.** Audit the secant argument in C14.138. Try to realize the size-twenty gap of three on the Hesse line. Record any restrictions on repeated projected forms, verify the observed rectangle and distinguish a prescribed block from exact support. Certify any claimed omissions.
2. **Existence.** Extend or bound the common-height reweighting in C14.139 for growing sample sizes. Account for repeated draws, small primes and the changing progression modulus. Compare rank-conditioned and unconditioned simultaneous-prime counts on a reproducible finite window with an explicit convention for overlapping histories.
3. **Parity.** Audit the disjoint-block and energy estimates of C14.140. Remove the equal-value diagonal explicitly and test whether signed correlations between blocks or an average over different octic values improve the high-frequency bound. Give the exact loss relative to the sifted mass and preserve the parity correction.
4. **Formal scope.** Formalize the two weighted plane constructions of C14.138. Verify the maximum line weights through each center and the resulting quotient witnesses. Separate the finite strategy from the lower bounds requiring the secant argument.

## Cycle 18 results · 2026-12-28 UTC

All four assignments began at fetched `58227246f24dc0c7c3be98a05bcb381645379144`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-18) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Replacement prime](rank18/README.md) · `99c19cf` | C14.146. Replacing 195997 by 228049 preserves the corrected observation and weight 102. At index 17592 the obstruction rank is 24 on 26 primes. Both omissions have ECPP certificates. | C14.71 gives rational rank two for the new example. The earlier rational rank remains between two and four. |
| 2 · [Logarithmic weights](comparison18/README.md) · `0b514bf3` | C14.147. At numerator bound 20 billion the two denominators give 458/706 and 148/219 full minors among simultaneous-prime hits. Logarithms change the locally weighted share by less than 0.017 percentage points across the four windows. | The endpoint transfer is for explicit weights. Actual prime counts in growing progressions require a relative error estimate. |
| 3 · [Fixed harmonics](family18/README.md) · `272400d` | C14.148. Ordinary shifts give cancellation in the mean and normalized shifts give a mean-square saving for sufficiently long averages. | The bounds discard the starting phase and leave the unshifted lift digit uncontrolled. |
| 4 · [Repeated forms in Lean](formal18/README.md) · `8aefebf` | C14.149. Lean verifies the kernel and weighted labels on C14.142. Exactly four omission pairs pass the projection test. No triple passes. | The game and arithmetic comparisons remain external. The new prime gives the same observed entries by the GP check. |

**C14.70 remains open.** The two 26-prime examples have different Selmer dimensions despite identical observed arrays and total weights. The separate six-prime scan gives 606 rank-two certificates among 925 distinct hits across both denominators at the larger cutoff. The smaller windows are nested and add no further hits. Neither construction establishes unbounded weight at exact rank two.

### Original cycle 18 briefs

1. **Rank retention.** Replace the final coordinate of C14.142 while preserving the eight observed zeros and pairing nontrivially with the leading radical. Verify the resulting Schur and obstruction ranks and try to certify both residual primes. Separate a prescribed full-rank block from a rank-two specialization.
2. **Existence.** Audit the growing-length height argument and the finite count of C14.143. For the unordered two-prime experiment, compare exact prime hits by rank with progression-specific logarithmic weights. Separate the effects of finite numerator size and local factors, and test a second denominator or weight target. Check overlaps explicitly.
3. **Parity.** Audit the projection and distinct-value test of C14.144. For a fixed nonzero harmonic, test cancellation of the quotient residues among balanced prime divisors of the octics. Give a bound or identify the exact obstruction and distinguish averaged shifts from the central value.
4. **Formal scope.** Verify the normalized kernel and repeated coordinate forms of C14.142 against its arithmetic rectangle. Connect the labels to C14.145 and check the fixed projection criterion. Keep the arithmetic transport and the general minimax argument explicit.

## Cycle 19 results · 2026-12-28 UTC

All four assignments began at fetched `7cdce93296cfdcdda6d155769062822e25d3fe10`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-19) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Marked replacement](rank19/README.md) · `c2383be` | C14.150. Density $19682/387420489$ among primes for a successful root. Six of 78,473 scanned primes pass. A separate level-sixty replacement gives retained rank 24 and two certified omissions at index 164771. | Density concerns the prescribed minor. C14.114 and C14.71 give rational rank two on this exact 26-prime support. |
| 2 · [Prime-count errors](comparison19/README.md) · `f9ca8a6` | C14.151. At 20 billion the full-rank shares differ from weighted predictions by −1.352 and +1.355 percentage points. Only six of 28 prime pairs vary with root choice. | Positive mass needs both a lower bound for hits and control of the signed correlation with rank. |
| 3 · [Dilation test](family19/README.md) · `50da64e` | C14.152. For fixed nonzero harmonic, common dilations leave a constant square count and a remainder with a mean-square saving. | The bound permits an exceptional original scale. Signed parity remains open. |
| 4 · [Final row in Lean](formal19/README.md) · `547892e` | C14.153. Lean proves the supplied leading kernel is a line and checks the eight zeros and pairings 0, 0, 2. | Dimension and even rank enter the rank implication as hypotheses. The marked prime and arithmetic comparison remain external. |

**C14.70 remains open.** Each fixed splitting level admits a positive density of replacements under the joint translation hypotheses. Simultaneous primality of the two remaining quotients for infinitely many levels would suffice on this route. The new finite example has total weight $3^{60}+103$.

### Original cycle 19 briefs

1. **Rank retention.** For the leading nineteen coordinates of C14.146, count A primes admitting a replacement root with the eight required zeros and nonzero radical pairing. Determine the arithmetic density if possible, compare with a finite scan, and test whether a high splitting mark can be imposed on the replacement itself. Separate the prescribed minor from certified exact support.
2. **Existence.** Audit C14.147. On the two denominator windows, decompose simultaneous-prime count errors by sampled prime pair and by root choice within the pair. Quantify the part correlated with the rank test, normalizing for unequal progression lengths. Give a sufficient averaged error condition for positive rank-two mass and state the uniformity still missing.
3. **Parity.** Check the derivative and resultant bounds of C14.148. Test whether the intercepts at zero shift correlate with the derivative or the Hensel lift digit. Seek a bound that uses the actual intercepts, and distinguish a fixed harmonic from the signed parity estimate.
4. **Formal scope.** Formalize the final-row test in C14.146 on supplied data. Verify the three candidate pairings, the shared zeros and the leading kernel witness. State exactly which dimension, alternation and arithmetic inputs are needed to infer the rank change.

## Cycle 20 results · 2026-12-28 UTC

All four assignments began at fetched `b07326cf07698c62ecdac07ba757fba690ab5d31`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-20) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Admissibility](rank20/README.md) · `b0e6b58` | C14.154. The residual octics for every qualifying replacement are irreducible and jointly admissible. The density audit supplies a replacement at each fixed level. | Schinzel’s Hypothesis H would give exact rank two and both signed degrees equal to $3^k+103$ for each $k≥2$ under the Atlas comparisons. |
| 2 · [Fresh pairs](comparison20/README.md) · `ec8c5ba` | C14.155. The [forecast](comparison20/PREDICTION.md) at `14ff9b3` identified 39 of 46 fresh pairs with rank variation across roots. Full minors occurred in 87/137 and 37/57 hits. | The finite scores at 20 billion leave uniform prime-count errors open. |
| 3 · [Lifted roots](family20/README.md) · `80c2c9c` | C14.156. Grouping by denominator bounds the balanced square count in terms of close pairs of roots at distinct primes. | The spacing estimate near rational differences and the full signed parity bound are open. |
| 4 · [Marked inverse in Lean](formal20/README.md) · `fb67649` | C14.157. Lean verifies eight common columns, both pairings and a two-sided inverse of the supplied marked block of size twenty. | Extraction and arithmetic comparison are external. |

**C14.70 remains open unconditionally.** One simultaneous-prime hit per level on an unbounded subsequence would suffice. The 124 full minors among 194 fresh hits concern the separate six-prime experiment.

### Original cycle 20 briefs

1. **Rank retention.** Audit the nine-class projection and cyclotomic intersection in C14.150. Determine whether the two residual octics on a marked progression are irreducible and have no fixed prime divisor of their product for every qualifying replacement. State a precise conditional implication for C14.70 and isolate any exceptional local cases.
2. **Existence.** Audit the baseline and one-sided criterion of C14.151. Separate the contribution of prime 61 by removing it, then test fresh prime pairs with variation across roots. Predict the weighted rank shares before counting hits. Record overlaps, trial lengths and both signed errors.
3. **Parity.** Audit C14.152. Study how often the primitive slope at the original scale agrees with the lifted root modulo the prime square. Seek a direct bound for this count or reduce it to a precise spacing estimate. Separate balanced squares from the remaining signed parity ranges.
4. **Formal scope.** Extend C14.153 to the marked row of C14.150. Verify the common observed columns and the full supplied Schur rank by an explicit inverse or elimination. Separate the matrix proof from extraction, primality and Selmer comparison.

## Cycle 21 results · 2026-12-28 UTC

All four assignments began at fetched `5f12b497c4a7db5c148da70af56e881791fc84f1`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-21) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Three factors on one side](rank21/README.md) · `05f480f` | C14.158. At index 74184 the A quotient has factors 3877, 18301 and a certified prime. The B quotient is prime. The retained matrix has rank 26 on a support of 28 primes. | The Atlas comparisons give exact rank two. Fixed pairs on either side preserve maximal rank for every qualifying high mark. The two extra prescribed factors still leave two prime values to obtain in general. |
| 2 · [Local product](comparison21/README.md) · `8a7e7d9` | C14.159. The product lies between 64.591 and 64.616 uniformly over qualifying replacements and is independent of the chosen root. | The logarithmic counts are forecasts. No uniform lower bound for simultaneous primes follows. |
| 3 · [Rational spacings](family21/README.md) · `779721f` | C14.160. For actual sifted square hits, pairs with reduced denominator at most $X^{o(1)}$ are negligible. Both octic congruences restrict a further range. | The remaining large denominators and signed parity estimate are open. |
| 4 · [Retained inverse in Lean](formal21/README.md) · `19fdd71` | C14.161. Lean checks the four-coordinate pivot, Schur elimination and a two-sided inverse of the C14.150 matrix of size 24. | Arithmetic extraction and the new 26-coordinate extension are outside this certificate. |

**C14.70 remains open.** Splitting one side into three factors can retain exact rank two. The new example is finite. An unconditional construction must still supply successful inputs at unbounded weight or use another route.

### Original cycle 21 briefs

1. **Rank retention.** Audit C14.154. Replace one omitted prime by a product of three distinct primes on a single side. Derive a necessary and sufficient rank criterion after eliminating the retained block. Identify which new pairings can be prescribed before testing residual primality and seek an exact example.
2. **Existence.** Determine how the local product for the two residual polynomials in C14.154 changes with the replacement prime and root. Check uniform lower and upper bounds at fixed and varying levels. Separate prediction of counts from proof of prime hits and compare with the C14.155 baseline.
3. **Parity.** Audit C14.156. Separate reduced differences of small denominator from those comparable to the box height. Use the octic relations for both lifted roots to bound at least one range or quantify the loss. Test the rational spacing bounds by denominator on the archived windows.
4. **Formal scope.** Connect the supplied marked inverse to the retained 24-coordinate matrix by verifying the forced block and Schur elimination in Lean. Reuse C14.157 and document the remaining arithmetic assumptions.

## Cycle 22 results · 2026-12-28 UTC

All four assignments began at fetched `b26ef9ed8012ea1964fbdef601babbfbf11aa1c9`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-22) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

**Review decision.** Adopt the density proposal from the 28 December handoff as the primary route. Its reference revision `bec6f05` has the same Chapter 14 tree as our base. We retained the pair and Lean briefs and redirected the other two to reciprocal-prime sampling, the uniform sieve and actual tail measurements. The split-progression comparison and fixed-power spacing cutoff below remain secondary questions. No larger single-prime record was sought.

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Pair interactions](rank22/README.md) · `99b937d` | C14.162. On the 23-prime base, 30 of 114 separately successful B pairs cancel the fixed A pair. Two 30-prime controls have Selmer dimensions two and four. | The probability $8/27$ is for iterated reflection-prime limits. The finite scan reuses primes. |
| 2 · [Pattern law](comparison22/README.md) · `9b98f65` | C14.163. The reciprocal-prime endpoint law applies directly to residue-class mass. Over 30% of weighted patterns survive both cuts with an invertible restriction. All 196 labels were checked under four side assignments. | This percentage concerns the auxiliary measure. The large finite census measures the small block only. |
| 3 · [Density and tails](family22/README.md) · `949cbf7` | C14.164. The moving-class sieve gives at least $cX^2$ primitive pairs under the listed inputs, with at most twelve remaining factors counted with multiplicity. The [frozen panels](family22/PLAN.md) at `6c3b3d7` gave 66 successes among 192 scored fractions. | The finite mean cost $11/4$ used a fixed window. A mean bound for growing weight is missing. |
| 4 · [Lean certificates](formal22/README.md) · `632f76c` | C14.165. Lean verifies the corrected pair step, 24 failures among 81 normalized cross blocks, the scalar inequality under parity and the C14.158 inverse of size 26. | Arithmetic extraction, the prime law and the sieve remain external. |

**C14.70 stays open.** For residual order $k$ and nullity $d$, the cost $Z=(3^d-1)/2+3$ for odd $k$ and $(3^d-1)/2$ for even $k$ is at least four on every failure. A mean strictly below four on nonempty families at unbounded minimum weight suffices for existence. A fixed gap would also give a positive fraction of successes in each family. Failure of the certificate permits rational rank two.

### Original cycle 22 briefs

1. **Rank retention.** Audit C14.158. Determine when several extra pairs can be chosen before the high mark while preserving the same radical. Test whether individually successful pairs remain successful together. Give a criterion for iteration and seek a larger exact support.
2. **Existence.** Audit C14.159. For the split progressions of C14.158, compare the gain from local factors with the loss in progression length at a common parameter height. Account for overlaps when summing over admissible pairs. State the prime-count estimate needed to transfer the weights.
3. **Parity.** Audit the fixed-denominator sieve in C14.160. Quantify the small-denominator saving and test whether it extends to a fixed power cutoff using the prime factors of the common denominator. Identify the obstruction for denominators comparable with the box height.
4. **Formal scope.** Extend C14.161 to the 26-coordinate retained matrix at index 74184. Verify the two added coordinates, the final Schur block and a full inverse in Lean. Keep support and arithmetic comparisons separate.

## Cycle 23 results · 2026-12-28 UTC

All four assignments began at fetched `fc09d58cbb8ea4cdb308166361c7094a9fed132f`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-23) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Kernel lines](rank23/README.md) · `9d78e43` | C14.166. The line count is determined by the number of isotropic planes. At order four its mean is below four exactly when the invertible probability exceeds nine times the zero-matrix probability. | All five-entry marginals can agree across two laws on opposite sides of the threshold. |
| 2 · [Explicit family](comparison23/README.md) · `2ed473a` | C14.167. Under the listed inputs the family has order $X^2$. A fixed sieve density works in every class. Excluding squares through $X^2\sqrt{\log X}$ costs a vanishing fraction. | The mean uses actual counts of fractions in the classes. Comparable pattern weights alone cannot transfer a numerical threshold. |
| 3 · [Fresh boxes](family23/README.md) · `48ccdb9` | C14.168. The [plan](family23/PLAN.md) at `ab6716f` gave 5,151 eligible rows and 847 scored, all resolved. The mean cost was $2320/847$. Among 433 even orders the mean line count was $568/433$ and 300 passed. | These boxes use a fixed window. The 69 cases with at least four window primes include only two with six. |
| 4 · [Lean deletion and line test](formal23/README.md) · `44025e7` | C14.169. Lean verifies two-coordinate deletion under the supplied hypotheses, residual order at most ten and the even-order test under parity. | Arithmetic section labels, kernel basis, parity and the needed average remain external. |

**C14.70 remains open.** For a nonempty even-order subfamily at unbounded minimum weight, a mean line count strictly below four suffices. Showing that such even orders occur is itself part of the problem. The penalized test keeps odd orders in the same population.

### Original cycle 23 briefs

1. **Arithmetic of the remaining matrix.** Audit C14.162 on repeated factors. Express the event that a fixed projective direction survives in the remaining kernel in terms of the original local rows and sections. Separate even orders two and four first. Identify the correlations that a bound on the mean line count must control.
2. **Independent analytic audit.** Try to break C14.163–164, especially the exceptional-field multiplicity, conditioning on distinct choices, uniform sieve constants and multiplicity estimate. Define a concrete family by explicit conditions rather than an unspecified choice of sieve survivors. Track the measure needed for the kernel average.
3. **Tail experiment.** Freeze fresh disjoint boxes, prime windows, factor coverage and exclusions before scoring. Include more than two selected primes where feasible. Report all eligible counts, parity, line contributions by order and split, unresolved worst cases and sensitivity to large nullities. Compare even-only and penalized averages on the same population.
4. **Formal scope.** Connect the two-section deletion argument to the bounded residual order. Formalize the relation between kernel lines and success, including the even-order test. State precisely which arithmetic inputs and averaging bounds remain external.

## Cycle 24 results · 2026-12-28 UTC

All four assignments began at fetched `b3fe23e78c8f54234afe098c09cd9bc56cbff045`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-24) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Plane symmetries](rank24/README.md) · `784b5e6` | C14.170. The 130 tests split into seven graph types. After vertex sign averaging, four-cycle products weighted by the zero pattern carry the remaining sign dependence. | Pointwise symmetries do not give independent arithmetic signs. |
| 2 · [Parity estimate](comparison24/README.md) · `17cdc1a` | C14.171. The upper bound works on actual pairs. Large cubes and extreme squares cost a vanishing fraction. One middle-range double per side can still flip parity. | A positive proportion survives negligible exclusions. A single witness might not. |
| 3 · [Joint-entry comparison](family24/README.md) · `c52050f` | C14.172. The [frozen panel](family24/PLAN.md) at `d0a86e4` gave 130 successes in 190 order-four cases against 122 in 188 earlier. A sufficient bound using four-entry zero patterns clears the threshold in both. | The bound was developed after scoring. The growing-family estimate is open. |
| 4 · [Lean counts](formal24/README.md) · `91cf50c` | C14.173. Lean checks the order-four identities, zero correction, threshold and equal-marginal examples with means $25/6$ and $15/4$. | Exhaustive identities use `native_decide` and trust compiled evaluation. Arithmetic is external. |

**C14.70 remains open.** One route is to show that at unbounded minimum weight the order-four stratum is nonempty and its mean line count is below four. The C14.172 upper bound can suffice even though proper marginals cannot determine the exact mean.

### Original cycle 24 briefs

1. **Arithmetic of plane tests.** Audit C14.166. Express a single isotropy test using the corrected lifts and a fixed deletion rule. At order four separate tests by the number of entries used. Identify symmetries that survive conditioning on the actual C14.167 family and specify the remaining signed correlation.
2. **Even orders and weights.** Audit the auxiliary sieve copies and upper bound of C14.167. Reduce nonemptiness or positive mass of even orders to an explicit parity estimate on this family, tracking the remaining square and cube contributions on each side. State which conclusions survive the change to the refined family.
3. **Joint-entry experiment.** Freeze a disjoint extension before scoring. Use the same deletion and normalization conventions to compare all 130 order-four plane tests with C14.168. Tabulate contributions by coefficient support, split and window length. Keep every zero matrix and account for unresolved scores.
4. **Formal scope.** Prove the order-four line and plane identities and threshold in Lean, including the zero-matrix term. Test the two equal-marginal distributions from C14.166 and specify which arithmetic inputs are external.

## Cycle 25 results · 2026-12-29 UTC

All assignments began at fetched `4a3ef22d95360e1f5dc652f12b6bd0bc33feb470`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-25) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank25/README.md) · `00771e6` | C14.174. Sharp four-entry bounds give at most 540 and 448 total lines for the previous panels, reduced to 528 and 448 for integral tables. At least 74 and 78 rows respectively have one active matching in integral tables. | Extremizers concern abstract laws. |
| 2 · [Vela](comparison25/README.md) · `1fb3a1c` | C14.175. The sieve supports at most eight factors per side and twelve total on a positive proportion under the stated inputs. Three cosine sums isolate order four. | The factor caps still allow all orders through ten. |
| 3 · [Vela](family25/README.md) · `abeef28` | C14.176. The [test frozen at `0f054ca`](family25/PLAN.md) gave 116 invertible matrices in 187. Both pooled margins were negative. The symmetric and optimized bounds give 656 and 524 lines against 284 observed. | Both improved bounds are exploratory on this sample. |
| 4 · [Astra Lean](formal25/README.md) · `b3a1566` | C14.177. Lean verifies both C14.172 inequalities and combines them after summation, including both earlier panels. | The final implication inherits compiled evaluation from C14.173. |

**C14.70 remains open.** A positive sum of $4-D$ over the order-four rows at arbitrarily large minimum weight would supply both occurrence and a successful row under the existing comparisons.

### Original cycle 25 briefs

1. **Zero-pattern certificates.** Audit the C14.172 sufficient test. Determine the sharpest sign-independent upper bound on mean kernel lines given the four-entry zero marginals. Give checkable extremizers and dual inequalities. Separate existence of a single active matching from a bound on the whole stratum.
2. **Arithmetic occurrence.** Audit the C14.171 square and cube cutoffs. For the explicit family express order four as a condition on the two remaining factor counts including repeats. Determine what the sieve supplies for this stratum, and identify the additional estimate needed for positive mass or mere nonemptiness.
3. **Independent comparison.** Freeze a fresh disjoint test of the two C14.172 inequalities before scoring. Report each margin separately and compare to the exact mean. Include zero matrices, residual split, matching counts, window size and unresolved worst cases.
4. **Formal scope.** Verify the four-entry sufficient inequalities of C14.172 in Lean, including the maximum after averaging and the zero-matrix upper bound. Connect to C14.173 and document the trust boundary.

## Cycle 26 results · 2026-12-29 UTC

All four assignments began at fetched `1b3f59581c2189e2aa73400ba966b4a021628b6a`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-26) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank26/README.md) · `bd0fd85` | C14.178. Sharp maximum total variation radii are $5/297$ for the symmetric bound and $25/1377$ for the actual line mean. | These are abstract laws on alternating matrices. |
| 2 · [Vela arithmetic](comparison26/README.md) · `4982015` | C14.179. The joint sum admits an exact frequency filter. A unique matching on a quartet or a five-clique gives the strongest support test with two disjoint sections. | Occurrence on actual growing families is open. |
| 3 · [Vela comparison](family26/README.md) · `e3c9d4f` | C14.180. The [test frozen at `03c63fe`](family26/PLAN.md) passed with margin 108 and 126 successes in 216. For existence alone the sharp radius is $32/297$. | The 4/2 split missed. The witness radius and six-coordinate comparisons are exploratory. |
| 4 · [Astra Lean](formal26/README.md) · `7fda3d7` | C14.181. Lean verifies the symmetric majorant, extremizer, projections and joint witness without compiled evaluation. | Enumerated kernel lines and planes still use C14.173 compiled evaluation. |

**C14.70 remains open.** Seek one order-four row with the C14.179 support event at arbitrarily large minimum weights. Across four finite panels the event certifies 419 of 494 successes. The other 75 show why absence of this event cannot rule out success. Even the canonical four-position witness threshold holds on the combined 781 rows, but this does not bound the growing family.

### Original cycle 26 briefs

1. **Astra Researcher.** Audit the symmetric majorant and the $88/27$ extremizer. Determine how far the four-position zero laws can deviate from the independent model while forcing mean below four. Give a sharp threshold for a specified distance and an extremizer.
2. **Vela arithmetic.** Combine the order-four indicator and $4-D$ on actual fractions. Bound the cost of discarded rows and repeated primes. Identify the weakest remaining signed estimates, distinguishing positive mass from one witness.
3. **Vela comparison.** Freeze a disjoint test of $D$ on $n=11$ modulo 12 at the same three heights before scoring. Compare pooled and split results with the two older margins, exact lines and unresolved worst cases. Keep any refitted optimum exploratory.
4. **Astra Lean.** Verify the symmetric polynomial identity, pointwise majorization and extremizer projections. State the finite implication for the joint sum with its trust assumptions.

## Cycle 27 results · 2026-12-29 UTC

All four assignments began at fetched `3bc6334a686215a8505cfefe8f3bcd5664e1ae1f`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-27) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank27/README.md) · `170a577` | C14.182. One comparison of signed matching terms resolves any ambiguous support with fully active sections. Four normalized cases with inactive coordinates need two. | The cost is measured after observing the graph and section supports. |
| 2 · [Vela arithmetic](comparison27/README.md) · `42223ff` | C14.183. Under the earlier inputs, a positive proportion carries a prescribed matching on four primes with both remaining quotients free of factors below $X^{0.28}$. | This precedes the twelve-factor cap. Simultaneous primality of the two quotients suffices and remains open. |
| 3 · [Vela comparison](family27/README.md) · `63aea2c` | C14.184. The archive covers all 42 fully active ambiguous labeled graphs. One comparison distinguishes 75 missed successes from 81 ambiguous controls. | The 19 matching examples among 353 rows of split 3/3 test only the edge pattern. |
| 4 · [Astra Lean](formal27/README.md) · `68dcfe1` | C14.185. Lean proves the strict $32/297$ witness threshold for weighted lists and checks all 15 boundary distances. | The new theorems use kernel reduction. Arithmetic transfer remains external. |

**C14.70 remains open.** The four prescribed primes enlarge the invertible restriction. To use the two section deletions directly, one still needs a single eligible prime on each remaining side at arbitrarily large heights. The [arithmetic argument](comparison27/README.md#the-remaining-correlation) specifies the missing count. An alternative is to allow more remaining factors and control their obstruction matrix.

### Original cycle 27 briefs

1. **Astra Researcher.** Audit the six-coordinate support classification. For ambiguous supports determine the minimum additional sign comparisons needed for a decision. Account for vertex rescaling and both section constraints. Give extremal examples.
2. **Vela arithmetic.** Prioritize one nonnegative support event on actual growing fractions. Isolate a specific split and deletion, translate the event into arithmetic conditions after elimination and bound what the existing sieve controls. Identify the missing correlation estimate for even one witness.
3. **Vela comparison.** Audit the 75 missed successes and all singular controls in the four panels. Report ambiguous support classes, split, zeros, repeated factors and sign tests. All four unit classes are used. Freeze any new comparison at disjoint heights before scoring.
4. **Astra Lean.** Verify the four-position witness score and sharp $32/297$ boundary example. Separate finite projection calculations, the total variation inequality and arithmetic transfer.

## Cycle 28 results · 2026-12-29 UTC

All four assignments began at fetched `54925582d562a06b2474e0a44769c3cd4b6b6f57`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-28) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

**Adjustment after the [external review](family28/README.md#review-of-the-supplied-handoff).** We expanded the arithmetic audit to test the proposed numerical enclosure and distinguish the band scales. We compared adaptive acceptance with the prescribed matching, retained every tail split and extended the Lean brief to the adaptive decision and corrected plane. The attached arithmetic labels and calculations replayed successfully.

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank28/README.md) · `6539f0e` | C14.186. The exact adaptive linear trit cost is $m^2$ at order $2m$. Under the earlier inputs the quartet accepts $52/81$ of prescribed-root mass against $4/81$. | This gain concerns root choices before sieving. |
| 2 · [Vela arithmetic](comparison28/README.md) · `dca4cfa` | C14.187. With low or no bands the threshold is below 10.988. At most eleven factors remain with at most seven on either side on a positive proportion. | Uses earlier inputs and an external numerical bracket for the DHR constant. With narrowed high bands and the original roughness the cap is 22. |
| 3 · [Vela comparison](family28/README.md) · `152184d` | C14.188. The [planned comparison](family28/PLAN.md) at `5494128` found 179 invertible quartets against 17 matches. Four remaining primes gave 28 full passes in 39 accepted cases. The [separate replication](family28/SUPPLEMENT.md) at `fa57c09` gave 10 in 14. | Fixed windows only. Thirteen low-box scores overlap cycle 22. The two higher boxes are disjoint. |
| 4 · [Astra Lean](formal28/README.md) · `7df64ac` | C14.189. Lean checks the adaptive pairing, 36 and 468 counts, local sign decisions and the corrected four-prime test, including inactive coordinates. | The graph classification, general cost lower bound and arithmetic transfer remain external. |

**C14.70 remains open.** With eleven factors the deleted order is at most nine, hence at most eight if the certificate succeeds. The cap does not ensure even order. Four distinct remaining primes can suffice even with both quotients composite. The [order-two filter](family28/README.md#a-shorter-occurrence-filter) still needs positivity on actual fractions at unbounded heights.

### Original cycle 28 briefs

1. **Astra Researcher.** After the four prescribed primes are eliminated, classify the smallest tail configurations beyond one prime on each side that still permit exact rank two. Give minimal sufficient observations, including repeat and section constraints, and test whether the original matching alone can force them.
2. **Vela arithmetic.** Independently audit C14.183 from the moving-field exceptional sets through the aggregate sieve and removal of multiplicities. Quantify the strongest tail factor bound the level permits and identify exactly where a lower bound for acceptable splits is lost.
3. **Vela comparison.** Freeze a test at disjoint heights before scoring. Track the prescribed edge pattern on the first two eligible primes per side and record every surviving tail split, multiplicity, rank and unresolved row. Separate fixed-window results from the growing bands.
4. **Astra Lean.** Verify the C14.182 one-comparison rule on fully active ambiguous supports and a sharp two-comparison example with inactive coordinates. Separate the finite graph decision from arithmetic realization.

## Cycle 29 results · 2026-12-29 UTC

All assignments began at fetched `f8682965edac8ab642cac62745936e7a855e812f`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-29) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank29/README.md) · `f713bf5` | C14.190. One pass requires exactly 4, 11 and 22 linear trits at orders 4, 6 and 8. Unrestricted readings require 4, 9 and 16. | Coherent trit coordinates matter. Zero tests alone may fail. |
| 2 · [Vela arithmetic](comparison29/README.md) · `206e44c` | C14.191. Before the cap, a positive proportion has a nonzero corrected pair under the earlier inputs. A signed first moment suffices for a four-prime witness. With the cap, parity and a cubic weight give an exact filter. | The positive proportion does not impose the cap or isolate four primes. |
| 3 · [Vela numerical review](family29/README.md) · `340e39e` | C14.192. An admissible DHR solution has switches in (5.3574, 5.3582) and (4.26, 4.27). The two C14.187 grids and all four level and size audits pass without a rounded table. | The proof uses the earlier arithmetic and sieve results. It does not assert uniqueness. |
| 4 · [Astra Lean](formal29/README.md) · `1ad926d` | C14.193. Lean checks the finite filters, corrected plane witness and signed first-moment implication without compiled evaluation. | Trigonometric interpretation, arithmetic normalization and occurrence remain external. |

**C14.70 remains open.** It would suffice along unbounded heights to have positive total weight on even rows with nonzero corrected pairs and a mean distinct tail count below six, weighting by the number of such pairs. The [first moment](comparison29/README.md#a-sufficient-estimate-without-the-cap) does not require a bound of eleven. The two-prime route remains available.

### Original cycle 29 briefs

1. **Astra Researcher.** Independently audit the general adaptive lower bound and the distinction between arbitrary linear readings and sequential prime observations. Determine which optimal readings can be implemented as a single corrected local test and what prior information they need.
2. **Vela arithmetic.** Prioritize the low-band four-prime event alongside the two-prime route. Use actual fraction weights and split the order-two filter into repeated-factor and squarefree terms. Identify a sufficient estimate for the corrected entry without treating a constrained tail prime as a free band choice.
3. **Vela numerical review.** Seek a rigorous enclosure for the DHR switch constants independent of the rounded table, or prove the eleven-factor result over a wider certified range. Audit the aggregate level, size and per-side inequalities separately.
4. **Astra Lean.** Verify the finite order filters on $0\le k\le9$ and the implication from a positive corrected-entry sum to one successful order-two witness. Isolate the external arithmetic premises.

## Cycle 30 results · 2026-12-29 UTC

All assignments began at fetched `02c0e2987b8cc39ab805d637f542d2e7919d08d1`. See the [combined replay](../../CHECKS.md#chapter-14--cycle-30) and [claim register](../CONJECTURES.md#chapter-14--signed-vanishing-and-higher-cancellation).

| Assignment and commit | Result | Limit |
|---|---|---|
| 1 · [Astra Researcher](rank30/README.md) · `faf878b` | C14.194. Sharp bounds from the first two moments include integer corrections for sparse witnesses. On the eleven-factor family, three times the count at four exceeding the count at eight suffices among rows with a nonzero edge. | The extremizers concern histograms. The replay covers 25,194 histograms and two fixed-window panels. |
| 2 · [Vela arithmetic](comparison30/README.md) · `4f3376d` | C14.195. Under the earlier inputs a positive proportion has a designated nonzero pair and at most thirteen other factors, eight per side. Restoring the pair gives fifteen and nine. | All marked rows with at most eight distinct tail primes satisfy the earlier caps after cleaning. The presence of any such row remains open. |
| 3 · [Vela numerical review](family30/README.md) · `064c754` | C14.196. Backward integration independently confirms the C14.192 switches. Two grids give a threshold below 12.803 for the cofactors after removing the pair. | Numerical certificates use the stated sieve and arithmetic inputs. |
| 4 · [Astra Lean](formal30/README.md) · `3cf714b` | C14.197. Lean verifies the weighted cubic and quartic selectors, the four-vertex edge count with inactive coordinates and the corrected plane criterion. | The caller supplies the capped population, section data and arithmetic transfer. |

**C14.70 remains open.** For the [cleaned marked family](comparison30/README.md#cost-of-large-even-counts) let $N_j$ count rows with $j$ distinct tail primes including the designated pair. The sufficient inequality $5N_4>3N_8+4N_{10}+3N_{12}$ allows the larger cap. On the [earlier capped family](rank30/README.md#population-and-parity), count only rows with a nonzero corrected edge. There $3N_4>N_8$ suffices. Neither inequality follows from positive mass alone.

### Original cycle 30 briefs

1. **Astra Researcher.** Audit the parity selectors on the capped range. Determine the sharp sufficient inequalities using the first two distinct-count moments on even rows, with equality examples and a separate treatment of sparse witnesses.
2. **Vela arithmetic.** Investigate the supply of marked corrected pairs and the cost of large even orders in the same family. Isolate what the sieve can prove simultaneously about a nonzero pair, the tail count and repeats. Keep the capped and enlarged populations distinct.
3. **Vela numerical review.** Independently verify the C14.192 switch construction, including the signs in the two integral identities, outward errors and admissibility. Test whether the stronger numerical control can bound more factors after prescribing a corrected pair.
4. **Astra Lean.** Verify the capped cubic and quartic parity identities of C14.191 on weighted lists, including the corrected-edge count on four vertices with inactive section coordinates. State the arithmetic hypotheses separately.

## Resume here · Cycle 31

1. **Astra Researcher.** For fixed totals and first two moments, determine sharp bounds combining the designated pair, the earlier cap and the repeat flags. Identify which extra observations can certify a sparse witness and exhibit matching counterexamples.
2. **Vela arithmetic.** Target the intersection of the cleaned marked family with the eleven-factor caps. Bound the cost of excluded rows with at least nine distinct tail primes on the same fraction measure. Distinguish proving overlap from proving the four-prime inequality.
3. **Vela comparison.** Audit the two quadratic criteria on actual matrices. Freeze a disjoint finite panel before scoring and seek higher even orders that incur penalties. Retain zeros, repeated factors and unresolved rows. Keep fixed-window comparisons separate from growing-band estimates.
4. **Astra Lean.** Verify both quadratic parity scores and the resulting lower bounds on weighted lists. Include endpoint equality and the difference between the eleven- and fifteen-factor hypotheses.

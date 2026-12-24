# Witt Carry Atlas · Lean proof plan

This is a work queue for Codex. Place this file at the repository root. The plan records targets, not verification claims. It was prepared against the atlas at commit 4c157b4. Reconcile it with any later local work before starting.

**The original roadmap concludes with [10.3](lean/STATUS.md#milestone-103-results).** The initial prompts below are retained for context. Independent research, including 08.8, remains outside the realization proof.

**[Milestones 12.1–12.4 complete](lean/STATUS.md#milestone-123-results).** Signed cancellation at every reduced rational slope and the [exact identity classification](lean/STATUS.md#milestone-124-results) are proved. Keep 08.8 deferred.

**Current assignment · [15.1 Reconstruction at infinity](research/chapter15/assignments.md#astra-lean).** Start with the integral top term and prove the first difference for actual equal-length words. The [research plan](research/chapter15/README.md#151-reconstruction-at-infinity) records the candidate proof and its limits. Use the shared verification rules below. The original requests remain for reference.

## First request

```text
Read LEAN-PLAN.md, README.md, RESEARCH.md, OPEN-QUESTIONS.md and any applicable AGENTS.md. Inspect the working tree and preserve my edits. Implement milestone 01 only, including the shared verification rules. Work in the local project. Build and check the actual Lean files. Do not push. Report theorem names, exact assumptions, verification output and the next dependency.
```

## How to continue

```text
Read LEAN-PLAN.md and lean/STATUS.md. Implement the next unfinished milestone whose prerequisites are established. If it spans several requests, finish one named mathematical result and record the remaining parts. Apply the shared verification rules. Do not skip missing dependencies by turning the desired result into a hypothesis. Do not push.
```

To choose a branch of the work, replace “the next unfinished milestone” with an explicit ID. Use one request for each numbered subpart of a larger milestone. Review the statements before combining results.

## Shared verification rules

- Use one Lean 4 project under lean/ with the WittCarryAtlas namespace. Inspect the pinned mathlib source before choosing APIs. Reuse proved library facts. Keep the existing Python and C++ experiments usable.
- Add modules to the umbrella import and ensure the default Lake target compiles them. Run lake build from lean/ and python3 check.py from the repo root. Report commands that fail or were unavailable. Never claim a build ran if it did not.
- Check the public results with #print axioms and report any dependencies beyond propext, Classical.choice and Quot.sound. Use kernel-checked proofs. Avoid sorry, admit, new axioms, unsafe proof shortcuts and native_decide. Do not hide an unproved claim in a structure, typeclass or imported assumption.
- Preserve the definitions, digit orientation, zero cases, quantifiers and bounds in the source notes. Separate general algebra, results conditional on a recurrence, theorems about actual Witt words, and finite computations. A proof about a graph applies to Witt words only after a correctness proof connects them.
- Maintain lean/STATUS.md with one line per result giving its source section, fully qualified Lean name, hypotheses and scope, verification status and unresolved dependencies. Distinguish “proved for polynomials”, “proved for Witt words”, “checked finite certificate”, “conditional” and “open”. Show a fully elaborated statement for each main theorem in the completion report.
- If the statement is false or the manuscript omits a step, document the smallest counterexample or the precise missing lemma. Preserve the strongest correct buildable work. Keep unfinished statements in the status document. Do not silently weaken targets.
- Avoid committing build outputs or dependency checkouts. Keep changes local unless separately asked to publish. If the local project already has an equivalent layout, extend it.

## Directory layout

Create modules only as they gain content. Use the matching Lake configuration format if an existing project already uses a different one.

~~~text
lean/
  lean-toolchain
  lakefile.toml
  lake-manifest.json
  README.md
  STATUS.md
  WittCarryAtlas.lean
  WittCarryAtlas/
    Algebra/
    Witt/
    Ternary/
    Examples/
    Certificates/
    Primes/
    Ratios/
    Binomial/
~~~

The existing research notes stay in their original locations. Link to lean/STATUS.md from the main README once the project builds. Keep the verification status of partial results precise.

## Core sequence

### 01 · Polynomial order and the unique cancelling sign

Sources are README.md and ternary/cancellation/cancellation.md, especially “Classification”.

Set up the Lake project if needed. Pin compatible Lean and mathlib versions, record the resolved dependencies and document clean build commands. Keep the project self-contained under lean/. Create Algebra/Order.lean and Ternary/Sign.lean or equivalent.

1. For polynomials over a field, define or reuse the order at t = 0. Keep the zero polynomial at infinity. A finite predicate HasOrder f n, meaning all coefficients below n vanish and the nth coefficient is nonzero, is also fine. Prove the needed facts about products, squares, unequal-order differences and cancellation of equal-order terms. State the strict rise as vanishing through the old degree if this avoids a separate zero case.
2. Over F₃[t] let A,B have finite orders d,e. Prove that for b = 1 or −1, B − bA² has order min(e,2d) when e ≠ 2d. At e = 2d prove that exactly one sign kills the coefficient at 2d, that this sign equals the leading coefficient of B, and that the other sign gives exact order 2d. Allow the cancelled polynomial to vanish identically.
3. Include a checked example with A = t² and B = t⁴ + t⁵. The two orders are 5 and 4. Also test B = t⁴, where the cancelling result is zero. Do not assume either example comes from a Witt word.

The first deliverable is a general polynomial theorem. No Witt recurrence is needed yet.

### 02 · Define the experiment using genuine Witt addition

Requires 01 for the order interface. Read foundations/witt-response-proof.md and the setup of ternary/orders/run-law.md.

1. Inspect mathlib's Witt vector construction. Use a prime p and coefficients in (ZMod p)[X]. Embed field digits as constants. Represent a finite interior word w in increasing index order with a leading digit 1 and a terminal 0. Zero-pad higher coordinates if needed. Perturb by the Teichmüller vector [X] and read the response at coordinate length(w)+1. Keep X formal throughout.
2. Define U, A, B, d and e once. For zero polynomials keep the convention from 01. Prove the initial empty-word ternary response U([]) = −X − X². Prove that changing only the terminal input digit leaves its own response unchanged after subtraction, and that higher coordinates do not affect lower ones. If the full statements require additional work, split them into separate requests.
3. For any alternate recurrence, state the comparison theorem needed to identify it with genuine addition. Never use injectivity of the ghost map directly over a characteristic-p coefficient ring. If using ghost identities, establish them over suitable integral lifts or universal polynomials before reducing, with all divisions justified.

### 03 · Connect the carry to the polynomial theorem

Requires 01 and 02. Read ternary/cancellation/cancellation.md and ternary/divisibility/witt-divisibility.md §1.

1. Derive U(w ++ [b]) = B(w) − b A(w)² for the two nonzero ternary digits b. Here B(w) = U(w ++ [0]) − U(w). Prove it from the Witt definitions of 02. The zero continuation has response A+B.
2. Instantiate 01 to obtain the two child orders away from a tie and the unique cancelling digit at a tie. Separate zero responses from finite orders. Prove nonvanishing separately if a stronger theorem needs it. Record which hypotheses remain.
3. State and prove the elementary zero-branch rule when d ≠ e. Identify the necessary leading coefficient condition for a rise when d = e. Do not posit an upper bound on the rise.

### 04 · Reproduce the small witnesses

Requires 02 and ideally 03. Use ternary/divisibility/examples.py for expected outputs. The existing code is a cross-check.

1. Prove (d,e) = (2,4) for 1, (5,6) for 11 and (4,6) for 12.
2. Prove the path 101 → 1011 → 10110 → 101101 with pairs (4,8), (12,12), (13,36), (26,36). Preserve the digit order.
3. If exact expansion becomes costly, first prove the correctness of truncated coefficient calculations through degree N and use a small independently checked certificate. Do not hardcode expected orders as hypotheses. The longer witness 10220011 can wait for 08.

### 04e · One-digit second response and repeated signs

Use [the one-digit calculation](exploration/descending.md#derivation-and-precision) to derive the exact formula for $B(zb)$ and check the sibling difference. Investigate the repeated-sign coefficient test separately from the observed input symmetry. The symmetry remains a research question until proved.

### 04f · Nonvanishing and finiteness

[Verified for every prime in 04f](lean/STATUS.md#milestone-04f-results). The mathematical dependencies are the normalized experiment and integral ghost identities. See the [proof and Codex assignment](exploration/nonvanishing.md). For $n=|w|+1$, target the top terms $-X^{p^n-1}$ for $A$ and $-X^{p^{n+1}-1}$ for $B$, and prove finite positive orders for genuine words. Preserve the general extended-order API.

### 05 · Carry rows and the run law

Requires 02–03. Read ternary/orders/run-law.md and ternary/cancellation/cancellation.md. Use separate requests for each item.

1. [05.1 verified for every prime](lean/STATUS.md#milestone-051-results), including coefficient comparison and the full-row extension. See the [05.1 handoff](exploration/05-1.md) and [exact recurrences](exploration/residuals.md). Rational coefficients modulo the additive subgroup 3ℤ localized at 3 do not form a quotient ring for unrestricted multiplication.
2. [05.2 verified](lean/STATUS.md#milestone-052-results), including the [required scalar cutoffs](exploration/05-2.md), odd cancellation and [sharp second exponents](exploration/scalar-bounds.md).
3. [05.3 verified](lean/STATUS.md#milestone-053-results). The [handoff](exploration/05-3.md) covers substitution, maximal runs, the signed coefficient at W and the exact cancellation criterion. The proof also covers all normalized difference ghosts and the optional displacement test under $2d<3W$.
4. [05.4 verified](lean/STATUS.md#milestone-054-results). The [handoff](exploration/05-4.md) and [signed boundary classification](exploration/run-boundary.md) are complete, including the stronger polynomial windows, the narrow-interval necessity and the exclusion of order three. The digit-count restriction alone does not exclude every power.
5. [05.5 verified](lean/STATUS.md#milestone-055-results). The [opposed-word comparison](exploration/opposed.md) and [all-index construction](exploration/opposed-indices.md) identify the exact ratios inside $9W/8<d<7W/6$ and exclude powers of three there. See the [handoff](exploration/05-5.md).

### 06 · Cancellation spacing and zeros

Requires the actual carry recurrence and the relevant bounds from 05. Read ternary/cancellation/cancellation.md, ternary/transitions/zero-gaps.md and ternary/divisibility/witt-divisibility.md together. Compare the two sets of row invariants and their ranges before choosing a common abstraction.

1. [06.1 verified](lean/STATUS.md#milestone-061-results). The [handoff](exploration/06-1.md) covers the strict power gap, [exact scalar tripling](exploration/tripling.md), normalized row agreement and all unconditional state transitions. The pre-exception induction remains in 07.
2. [06.2 verified](lean/STATUS.md#milestone-062-results). The [handoff](exploration/06-2.md) is complete. Separation holds at every tie. The signed transitions, two- and four-step first returns and exact unit counts use R, automatic after a nonzero final digit. The odd-step one-third formula starts at a tied R word.
3. [06.3 verified](lean/STATUS.md#milestone-063-results). All four [handoff](exploration/06-3.md) stages are complete. The signed gap table, trapped orders and return maps, [two-zero tests and count laws](exploration/gap-counts.md) are verified. The recurrence starts at length two with a certified failure at one. Exceptional-step detection preserves the nonzero ending and does not decide existence.

For a separate follow-up on descending words, see [the silver ratio and consecutive zeros](exploration/silver-ratio.md). Distinguish the arithmetic of a single predicted transition from the higher-coordinate estimates needed to continue a zero run.

## Branches after the core

### 07 · The analytic divisibility reduction

[07 verified](lean/STATUS.md#milestone-07-results). The [handoff](exploration/07.md) and [shorter argument](exploration/tie-spectrum.md) are complete.

1. **07a.** Prefix safety, refined zero states, exact unit scale updates and parity.
2. **07b.** Five strict comparisons plus the existing index-5 window, giving $e(w0)\ge3\min(d(w),e(w))$ on safe unit-ending stems.
3. **07c.** Exact source two digits earlier and divisibility by six for safe words with $e<2d$. The global corollaries have explicit hypotheses.
4. **07d.** First exceptional shape, persistent absolute row bounds and the inclusive cutoff through $3H$ assuming all first exceptional stem depths are at least H.
5. **07e.** Explicit safe tie witnesses with length bounds and the converse by declining. The spectrum equality holds on safe words.

Existence of an exceptional step and the unrestricted missing-power conjecture remain open. The numerical choice $H=252$ is not certified here.

### 08 · Certified finite computations

[08.1 verified](lean/STATUS.md#milestone-081-results), including both extensions from the [handoff](exploration/08-1.md). The [full-row checker](lean/WittCarryAtlas/Ternary/RowChecker.lean) certifies the [16-state pilot](exploration/finite-coverage.md) and the 319- and 490-state tables. For arbitrary ternary words with $e<2d$, these give $6\mid e$ through 36, 54 and 72 respectively. The larger projected graph and the [insertion conjecture](exploration/insertion.md) remain separate research questions.

For the remaining paired and overflow targets, read ternary/pairs/witt-pair-classification.md §§4–5 and ternary/divisibility/graph-method.md.

1. **08.1a–b complete.** Relational coverage, inclusive overflow, the first-order screen, scaled difference rows and genuine Witt simulation. The checker retains every coefficient through K and discards rows only once $H_{\rm run}(L)>K$.
2. **08.1c–d complete.** Check the root, both labels and full-state closure under all three digits, including loops. A new graph, especially a minimized one, still needs its own coverage evidence.
3. **[08.2 complete](lean/STATUS.md#milestone-082-results).** [Four signed witnesses](lean/WittCarryAtlas/Examples/ScalePairs.lean), the strict-band multiplier law, the [global minimum scale of 9 for 8/7](lean/WittCarryAtlas/Examples/MinimumScale.lean) and the optional [exact safe spectrum](lean/WittCarryAtlas/Ternary/ScaleSpectrum.lean) are verified. The finite corollaries use the existing degree-15 certificate. The full paired classification through 243 remains open. Track all-length statements separately from fixed-length enumerations.
4. **[08.3 complete](lean/STATUS.md#milestone-083-results).** [Second orders](lean/WittCarryAtlas/Examples/SecondSpectrum.lean) are exactly the even integers from 4 and the odd integers from 15. The [signed crossing](lean/WittCarryAtlas/Ternary/ZeroCrossing.lean) and exact $7d$ continuation test use the strict error-row bounds independently of insertion. The large paired graph remains a separate goal.
5. **[08.4 complete](lean/STATUS.md#milestone-084-results).** Exact sign balance on safe trapped fibers, the two-zero comparison below $13k/2$, the four unit-pair identity below $16k$ and the signed progression bounds are verified. The [handoff](exploration/08-4.md) links the two separate series studies. The larger paired graph remains open.
6. **[08.5 complete](lean/STATUS.md#milestone-085-results).** Classify short opposite crossings in both directions, prove the signed discrepancy windows and the eight six-digit returns, and iterate from `110101102` using only the existing degree-six witness. [Signed counts](lean/WittCarryAtlas/Ternary/HalvingCounts.lean) include the optional split by terminal run length. The [series update](exploration/stem-rays.md) and the insertion comparison remain separate research questions.
7. **[08.6 complete](lean/STATUS.md#milestone-086-results).** Prove the signed collision at $8m/15$ and the strict reduction at $17/9$. Certify the two examples from degree 45, iterate arbitrary mixed returns and count the words by weight and sign. The [residual endpoint](exploration/signed-cancellation.md#reduction-to-the-ratio-179) remains open.
8. **[08.7 complete](lean/STATUS.md#milestone-087-results).** Prove the sharp pair windows, exact derivative obstruction, quantitative isolation, the cleared state law and diameter four. The cubed polynomial comparison proves the long test with no fractional series. The [finite search](exploration/ratio-seventeen.md) remains experimental. A universal bound at the first high position stays open.
9. Combine 07 with verified finite inputs and the extra polynomial identities for the overflow paths in ternary/divisibility/witt-divisibility.md §3. Use the verified inclusive theorem six_through at H = 252 to target e < 2d and e ≤ 756 implies 6 divides e. Treat the exclusion of 729 as a separate result requiring the prior case analyses.

### 09 · Other primes

The 08.8 research on ternary entrances is deferred independently.

1. **[09.1 complete](lean/STATUS.md#milestone-09-results).** For $p\ge5$ prove both valuation bounds, the inclusive scalar window, transfer to integral lifts and the newest quadratic correction.
2. **[09.2 complete](lean/STATUS.md#milestone-09-results).** Prove [doubling](foundations/witt-response-proof.md), the first-coefficient recurrence, silence and exact populations for all lengths. The optional uniformity theorem also holds with the prefix and trailing zero count fixed.
3. **[09.3 complete](lean/STATUS.md#milestone-09-results).** Prove the [binary branch laws](foundations/binary-witt-notes.md), certify the seven states through degree three, and classify orders one through three with their exact counts. The equality of rising and unchanged populations holds for arbitrary finite parent selections. The larger-order histogram remains experimental.

### 10 · Rational realization

Requires the relevant carry and zero-gap rules. Read ratios/pairs/ratio-pairs.md, ratios/density/witt-density.md, ratios/dyadic/dyadic-witt.md and ratios/rational/rational-witt.md. Trace the dependency chain in the rational note before formalizing exploratory results.

1. **[10.1 complete](lean/STATUS.md#milestone-101-results).** The four [block transformations](lean/WittCarryAtlas/Ratios/Blocks.lean) restore the interior from every admissible state, including the separately verified seed 121. [Single-block pairs and repeated F₁](lean/WittCarryAtlas/Ratios/Families.lean), both finishing transformations and the [signed zero-tail criterion](lean/WittCarryAtlas/Ratios/Tails.lean) are proved. Input 1 shows that the endpoint qualification matters.
2. **[10.2 complete](lean/STATUS.md#milestone-102-results).** The [cycle-free induction](lean/WittCarryAtlas/Ratios/Four.lean) and [certified coverage](lean/WittCarryAtlas/Ratios/PrefixTree.lean) give a [finite legal program](lean/WittCarryAtlas/Ratios/Reachability.lean) for every rational in (4,6]. The [local budget proof](lean/WittCarryAtlas/Ratios/Termination.lean) also gives termination by lexicographic descent. Each program retains its final block and reciprocal bit.
3. **[10.3 complete](lean/STATUS.md#milestone-103-results).** [Interpret legal programs](lean/WittCarryAtlas/Ratios/Interpret.lean) from 121 and prove the [universal ratio theorem](lean/WittCarryAtlas/Ratios/Realization.lean). For all positive integers $a\ge b$, a finite ternary word has finite positive orders with $b\,e=a\,d$. The construction gives a unit ending below three and permits trailing zeros. [Arithmetic closure](lean/WittCarryAtlas/Ratios/Arithmetic.lean) and the [fixed families](lean/WittCarryAtlas/Ratios/FixedFamily.lean) are proved, including the exclusion of [reciprocal fixed points](lean/WittCarryAtlas/Ratios/ReciprocalFixed.lean). The minimum scale and the soundness of the experimental word algorithms are separate questions.

Optional application of step 1. The [common series](ratios/common-series/common-series.md) and [period law](ratios/common-series/period.md) give a proposed signed comparison for the E and F families from 121. The abstract shift argument can be separated from the two weighted polynomial identities and the seed certificates. This research is independent of the rational descent and finite covering certificate.

## 11 · Geometry

**[11.1 complete](lean/STATUS.md#milestone-111-results).** The [odd-prime reflection theorem](lean/WittCarryAtlas/Geometry/Reflection.lean) holds for every commutative coefficient ring and every Witt input $x$. At every positive coordinate the two perturbations $t$ and $-x_0-t$ give equal outputs. For normalized words this fixes both readouts and the whole difference row under $X\mapsto-1-X$. At reflected centers the coefficient of local degree $i$ changes by $(-1)^i$. The orders agree even for the zero polynomial.

The [boundary checks](lean/WittCarryAtlas/Examples/Reflection.lean) show why both hypotheses matter. Reflection does not compare the fixed point with the orbit of zero. [11.2](research/ROADMAP.md#proposed-chapter-11) still needs the centered multiplicity calculation. The remaining geometric topics and 08.8 stay separate.

## 12 · Signed binomial cancellation

**Milestone 12 is complete.** Chapter 11 retains its [research numbering](research/ROADMAP.md#proposed-chapter-11). The [binomial note](research/arithmetic/astra/binomial/README.md) at `e4187e8` supplied the research argument. The original assignments below record the proof obligations and checks.

### Assignment for Astra Lean

**12.3 and 12.4 accepted.** Both branches began at `112eabd`. [12.3](lean/STATUS.md#milestone-123-results) uses the large-depth degree test to prove finiteness independently of [12.4](lean/STATUS.md#milestone-124-results). The latter uses root multiplicities and evaluation at the three rational points. There is no pending Chapter 12 assignment. The [normalized-excess study](research/arithmetic/astra/normalized-excess/README.md) remains research.

### Completed assignment · 12.2

**12.2 complete and reviewed at `b6f63ae`.** The [verification record](lean/STATUS.md#milestone-122-results) covers both absolute agreements, arbitrary signed lists, the individual unit windows and both exact 8/7 families. The original [four checkpoints](#122--six-digit-return-on-genuine-words) follow below. The coordinator handles integration, publication and subsequent assignments. Keep 08.8 deferred.

For 12.3, [Band.deep](lean/WittCarryAtlas/Binomial/Iterate.lean) takes a safe unit-ending seed with d < e < 2d, two nonzero output signs and independent lower bounds for depth and common gap. It preserves the ratio by cross multiplication. The [intermediate windows](lean/WittCarryAtlas/Binomial/Block.lean) at a zero require only the strict lower inequality on safe unit endings. Neither the [normalized-excess study](research/arithmetic/astra/normalized-excess/README.md) nor universal safety is a hypothesis.

### Completed assignment · 12.1

**Completed 12.1 — Binomial order and Frobenius precision.** See the [proof map and verification record](lean/STATUS.md#milestone-121-results). The assignment below records the original scope.

The polynomial API includes zero exponents and the optional common factor theorem. The [cutoff example](lean/WittCarryAtlas/Binomial/Precision.lean) shows why equality gives only a bound. The [word checks](lean/WittCarryAtlas/Binomial/Examples.lean) certify both excesses and the full empty identity. To use the API in 12.2, factor the signed monomials with `normalize`, apply `strip_iff` to the two absolute windows, then use `transfer` and `common_gap`. The [two absolute windows](lean/WittCarryAtlas/Binomial/Return.lean) are now proved on genuine words.

Synchronize with `origin/main`, preserve existing work and record the starting SHA. Follow [AGENTS.md](AGENTS.md) for a new `codex/lean-12-1` worktree. This assignment depends on the binomial research and this handoff. If still pending on `codex/astra-binomial`, wait for integration or agree explicitly on the published handoff commit as a different base. Keep the primary checkout on `main`.

Read this plan, [DISCOVERIES.md](DISCOVERIES.md#signed-binomial-cancellation), [the research proof §§1–3](research/arithmetic/astra/binomial/README.md), [D1](lean/WittCarryAtlas/Ratios/Realization.lean), [order](lean/WittCarryAtlas/Algebra/Order.lean), [the Witt experiment](lean/WittCarryAtlas/Witt/Experiment.lean) and [the verification record](lean/STATUS.md#verification). Put new modules under `lean/WittCarryAtlas/Binomial/`. Reuse the existing orders, `Van`, `First`, `depth`, `secondDepth` and signed coefficient APIs. Preserve all current names and signatures.

**[Target proved in 12.3](lean/WittCarryAtlas/Binomial/Prescribed.lean).** For each $a,b,H\in\mathbb N$ with $0<b\le a$, $\gcd(a,b)=1$, $H>0$, and each **prescribed** $\lambda\in\mathbb F_3^\times$, produce a nonempty finite ternary word $w$ with positive finite $d,e$ and
$$
be=ad,\qquad ad+H\le\operatorname{ord}_X(B_w^b-\lambda A_w^a)<\infty .
$$
Use the genuine polynomial residual with the sign embedded by `Polynomial.C`. The scale of $(d,e)$ may vary. Neither exact attainment of every excess nor unbounded normalized excess is claimed.

#### 12.1a · Orders and signs

For nonzero $A,B\in\mathbb F_3[X]$ of finite orders $d,e$ and low coefficients $\alpha,\beta$, take positive $a,b$ and nonzero $\lambda$. Prove the minimum-order rule away from $be=ad$. At equality prove strict rise exactly when $\lambda\alpha^a=\beta^b$. Include the identically zero residual in the strict-rise case. Avoid `natTrailingDegree` on a residual until nonvanishing is available.

#### 12.1b · Normalization and precision

Factor $A=\alpha X^d U$, $B=\beta X^e V$ with polynomial $U(0)=V(0)=1$. For the matching sign prove
$$
o(B^b-\lambda A^a)=ad+o(V^b-U^a)
$$
in `ℕ∞`, including infinity. Provide equivalent coefficient-window tests for excess at least $h$ and exact excess $j$. A formulation using direct vanishing below $ad+h$ avoids truncated subtraction. Use strict upper cutoffs throughout. Distinguish the first coefficient *at* the cutoff from all earlier zeros.

#### 12.1c · Frobenius and perturbations

Prove $o(V^{18b}-U^{18a})=9o(V^b-U^a)$ using the ninth power and the nonzero constant term of $V^b+U^a$. If new normalized inputs agree with $U^{18},V^{18}$ below $L$, prove $J'\ge\min(9J,L)$ and $J'=9J$ when $9J<L$. At equality retain the lower bound. Also propagate a common gap $h$ from 1 for both units to $\min(9h,L)$. Optional generalization for a common exponent factor $g>0$ gives multiplier $3^{v_3(g)}$ with the sign raised to $g$.

#### 12.1d · Small checks and completion

Check the empty word $B=-A^4$ and the two words `121` and `122`. Both have $(d,e,\alpha,\beta)=(6,12,-1,-1)$, while $B+A^2$ has orders 14 and 15 respectively. Use genuine Witt identities or the existing verified ghost checker. If the examples need another certificate, report its precise cutoff and status separately. The [experimental code](research/arithmetic/astra/binomial/check.py) supplies independent comparisons only.

Apply the shared verification rules above at each milestone. Update `lean/WittCarryAtlas.lean`, `lean/Audit.lean`, `lean/STATUS.md`, `DISCOVERIES.md` and this plan. Run the [build, axiom audit and Python regressions](lean/README.md#build-and-audit). Check declaration coverage against the audit and status map, regenerate and compare the public `#check` signatures, and scan for prohibited shortcuts. Replay the [binomial checks](CHECKS.md#signed-binomial-cancellation) and report exact cutoffs, failures and any unavailable checks. Record weaker hypotheses, counterexamples and unresolved proof steps. Commit each coherent checkpoint locally. Do not push the Lean assignment.

**Stop before 12.2.** Report the branch, base and commit SHAs, elaborated statements, axiom dependencies, checks and the precise interface still needed for 12.2.

### 12.2 · Six-digit return on genuine words

**[12.2a–d verified](lean/STATUS.md#milestone-122-results).** The assignment below records the original scope.

Requires 12.1. Review [§§2–3](research/arithmetic/astra/binomial/README.md), [five row windows](lean/WittCarryAtlas/Ternary/DivisibilityWindows.lean), [shift to C](exploration/scale-nine.md), [unit response](lean/WittCarryAtlas/Ternary/UnitResponse.lean) and [the signed witnesses](lean/WittCarryAtlas/Examples/ScalePairs.lean).

#### 12.2a · One signed block

For any safe unit-ending $w$ with $d<e<2d$ and any $i=\pm1$, let $S_i(w)=w0ii$. Prove safety and unit ending, orders $(3e,6d)$, leading signs $(\beta,-i)$ and the following strict windows. Here $O(N)$ means vanishing at all integer indices strictly below $N$.
$$
A_{S_i}=B^3+O(3e+\min(3e/2,4d-2e)),\qquad
B_{S_i}=-iA^6+O(6d+\min(3(e-d),2d)).
$$
Clear the half cutoff by doubling indices or rounding the bound **up**. Retain the intermediate `w0` and `w0i` estimates where useful for 12.3. Do not extend the strict band to a tie.

#### 12.2b · Two blocks

For independent signs $i,c$ let $T=S_c\circ S_i$ and $L=\min(9(e-d),6(2d-e))$. Show that the output is again a safe unit ending in the band, with orders $(18d,18e)$, leading signs $(-i,-c)$ and next cutoff $18L$. Prove the absolute agreements
$$
A_T=-iA^{18}+O(18d+L),\qquad B_T=-cB^{18}+O(18e+L).
$$
Use `normalize` and `strip_iff` for normalized units. Expose both individual windows for reuse.

#### 12.2c · Arbitrary iterations

Apply `transfer` and `common_gap`. Retain infinity and prove $J'\ge\min(9J,L)$, with equality to $9J$ under $9J<L$. At equality of cutoffs retain only the bound. Distinguish the matching sign at each stage from a fixed prescribed output sign.

Prove iteration for every finite sequence of sign pairs, including zero steps. Show persistence of the strict case and the lower bound $9^{n-1}\min(9J,L)$ after $n\ge1$ returns. Propagate the same lower bound from a common individual gap $h$ in place of $J$. Expose a corollary giving arbitrarily large depth and common gap simultaneously, preserving the ratio with independently chosen final leading signs. This is the interface for 12.3.

#### 12.2d · Genuine signed families and review

Certify the safety and unit ending of `10220011`, $(63,72,-1,-1)$, and $J_{8,7}=1$ using the relative linear coefficients of the units. The corresponding inclusive degrees are 64 and 73, with larger windows permitted. After $n$ copies of `011011` prove
$$
(d_n,e_n)=18^n(63,72),\qquad o(B_n^7+A_n^8)=504\cdot18^n+9^n.
$$
For $n\ge1$ replace the last `011` by `022` and verify the same order for $B_n^7-A_n^8$.

Follow the shared verification rules. Update the umbrella imports, `lean/Audit.lean`, `lean/STATUS.md`, `DISCOVERIES.md` and this plan. Run the full build, axiom audit, declaration and elaborated signature coverage, shortcut scan, [regressions](lean/README.md#build-and-audit) and [independent binomial replay](CHECKS.md#signed-binomial-cancellation). Report exact statements, counts, cutoffs, failures and remaining dependencies. Commit each coherent checkpoint locally. Do not push or merge.

**Stop at 12.2.** The coordinator reviews the actual hypotheses, complete proofs of both families, arbitrary iteration, usable individual gaps, clean audit and regressions before assigning 12.3 and 12.4. After acceptance, 12.3 can use the degree argument below independently of 12.4. Use separate worktrees and disjoint proof files. Reconcile shared imports, audit and documentation during integration.

### 12.3 · All rational slopes and both prescribed signs

**[12.3a–d proved](lean/STATUS.md#milestone-123-results).** [Prescribed](lean/WittCarryAtlas/Binomial/Prescribed.lean) proves D7 on nonempty words. The construction gives any minimum depth and common gap at the prescribed matching sign. The full degree of A divides 2b in an identity, so depth greater than 2b proves finiteness independently of 12.4. The original assignment follows.

Requires 12.2 and the D1 construction. Review [§§2, 4 and 5](research/arithmetic/astra/binomial/README.md). Express a growing gap as a finite precision goal with arbitrarily large depth. A family with controllable *individual* gaps is needed for finishing operations.

1. Strengthen [legal program interpretation](lean/WittCarryAtlas/Ratios/Interpret.lean) to safe witnesses for $1<r<2$. D1 alone supplies no safety certificate. Check every zero, especially the left arm at $(6M,6M)$ where $\tau<8M$. Prove the sign selection using coprimality.
2. Treat ratios two, one, the open interval $(2,3)$ and three separately. The tie starts at `1` and reverses its second sign. The gap bound from step one is $2\cdot3^{n-1}$, since `121` refutes $3^n$. For the negative sign at three audit the divided cubes through degrees strictly below $20d$ using [Range.shift_one](lean/WittCarryAtlas/Ratios/Drift.lean) and [delta_two_window](lean/WittCarryAtlas/Ternary/CollisionAux.lean). Justify lift changes before reduction.
3. Use [zero tails](lean/WittCarryAtlas/Ternary/ZeroTail.lean) and [the crossing](lean/WittCarryAtlas/Ternary/ZeroCrossing.lean) for higher slopes. Retain the $5/3$ sign condition, follow the gap through every zero, and cover odd integers from five with both signs. Assemble the target above.
4. For finiteness there is a shorter route to check independently. At index $n=|w|+1$ the [top degrees](lean/WittCarryAtlas/Witt/Nonvanishing.lean) are $2D,2(3D+1)$ for $D=(3^n-1)/2$. An identity implies $b(3D+1)=aD$, hence $D\mid b$. Choose witnesses with $D>b$, for example by requiring $d>2b$ since $d\le2D$. This would avoid a dependency on the full identity classification.

### 12.4 · Separate identity classification

Independently review the [reflection argument](geometry/three-points.md) and §1 of the research note. Prove or correct the proposed exclusion of exact binomial identities on all nonempty words. Classify the empty exception with $a=4b$ and $\lambda=(-1)^b$. Do not assume the chapter 11 reflection result, unrestricted safety, insertion, missing powers, the proposed common series or any global ABC statement. The [fixed-pair termination argument](research/arithmetic/astra/normalized-excess/README.md) awaits independent review. A general bound on $J/d$ remains open.

**[12.4 complete](lean/STATUS.md#milestone-124-results).** [Identity](lean/WittCarryAtlas/Binomial/Identity.lean) proves D9 for arbitrary natural a, positive b and every nonzero sign. The proof uses the degree ratio at each rational root, [evaluation at ±1](lean/WittCarryAtlas/Binomial/IdentityValues.lean) and the odd run law. It is independent of 12.3. Reflection and the proposed stopping bound remain outside this formal result.

## Open research

Keep the unrestricted 3/2 zero-rise bound, the stronger 4/3 candidate, the unrestricted divisibility implication, universal exclusion of powers of three and general minimum-scale classification in OPEN-QUESTIONS.md until independently addressed. A verified implication with one of these as a hypothesis does not settle it.

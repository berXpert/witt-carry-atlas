# Chapter 20 · Formalization handoff for the signed family and returns

## Scope of the existing proofs

The Atlas records two separate Lean 4.30.0 audits. The six declarations in `research/chapter20/lean/ProductMemory.lean` cover two concrete inverse tables and the resulting lower bound on summary size. The Witt interpretation of the bytes is external. The eight declarations in `research/chapter20/tree/lean/AddressKernels.lean` cover natural-number nesting, the finite companion cycle and conditional composition under an injective change of variables. They do not establish the series hypotheses.

None of those declarations proves the local arithmetic in Passage-704, Return-729, Signed-family or Entropy-729. The graph dimensions remain conditional on the arithmetic interpretation. The supplemental-label minima concern a different decoder and sampled domain from the earlier 81-state results. No new Lean theorem is claimed. The review environment lacked Lean and Lake.

## Priority 1 · A small signed-state theorem

Over the field of three elements, let b be the current label and let C and d be sequences indexed from zero. For signs a,c put h=b−a. Require h=0 or a=c, and require a nonzero initial d₀ in a tie. Set b′=h, C′ᵢ=Cᵢ₊₁−C₁ and d′ᵢ=dᵢ₊₁+aCᵢ₊₁−h²c d₀.

1. Prove that from C identically zero and d constant δ≠0, a tied pair preserves δ, a nontied 22 reverses it and a nontied 11 annihilates it. From b=1 the block 11221122 restores the state. From b=0 either 2211 or 2212 restores b=0 and reverses δ.
2. Initialize b=1, C=(0,0,1,1,…) and d=(1,1,0,0,…). After consuming the initial 1, process the remaining signs of the two starts 11222 and 122111222 as pairs. Both reach b=1,C=0,d=1. Induct on the number of eight-digit blocks, splitting off n=0,1. For the words defined in Signed-family §1, prove length 2n+2, validity of every pair and d₀=(−1)ⁿ immediately before the final tied digit.
3. For the restricted counting rule allowing both second signs on ties and only 22 on nonties, check the three rows (0,1,0), (2,0,1), (2,0,0) in label order 0,1,2. Prove M³=2M+2I. Keep this restricted count separate from the larger polynomial-column graph.

These are finite-field and word-induction targets. To infer orders of actual slots requires the rooted pair expansion below.

## Priority 2 · Transfer from coefficients to orders

Work in characteristic three with the formal residual [x]. Supply the all-index low scalar expansions, rooted pair lemma, shift and carry inequalities, and the initial coefficients of Priority 1. At the tie for word wₙ set t=x^(3ⁿ). Prove that after two zeros the first two series B,Y start with (−1)ⁿt⁵ and −t¹⁸. Prove that appending 1 then gives X,J with

    (J−X²)² + X⁵ = B⁷Y + terms of order strictly greater than 53·3ⁿ.

This yields initial monomial (−1)^(n+1) x^(53·3ⁿ). It asserts neither a full-series cube identity nor a uniform suffix guard. Treat the finite odd-slot coefficient transport in Return-729 §1 separately, restricted to m=0,…,4.

For each Passage-704 and Return-729 marker certificate, formalize a truncation lemma. Omitted monomials must have strictly larger actual weight than the winner, and an exact marker needs a nonzero leading coefficient. An error known only by a lower bound cannot serve as that winner. Split off g=0 and g=d/6 before applying the early-return guard 0<5g<d. Handle sign reflection and all intermediate strict readings at both places. In particular verify the seven-pair 5/2 boundary and four 8/3 cases by their separate continuations.

## Priority 3 · Check graph and probability arguments independently

For a finite deterministic partial ternary graph define A by counting labels, including multiplicity. For v>0 and l v ≤ Av ≤ u v, prove the corresponding bounds for Aⁿv by induction. Comparison with the vector of ones bounds path counts from each state. For s>0, sAv<3v implies convergence of the weighted survival series and sAv≥3v implies divergence, via the maximum or minimum of the finite component ratios. The snapshot test uses s=100002953/100000000 and v=A¹⁹⁹1. Check the new196 upper and new192 lower inequalities by integer arithmetic. Replay the exact new192 growth enclosure [2.99991141575284,2.99991141575285) separately.

For a transfer to strict survival inside 2201000, prove soundness of each arithmetic transition, preservation by subset determinization, equivalence of the minimized path language and admissibility of returns to the entrance with zero padding. The graph has 11,774 live minimized states with return bound five in the underlying construction. The 624 universally omitted words at length 20 are certificate gaps. Counting them as genuine failures would invalidate the argument.

For the actual prefix-closed tree write Bₙ for first genuine failures and Lₙ for survivors. Assume |Lₙ|≥cρⁿ with c>0 and 1<ρ<3. If the surviving infinite paths have zero uniform mass, disjoint first-failure cylinders give |Lₙ|/ρⁿ ≤ Σ_{j>n} Bⱼ/ρʲ. Hence summability forces positive mass and dimension one. Summability for the actual tree remains open.

## Priority 4 · Finite supplemental-label certificates

At each place fix the exact eligible unordered pair list, class function and product targets. Given a label function into K symbols, validity means that equal unordered pairs of (class,label) give equal product classes. Verify the supplied assignments at K=3, then 9 and 7, then 14 and 18, for widths four, five and six respectively. For lower bounds prove that relabeling within each class preserves validity. A complete branch certificate must try every old label and at most one new label per class, with each discarded branch exhibiting a conflicting pair. The width-six cliques alone prove only 13 and 17. Do not infer impossibility from a search log header.

## Reproduction and promotion

From the directory containing the research scripts run `python3 familyproof.py`, `python3 upper729.py` and `python3 crossing.py` with assertions enabled. These checks passed in this review. They cover 100 state itineraries, the width-six assignment witnesses and the weighted threshold crossing. They do not rerun the lower-bound searches, regenerate the large graphs or certify the local series.

Use the repository's pinned Lean toolchain. Begin with an isolated Std module for Priority 1. Compile it, run `#print axioms` for each public result, and record the exact command, commit, hypotheses and external inputs before promotion. Do not count computational case checks as Lean results or add an unchecked import to the default library.

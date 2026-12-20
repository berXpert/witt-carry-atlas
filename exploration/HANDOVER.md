# Handover after milestone 04c

[Lean checkpoint](https://github.com/berXpert/witt-carry-atlas/commit/5f66fa6e129d6fa021df41bdae3e780f316d48cf) · [Plan](../LEAN-PLAN.md) · [Verification status](../lean/STATUS.md) · [Research log](../DISCOVERIES.md)

## Next request for local Codex

~~~text
Read exploration/HANDOVER.md, lean/STATUS.md and LEAN-PLAN.md.
Implement milestone 04d, starting with the child 101101. Use the
existing Witt definitions, certificate soundness theorem and 04c
witness. Derive the sibling 101102 using B_sibling_coeff if possible.
Treat the numerical targets below as predictions to prove.

Use one certificate for the pair if practical. Explain any need for
additional tables. Keep the new discrepancy conjectures separate.
Update lean/STATUS.md and the audit, run lake build and the axiom audit
in lean/, and run python3 check.py at the root. Report precise theorem
statements, assumptions and verification results. Follow the existing
proof standards. Preserve unrelated local changes.
~~~

## Why one more certificate should suffice

The [04c witness](../lean/WittCarryAtlas/Examples/ZeroContinuations.lean) gives $d=13,e=36$ at 10110. Since $2d=26<36$, the [recurrence](../lean/WittCarryAtlas/Ternary/Recurrence.lean) gives each child's first order 26 and coefficient $-b$. A table for 101101 through degree 36 can supply its second order and sign. For every $k\le36$ both hypotheses of [B_sibling_coeff](../lean/WittCarryAtlas/Ternary/Siblings.lean) hold, since $k<52$ and $k<98$. Hence those $B$ coefficients transfer to 101102.

[Integer ghost checks](next_pair.py) predict the following. Neither row of this new sibling pair is recorded as a Lean theorem at the checkpoint.

| Priority | Child | $(d,e)$ | $(A_d,B_e)$ |
|---|---|---|---|
| 04d | 101101 | $(26,36)$ | $(-1,-1)$ |
| Same certificate | 101102 | $(26,36)$ | $(+1,-1)$ |
| Optional comparison | 102201 | $(24,36)$ | $(-1,+1)$ |
| Optional comparison | 102202 | $(24,36)$ | $(+1,+1)$ |

The optional pair starts at 10220 with $d=12,e=37$. The sibling comparison works through degree 36 there too, since $36<48$ and $36<98$. A separate seed for that pair may be needed.

## Independent research for the carry-row milestone

The [new calculation](descending.md) asks why $C-A^3$ first differs at $7e/2$ in the sampled descending words. Formalize the one-digit formula for $B(zb)$ before tackling the weighted two-digit calculation. It needs the first three difference coordinates and can be tested against the existing theorem B_sibling_difference by subtracting the two signs.

The new symbolic and finite checks are external research evidence. The input inequalities, suffix classification and upper bound in the descending note are research targets. Keep them out of the assumptions of the unconditional 04d examples.

After the next verified checkpoint, record the commit, changed mathematical claims, new dependencies and any counterexamples so the research log can be updated.

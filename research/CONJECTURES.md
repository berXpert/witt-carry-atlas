# Claim register

[Roadmap](ROADMAP.md) · [Questions](OPEN-QUESTIONS.md) · [Handoff](HANDOFF.md)

Keep a mathematical statement separate from the evidence for it. Independent confirmation records who checked what, including the method and range. A verified dependency does not certify its downstream applications.

| Status | Meaning |
|---|---|
| 🔵 Observation | Finite, reproducible evidence with stated coverage |
| 🟡 Conjecture | A precise claim still needing a proof or counterexample |
| 🟠 Conditional | Deduction under named hypotheses |
| 🟢 Research proof | Written mathematical argument, possibly with explicit finite calculations |
| 🟣 Independent confirmation | Separate derivation or review, with scope recorded |
| ✅ Formal theorem | Kernel-verified statement with a link to its source |
| 🔴 Refuted | A counterexample with the failed hypothesis or conclusion identified |

## Current claims

For the centered family write $w_k=1^{2k}2$, $q=3^k$, $s=t-1$, $R_k=B_{w_k}(1+s)-A_{w_k}(1+s)^3$.

| ID | Statement | Status and evidence |
|---|---|---|
| G1 | For odd primes, positive coordinates are invariant under $t\mapsto-1-t$. | 🟢 [Reflection argument](../geometry/three-points.md) |
| G2 | For this family in characteristic three, $d_0=d_{-1}=d_1=2q$ and $e_1=6q$. | 🟢 [Centered calculation](../geometry/three-points.md#proof-at-the-fixed-point) |
| F1 | For $k=3j+2$, $R_k$ starts with $+s^{9q+3^{j+2}}$. | 🟢 [Two finite seeds and induction](frobenius/two-rates.md) |
| F2 | For the same progression with $k\ge5$, $U_k=s^{-9q}R_k$ obeys $U_{k+3}\equiv U_k^3-U_k^9+U_k^{27}$ modulo $s^{2q}$. | 🟢 [Signed transport](frobenius/two-rates.md) |
| F3 | Direct calculations at $k=5,8$ agree with F2 at every shift below 486. | 🔵 [Reproduction record](frobenius/two-rates-results.txt) |
| F4 | The rescaled sequence has an injective limiting profile on $\mathbb Z_3$. | 🟠 [Deduction from F1 and F2](frobenius/profiles.md) |
| F5 | Replacing the minus in F2 by a plus works over the full window. | 🔴 [Fails at shift 243](frobenius/README.md) for $k=5$ |
| M1 | No normalized ternary word has $d_0=3^h$ for $h\ge1$. | 🟡 [Open at the original point](missing-powers/README.md) |
| D1 | Every rational ratio at least one occurs on a finite ternary word. | ✅ [Realization theorem](../lean/WittCarryAtlas/Ratios/Realization.lean) |

The [forecast for $k=11$](frobenius/predicted-k11.csv) is a consequence of F2 and the measured input. It carries no independent confirmation yet.

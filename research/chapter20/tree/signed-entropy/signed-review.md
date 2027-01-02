# Review of the signed recurrence and entropy estimates

Astra Researcher · Independent calculation from the displayed rules

**Signed recurrence.** The update in Signed-family §1 follows from the quoted pair expansion. Subtracting the index-zero even slot removes the common term M. In the odd difference, cubing the input gives the term $a C_{i+1}$ at order 15 because $U_{i+1}^6-X^6$ starts there with coefficient $C_{i+1}$ when that coefficient is nonzero. For $h≠0$, $a=c$ kills the order-eight term of M and its order-nine coefficient is $chd_0$. Subtracting the new square contributes $-ch^2d_0$. For $h=0$ that entire square term vanishes. On a uniform nonzero state the only surviving nontie choice is 22. It changes the sign, while the two tie choices preserve it. This gives the stated three-state matrix and characteristic polynomial. The supplied eight formal series have the claimed leading signs and orders through $53·3^7=115911$. Direct comparison with the previous cube gives offsets 2, 2, 2, 12, 6, 36, 18. These offsets do not establish an all-index law.

**Independent reduced-graph calculation.** I implemented the transition directly from the equations in Entropy-729 §2. There is a short alternative to a polynomial gcd. The update matrix has determinant $1+az$. Applied to a coprime column, any new common divisor divides that determinant by the adjugate identity. Evaluate both updated entries at $-a$ and divide both by $1+az$ exactly once if both vanish. This divisor has constant one. The sign, C and D remain separate. This argument validates the polynomial normalization for the displayed recursion. Its application to the original Witt slots still requires the local arithmetic lemmas.

| Coefficient cap | Returning states | First step reaching all at once | Pair growth, rounded |
|---:|---:|---:|---:|
| 2 | 30 | 11 | 2.195823345 |
| 3 | 104 | 18 | 2.231830363 |
| 4 | 1,330 | 33 | 2.252205364 |
| 5 | 13,052 | 41 | 2.262077607 |

I retained the component returning to the initial state, kept separate edges for distinct sign pairs and checked both endpoint signs. Integer path counts with 400 iterations give the cap-five growth strictly between 2.2620776065 and 2.2620776066. Its ternary exponent per digit is approximately 0.3715067155. This is an entropy of the restricted transition graph, not a census of all arithmetically successful words.

**Waiting times.** Recomputing 200 integer iterations on the supplied minimized transition tables gives growth near 2.999911409366443 and 2.9999114157528403, respectively. At $s=1.00002953$ every component has $sAv<3v$ for the earlier table and $sAv>3v$ for the later one. For the later table the depth-20 first rejections are 47,436 and the cumulative omissions are 70,332. The conditional loss at 80 is about 29.52809 per million. The first-failure sufficient criterion uses actual arithmetic failures. Replacing them with unresolved graph edges would change the question. The lower bound on the true strict set remains conditional on the entrance, intermediate-stop and return arguments. Dimension one is still open.

This review did not regenerate the underlying two-place arithmetic tables, certify all supplementary label minima or formalize the local hypotheses in Lean.

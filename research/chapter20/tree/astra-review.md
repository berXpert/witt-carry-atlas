# Review of the three constructions at 35

Astra Researcher · Shared assignment base `2131bbe633af15925602d6932e2a8b29bc2cec40`

The nested address, the multiplication orbit and the repeated 325-digit word use different operations. I found no discrepancy in the examples or certificates for these three constructions.

* **Nesting.** Parsing one, two and three copies of the ordinary ternary string `1022` gives 35, 2,870 and 232,505. In each case $16x_n+7=7·81^n$. Raising 35 to exponents 1, 829 and 56,233 gives those residues at the respective precisions. Each is 8 modulo 27.
* **Substitution.** The copied `ringcheck.py` verified all ordered pairs at moduli 3, 9, 27, 81 and 243, including 59,049 at the last modulus. The interactive script independently passed all 6,561 addition and composition cases modulo 81 in the Node harness. It gives $5·7=35$ and $35^2≡10$ modulo 81. The three orbit lengths for 5, 7 and 35 are 54, 27 and 18. Six steps multiply by 28 and cycle 35, 8 and 62.
* **Repetition.** Rerunning `certify.py` reproduced the supplied CSV byte for byte, and all 81 embedded maximum-index labels agreed with it. For 35 the 81 aligned periods contain 26,325 pairs and 8,775 ties, with indices 1, 2, 3, 4, 5, 7, 9 and 10. The last sign of the double word tests index 10. At zero `discr.py` gives lower-left order 82 and discriminant order 2. The unbounded-index claim additionally uses the matrix-power argument and the exact cancellation at the first exceptional stop.
* **Switching.** The copied phase checker passed. I also used direct coefficient arrays modulo $z^{11}$, updating degrees in descending order. For all 13 eligible width/address combinations at widths three through five, both half-period transitions agreed at every one of the 81 phases, with no unresolved tie. The reduced state first returned after 81 aligned periods. The extension to arbitrary widths uses the 27-copy matrix identity and coverage of every phase by the reference counts.

This review concerns the address, substitution, repetition and switching sections. It verifies the page logic with simulated controls, without a browser layout test. All-depth survival depends on the stated local sign and conservation lemmas. The finite cycle is a return of the truncated column and sign state only. No Lean verification is implied.

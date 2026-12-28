# One pair later

Base `b85259a319712dd2c74fefabb4c9c45bf1ab2a34`.

After the normalized 11 the second trit is zero. Predict Euler
order 244 on the stripped first row for both seeds and no
nonempty equality, even for the rotation 1122. The primitive row
of the five-pair suffix at trit zero should have vanishing first
entry and unit second constant after stripping three powers.
The next reverse gain should therefore force a nonzero first
constant. Test all three entering trits and both first signs,
direct ghost derivatives at the cut and after losses, and sparse
silence through eight inserted pairs. Do not equate sparse silence
with equality.

## Additional test after the one-pair proof

The reverse row has degree at most three while at most two steps
fail to gain a common T. Test all reachable primitive states from
either nonzero final trigger at x = −1 with this budget. I expect
a finite graph with alternating cycles. Test whether the necessary
seed equations permit any nonempty insertions at the other five
pair boundaries inside or after the suffix. This test concerns
necessary conditions alone.

## Removing the remaining suffix constraints

After the cut test excluded every nonempty later insertion under
the two-loss budget, test the stronger claim that fixing just 11
as the first pair prevents acceptance at any length above six
pairs. Iterate sets of states until repetition. If the claim fails,
record the surviving lengths and do not infer actual contact.

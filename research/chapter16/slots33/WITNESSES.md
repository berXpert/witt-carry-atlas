# Additional propagation test

This diagnostic leaves the [primary projection](FREEZE.md) unchanged.
Specify it before examining the twelve- and thirteen-digit ranks.

Interpolate the suffix of PU over the ternary field. With j prefix
trits select every exponent string consisting of j−1 arbitrary trits
followed by one square for odd n or two squares for even n. There
are 3^(j−1) columns. Test independence on the full set of opposite
rows, and repeat separately for PV. At fixed parity every selected
string has three children by inserting a trit immediately before
the terminal squares. The all-square string stays in this family.

Test the stricter rule of using only rows x whose first trit is 1.
These rows also triple at each two-step extension, by appending a
prefix trit. Report all losses, including any repairs needed using
the other opposite rows. Perform these tests at all lengths 3–13.
They are finite tests of propagating a family of witnesses, with no
assumption that independence at one length implies it at the next.

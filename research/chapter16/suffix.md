# Summing descendants

At every prime, the last digit b enters the next response as

$$
U(wb)=U(w0)-\sum_{j=1}^{p-1}\frac{\binom pj}{p}\, b^j U(w)^{p-j}.
$$

This follows from the last summand of the ghost recurrence in
[16.3](independence/README.md), subtracting its value at zero before
reducing modulo p. Summing over b kills the constant and powers
1 through p−2. The sum of the last power is −1 by the cyclic structure
of the nonzero field elements. Hence the sum of all children is U(w)
even for p=2. Iterating gives the identity for all suffix lengths.

## Lean verification

The ternary step and its iteration are [compiled](../../lean/WittCarryAtlas/Cycle16/Suffix.lean).
See the [formalization record](formal/README.md) for the audit and scope.

# D7 · Forecast before replay

Base `bec6f05ab89349c6ddc754c8e1d5fb21085d2f41`,
`codex/astra-18-dual7`. Keep [D6](../matrix6/README.md) IDs, six words,
162 directions, and all exclusive cuts 4374 to 5022.

* On the formal side 1245 is the unique quadruple with constant
  input span of dimension one. Expect the missing functional to be
  the difference between the first two noncube slots. Predict the
  next difference, one u-step later, reads the sum of the constant
  omissions on 4 and 5 after subtracting a multiple of the first
  reading. This would kill the D5 residual at 4868, but not its
  successor at 4871. Look for a local formula for the obstruction.
* On actual words compare all pairs and all ternary affine relations
  between the six X and T rows modulo cubes, with no omitted digits.
  Start at absolute precision zero, retain the 1458 shift and report
  any need for earlier controls. Expect a smaller failure of filtered
  linear recovery, possibly already for a single difference, but
  no equality of full input classes with different output classes.

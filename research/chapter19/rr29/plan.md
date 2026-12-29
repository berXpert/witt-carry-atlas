# RR29 · Exhaust all minimum supports

Base `0476aa402d502eb52f3b0d93436b436b4162e525`.
Use the [RR28](../rr28/README.md) grid, distinct keys, minima and
zero-shift control. For c equal to 36 or 45, slice by $a=-U_c$ in
the order 0, 1, 2. Forget the last U and V and count distinct parents.
Compute their entire compatibility profiles against the parent grid.
The population is all minimum subsets, with no symmetry quotient.

Combine equality cases on O and on E together with M. Test each
combination against the full child defect before counting. Compare
slice profiles by exact ternary elimination. Check the earlier
witnesses, multiplicities, and whether both extra O points at actual
45 must fall in different nonzero slices.

The six-site O layout can split with the sign if its last coordinate
is a nonzero multiple of x. Expect a second size pattern at 36 and
in the control. At 45 distinguish whether the six or the extra two
lie at zero, or neither. Local necessities alone do not guarantee
a successful joint layout.

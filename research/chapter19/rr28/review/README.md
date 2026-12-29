# RR28 · At least fourteen equal and mixed sites

Base `c2b89475cdd9ddca209b1dd1464c5c4483367ac1`. This finite
calculation uses the [regenerated observations](../README.md) at 33,
36, 42 and 45. The control at 45 sets both new coordinates to zero
on the 24 equal-sign sites E, then sorts E again. M has 36 mixed sites.

Grant all sites outside the chart under test. This can only help
preservation. As in [RR26](../../rr26/review/README.md), let C and K
be the readings supported on that chart in the indicated filtered
degree, with K coming from grid equations. To preserve C/K, restriction
to the chosen sites must leave their rank difference unchanged.

When this difference is one, a successful subset must contain the
support of a functional killing K and detecting C. Indeed extend such
a functional from the restricted readings by zero. Up to scaling the
possible functionals form one translate of the annihilator of C.
The [checker](check.py) enumerates this translate using ternary
elimination and a basis of that annihilator.

## First three cuts and the zero control

The checker verifies equality of the supported spaces across these
four cases by ranks and inclusion, using lexicographic order on each
chart. On E in degree three the ranks are 12 and 11. The 531,441
normalized functionals have six distinct supports of size four,
24 of size six and 24 of size seven, and no other supports through
seven. On M in degree four the ranks are 27 and 26. Among 19,683
functionals the only support through nine has size six.

Hence any successful set of thirteen on the union uses four to seven
E sites and six to nine M sites. It must contain one of the short E
supports and the unique short M support. Complete these to thirteen
in every way. All 118,776 completion tests fail on the union in
degrees one through four. Monotonicity excludes every smaller size.
The separate estimates of four and six would have missed this joint
obstruction.

## Actual 45

The ranks on E in degree three become 16 and 15. The 6,561 normalized
functionals have minimum support eight. On M in degree four the
ranks become 30 and 29 and the 729 functionals have minimum support
six. These bounds already sum to fourteen. Of the nine combinations
at equality, three pass the joint tests through degree four. See the
[output](expected.txt) and [full witness verification](../README.md).

From this directory run `python3 -B check.py /path/to/cuts | diff -u expected.txt -`
with pipefail enabled.

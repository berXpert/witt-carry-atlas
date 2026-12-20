## How the finite search works

The search combines a graph of exact orders through 243 with computations through degree 729. Labels 244 and 730 always mean overflow at their respective cutoffs. Never use either as an exact order. At 729, use 13 rows and modulus 2187. The definitions, binomial truncation argument, precision test and change-of-variable argument are in proof/README.md. We give the additional checks here.

**State bounds.** For each graph vertex, target.hpp propagates lower bounds $e_j$ on the degree of $E_j$ at all prefixes reaching it. Initialize the root using the minimum of $3^j$ and the first degree in $f_{1,j}$. All other bounds start above the cutoff. Lower them until every edge preserves the bounds. If $d,d'$ are the two successive order labels, the zero transition uses
$$
e'_j=\min\{e_{j+1},\ \max(e_1,\min(d,d'))+(3^j-1)\min(d,d')\}.
$$
For a unit digit use the minimum of $e_{j+1}$, $d\operatorname{ord}(f_{b,j})$ and $3^j d'$. The omitted term $P_{j+1}(U)$ has degree at least as large as the second bound. The fixed point is valid by induction on prefix length.

**Suffix comparison.** In test, absorb any initial zero digits of the suffix with these bounds. Denote the current response by $U$, its order label by $d$, and compare the continuation from the actual state with the same continuation from $T(U)$. The discrepancy in row zero starts above the cutoff. The other discrepancies are bounded by $e_j$. The order $h$ of the symbolic comparison response in $Z$ is read from the graph starting at vertex 1358, the stabilized leading-zero vertex. This is valid because the stationary template can be obtained, up to an invertible change of parameter, with sufficiently many leading zeros.

At each step, the shift copies the next row's discrepancy. For $f_{b,j}$, a perturbation of order at least $e_0$ has effect of order at least
$$
\min_{i\ge1,\ k\ge i}\{i e_0+(k-i)\min(dh,e_0)\},
$$
where the minimum uses terms with coefficient $[z^k]f_{b,j}\binom{k}{i}$ nonzero modulo 2187. An empty minimum is above the cutoff. The function bound implements this inequality. The new discrepancy bound is the lesser of the two contributions.

If the fixed $d$ and the new $h$ are exact, $3\nmid h$ and $dh<e_0\le729$, change the comparison parameter to make its first row agree completely with the actual first row. Here $d$ remains the original order of the parameter. A series $H(Z)$ of order $h$ has derivative of order $h-1$ in this case. Starting at degree $d+e_0-dh$ in the parameter change, match coefficients successively using the nonzero leading derivative. This works even when $3\mid d$. Any other comparison row with lower bound $c_j$ on its substituted degree changes only at degrees $\ge c_j+e_0-dh$. The code obtains $c_j$ by starting at $3^jd$ and taking the minimum of the shifted bound and the first possible contribution from $f_{b,j}$. These estimates hold term by term before summing. The parameter change is skipped for overflow labels.

At the end of test, the output agrees with the comparison through the smaller of the comparison order and 729. All 13,020 relevant accepted comparisons here use two exact labels, as checked in reverse_check.cpp. Their products range above 243 and at most 507.

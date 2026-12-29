# D13 · Counting the absolute window kernel

Base `02c0e2987b8cc39ab805d637f542d2e7919d08d1` on
`codex/lean-18-dual13`. [Count13.lean](Count13.lean) uses the
[D10 coordinates](../formal10/README.md) and the
[D12 kernel](../formal12/README.md).

For a tangent substitution XU over the field of three elements, keep
degrees 0 through n of U, with U(0) = 1. Suppose the substitution
fixes the projected monomial of degree I below I+e, with 3 ∤ I and
e ≤ n+1. Take an arbitrary absolute window [J,J+w) with **4 ≤ w ≤ n+1**.

The kernel of the action on the entire window has size **3ᴰ**.
To compute D, count the integers d from 1 through n satisfying both tests.

1. The D10 coordinate at d is free, meaning e ≤ d or 3 divides I+d.
2. At least one of the following holds.
   * d ≥ w.
   * d = w−1 and 3 divides J or J+d.
   * d = w−2 and 3 divides at least one of J and J+d, and at least
     one of J+1 and J+1+d.

Theorem `residue` proves the second test. A visible shift needs a source i
and destination i+d inside the window with neither divisible by three.
Three consecutive possible sources always suffice, leaving only the two
boundary cases. Theorems `encoding` and `count` give a bijection with
trit assignments on these hidden free positions and its exact cardinality.

D12 bounds force U−1 to vanish below w−2 in the kernel. Its square
then vanishes below w. This makes each positive shift of Uⁱ below w
linear in the corresponding coefficient of U. Conversely, vanishing
of the visible coefficients of Uᴵ forces the same depth on U by D10
power reflection. This proves `coordinateTest` in both directions.

The width restriction matters to this proof. At width three the square
can contribute at shift two. The theorem leaves smaller widths open and
does not count orbits or stabilizers of individual observed vectors.

## Replay

From the checkout root, with the pinned Lean 4.30.0 Mathlib cache built,
run `bash research/chapter18/duality/formal13/replay.sh`. An alternative
matching `.lake` directory can be passed as the first argument. The
script prints its scratch directory and checks D13 with warnings as
errors. The nine axiom reports should use only propext, Classical.choice
and Quot.sound or a subset thereof.

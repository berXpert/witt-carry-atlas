# Direct final-word check

Base `a6d738959f616d3bbec24ae5c1f994fda1218dee`. The [two rows](expected.txt)
give word, d, e, leading trits of A and B, matching J, leading
residual trit and absolute contact order. Trit 2 denotes $-1$.

**Finite verification.** [word.cpp](word.cpp) evaluates the two
26-digit words from the [record investigation](../record/README.md)
directly by the [integer ghosts](../../../exploration/fast_suffix.cpp).
The raw inclusive cutoff is $944784+36\cdot729=971028$.
Strip the orders and compare powers 7 and 8 through 26244 inclusive.
The first matching difference is at 19710 in each case.
The opposite sign gives zero excess by the constant terms.

The wrapper calls the existing compute function with two additional
coordinates. Its default command line limits degrees to 65535.
Here the largest lifted modulus is $3^{29}$ and there are fewer
than $2^{20}$ coefficients. A convolution slot is therefore bounded
by $2^{20}3^{58}<2^{128}$. The smaller slot choices use the actual
product bound. The weighted coordinate sum at step i has at most
28 terms each below $3^{i+1}$, and $28\cdot3^{29}<2^{64}$.
All trit products for the final comparison use modulus three.

This check uses no transfer, clipping, or graph reduction. It shares
the GMP engine with the precursor calculation. The two evaluation
paths differ in their use of the suffix, not the underlying ghost
identities.

From this directory with C++17, GMP and assertions enabled run

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 word.cpp $(pkg-config --cflags --libs gmp) -o /tmp/atlas-word
for end in 11 22; do /tmp/atlas-word "$end"; done | diff -u expected.txt -
~~~

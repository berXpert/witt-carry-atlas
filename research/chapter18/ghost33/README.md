# Independent ghost calculation at the 53-unit boundary

Cycle 33 · base `445e7f4cf333ab1286c11e6b4804d7e32dbb5f70`.

The [midpoint scan](../cost33/README.md) leaves 32 unprefixed
cases at its first input cutoff. They share a multiplier and
come from just two fifteen-unit prefixes. This check computes
the actual arrays before applying that multiplier.

| Prefix | First array at 2916 | Second array at 2916 | First hit | Trit |
|---|---:|---:|---:|---:|
| 211112122112212 | 1 | 0 | 531441 | 1 |
| 211122122112212 | 0 | 1 | 531441 | 1 |

## Calculation

[ghost.cpp](ghost.cpp) uses the [scaled difference machine](../../../exploration/coverage08.py)
through inclusive degree 12392. At this precision the scale is
$S=6561$ and the row count is 17 since the next weight is 13122.
For each digit b represented by 0 or ±1, and lifted first row U,
form the positive-degree parts of
$$
 F_j=S(b+U)^{3^j}/3^j,\qquad 0\le j\le17.
$$
The machine subtracts $F_{j+1}-F_j$ from the shifted rows.
Initialize by subtracting the digit-one differences from the
digit-zero differences at $U=t$. Remove the last unneeded row
at each step. Read the second response as the change of the
first after appending zero.

Successive cubing modulo $3^{18}$ suffices because division
after multiplying by S still leaves a multiple of $3S$ for
every discarded residue. The code asserts exact divisibility.
Each product packs the coefficients in 96-bit blocks, since
$12393(3^{18}-1)^2<2^{96}$. Strip degrees 4374 and 8748,
respectively. Both arrays are available through index 3644.

[check.py](check.py) uses the common pair of identical multiplier
strings `00000010210220120100` from the 32 selected forms in
the visibility replay. The first dilation is $3^6$. At that
scale sum the two arrays from index 2187, applying the remaining
dilations to the offsets. The first nonzero coefficient occurs
at 729 with value one. The tied nonlinear corrections cannot
enter before $K=729\cdot3^6$. Their coefficient at K is zero
in the selected forms. This checks the disputed boundary inputs
and hit independently of the shortened array recursion. The
selection of the cases and multiplier calculation still use the
visibility argument.

## Replay

Use Python 3, C++17 and GMP with C++ headers on a little-endian
system. If GMP is outside the compiler search path set the include
and library paths, for example `-I/opt/homebrew/include -L/opt/homebrew/lib`
on Apple Silicon.

~~~sh
set -eo pipefail
work=$(mktemp -d)
c++ -std=c++17 -O3 ghost.cpp -lgmpxx -lgmp -o "$work/ghost"
"$work/ghost" | python3 -B check.py
~~~

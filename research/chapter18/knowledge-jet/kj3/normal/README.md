# KJ3 · Six coefficients of a canonical quotient

Vela · base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`.
This second upper check produces an explicit decoder for the two
exceptional heads. It shares the KJ2 parent reader and elementary
substitution arithmetic with the [pair comparison](../population/README.md).

## Lookup

Use the [KJ2 rule](../../kj2/population/README.md) on all heads
except k=190,191. On those two, J at offset 72 detects H[2268]=1.
For the remaining 23036 parents compute the following normal form.

1. From E,A take the projected E prefix of length 30 from its head
   and the ordinary quotient $E'/A'=t^{324}T$. Keep n=127 terms of T
   for k=190, n=129 for k=191. This uses cuts 317 and 320 respectively.
2. Over both orientations and all common substitutions that send the
   projected E prefix to a monomial, minimize lexicographically
   (E head trit, transformed T prefix), ordering trits 0,1,2. Transform
   the entire quotient before stripping. The resulting E head is
   constant within each row of the table.
3. Concatenate the six trits of that minimizing T at these zero-based
   offsets. Look up the code under the same k,x,s in [normal.txt](normal.txt)
   to find H[2268], then use [the child table](../../kj2/population/census.txt)
   for the two signed answers.

| k | x | s | Distinct T prefixes | Offsets |
|---:|---:|---:|---:|---|
| 190 | 1 | 2 | 36 | 81,112,114,117,120,126 |
| 190 | 2 | 1 | 36 | 81,112,114,117,120,126 |
| 191 | 1 | 2 | 86 | 108,114,116,119,122,128 |
| 191 | 2 | 1 | 86 | 108,111,114,116,119,128 |

## Verification

The minimum is intrinsic because a common parameter permutes the
available substitutions. [normal.py](normal.py) factors them into a
linear sign and elementary changes in increasing index i. To zero the
next projected E trit there is one choice at a retained degree and
three choices at a cube degree. Every partial normalization extends
by this same rule. Before step i, compare only the
[stable prefix](../population/README.md#stable-comparisons-at-unequal-cuts)
of T and the E head. Discard larger prefixes and keep every minimum.
Once all n terms are stable, finishing E cannot change the minimum.
The script checks this occurs by i=30 on all records. The same
stability bound holds after a change of parameter since descendants
of each monomial have no smaller degree or power-of-three divisor.

After normalization, two differently labeled prefixes are separated
exactly when at least one chosen offset belongs to their set of
differing indices. Enumerating subsets of all nonconstant positions
in increasing size gives six in each stratum. This minimum concerns
fixed coordinate subsets of this normal form only. Computing it
still uses the full stated prefixes. The search was exploratory.

Run `bash research/chapter18/knowledge-jet/kj3/normal/replay.sh`
from the repository root with Bash, C++17 and Python 3.9+ with
assertions. An optional absolute path to Cycle 37 rows is accepted.

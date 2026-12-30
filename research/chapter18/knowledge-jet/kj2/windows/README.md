# Unequal cuts at KJ2

Vela · base `dd308b00691a8598475dfc6796bbae44b529d5c5`.
Use the [KJ2 domain and conventions](../README.md). Full means a
relative cut of 324 in each supplied input. The following are exact
coordinate minima **with the other indicated readings fixed**.

| Inputs and action | Varied | Other cuts | Minimum exclusive cut |
|---|---|---|---:|
| H,A under tangent or either sign | H | A full | 300 |
| H,A under tangent or either sign | A | H full | 300 |
| H,E,A under either sign | A | H,E full | 300 |
| H,E,A under either sign | H | E,A full | 297 |

In particular, among pairs of these three projected windows only H,A
suffice under either sign. The minima in the last two rows cannot
automatically be combined.

## Lower witnesses

The [integer-ghost certificate](edges.txt) gives four matches.
All have x=2,s=1 and exchange depths 6804 and 7128 between children.
In order, their matched exclusive cuts for H,E,A are

* (296,324,324) and (324,324,299) with negative orientation,
* (324,302,299) and (299,299,324) with tangent orientation.

The first two pairs were found by following the [Cycle 40](../../../contact40/README.md)
substitution search on E with the ordinary derivative ratio e/a
or h/e respectively. The last two extend the same k=191 pair as
the [independent review](../review/README.md), choosing a different
input to match to full precision.

[Replay](edges.py) starts with the indicated seed of elementary
substitutions, then matches one projected input greedily. At step i
a change by $t(1+c t^i)$ adjusts the trit i places above the chosen
head of degree d by c times d times the head trit. At discarded
degrees use zero after the seed. The accumulating unit U gives
the substitution $tU(t)$ on the source. **Direct Horner composition**
checks every equality against the target at t or −t. The arithmetic
uses the [KJ1 ghost windows](../../review/README.md#checks-and-precision)
with caps 971 and 2915 inclusive. No search completeness is needed
to verify a lower bound.

## Why H at 297 suffices with E,A full

Use the [H,A test](../population/README.md) except for k=190,191.
All other cases fit since $188+108=296$ and $196+72=268$.
At either exceptional k the population lookup gives one signed
future per x,s,k,H[2268]. It therefore suffices to separate unequal
H[2268] within each x,s,k.

[The reader](ea.inc) verifies aligned E,A and forms the ordinary
quotient $e/a=t^{324}T$ of length $n=324-k$ on all 34554 such
rows, using the Cycle 38 parent reconstruction. Compare E for 30
terms from degree $648+k$. For both linear signs the [sweep](ea.py)
applies the sign to the target before testing tangent maps.

For each nonzero term at offset j put $b_j=3^{v_3(324+j)}$.
Before step i every coefficient with offset strictly below
$\min(n,\min_j(j+i b_j))$ is fixed by all remaining changes.
Indeed Frobenius gives this bound on each monomial, and after any
earlier changes its descendants still have degrees divisible by
$b_j$ and no smaller. At i=1 the bound is at least 81 by direct
check. Group by signs x,s, k, projected E head, these 81 terms
and the first noncube term of the ordinary quotient if present.
That term is fixed under tangent maps because cube degrees stay
cubes. Deduplicate identical retained data within a trit and orientation.

Every tangent substitution factors to finite precision in increasing
i by matching its next coefficient. At a retained E degree there is
one required c, otherwise try all three. Reject only unequal stable
prefixes. Reaching a fully stable quotient with no mismatch would
fail the certificate. All requested E terms fit in the 30 supplied.
The [counts](ea.txt) exclude all 15154 comparisons. This is a
finite argument conditional on the same reductions as the population
study. No Lean verification of the search is claimed.

From the repository root run
`bash research/chapter18/knowledge-jet/kj2/windows/replay.sh`
with Bash, Python 3.9+, C++17, GMP and pkg-config. An optional
absolute path to Cycle 37 rows avoids regenerating them.

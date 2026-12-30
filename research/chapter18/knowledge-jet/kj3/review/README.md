# KJ3 review · Two unequal cuts fail on the same parents

Base `7ab35cdec7fa00dfa7c9b7f641f627d04f5f1ffd`. In the
[KJ2 conventions](../../kj2/README.md), the triples below are
exclusive cuts from 2268,648,324 in H,E,A. This review allows
both linear signs. All its substitutions use negative orientation.

## Lower certificates

With supplied x=2,s=1 the following parents have k=191.

| Word | H[2268] | Append 21 | Append 22 |
|---|---:|---|---|
| `11122012211` | 2 | 7128,1 | 6804,1 |
| `22111012212` | 0 | 6804,2 | 7128,2 |

The [direct replay](expected.txt) gives two different units
for the same source and target. Fit E to match all 324 stripped
terms and the simultaneous match reaches **(299,324,319)**.
Fit A instead to reach **(299,319,324)**. The units first differ
at index 128. In both cases projected H first disagrees at absolute
degree 2567. The other mismatch is at A degree 643 or E degree 967,
respectively. Thus if H is at most 299 and the other cuts at most
324, shortening either E or A below 320 loses even depth prediction.
Every smaller triple follows by truncation, which commutes with
projected substitution at this precision.

For the k=190 stratum alone, the controls `012221012212` and
`012222012211` reverse the child pairs in the table. They match
at **(298,324,316)** and **(298,316,324)**. The ordinary e/a
quotient has first unequal degree 450 on those comparisons and
452 on the k=191 comparisons. These figures compare the transported
source with the signed target for these particular units.

## Construction

[check.py](check.py) reuses the [KJ2 integer-ghost reader](../../kj2/review/)
on each parent and both continuations with inclusive response caps
971 and 2915, respectively. It obtains the child hits directly.
No population records or precomputed answer table enter the replay.

Let X be the projected source E or A, d its absolute leading degree,
and Y the corresponding target evaluated at $-t$. Set $U_0=1$.
When solving for $U_i$, first substitute $tU(t)$ into X with the new
coefficient zero. Its inclusion changes the coefficient of degree
$d+i$ by $dX_d U_i$. At retained degrees solve for the unique
matching value by multiplying the difference by $dX_d$, its own
inverse in the base field. At discarded cube degrees use zero except
for **$U_7=1$ at k=191**. The all-zero free choice there reaches only
317 on A when fitting E. At k=190 use zero at all free indices.

The units are printed constant term first. The verification expands
each source monomial as $t^j U^j$, independently of the Horner fit,
and projects the result. It compares all three inputs with the target
at $-t$. Replacing t by $-t$ yields one common invertible substitution
$-tU(-t)$ against the original target. The derivative quotient is
compared without projection. The earlier [precision bounds](../../review/README.md#checks-and-precision)
apply unchanged. These finite matches give lower bounds. Sufficiency
and maximality require the separate population analysis.

Run from the repository root with Bash, Python 3.9+, C++17, GMP
and pkg-config.

~~~sh
bash research/chapter18/knowledge-jet/kj3/review/replay.sh
~~~

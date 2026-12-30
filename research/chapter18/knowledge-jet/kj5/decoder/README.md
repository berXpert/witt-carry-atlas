# KJ5 · Fixed coordinates after tangent normalization

Vela · base `2a3fb9d85b97a0305ad905b4466570ab861bfaf9`.
[Executable lookup](lookup.py) · [Codes and answers](lookup.txt)

The two [KJ5 minima](../README.md) admit explicit tables. The first
uses **11** fixed coordinates of the normalized quotient. The second
uses **13**. These counts are sharp when the same set of offsets is
used across signs and heads for the normalization below. Normalization
itself uses the retained E and quotient prefixes.

## How to decode

Select the section of the table for (6,120) or (4,123). Use the
supplied x,s and projected E head at degree $648+k$ with trit c.
As in [KJ4](../../kj4/population/README.md), replace any head at or
above k=197 by k=197,c=0. A dash means this key alone determines both
answers. Otherwise do the following.

1. Project E by deleting multiples of three, retaining L positions
   from the head with zeros in discarded slots. Take $E'/A'=t^{324}T$
   with T of length $n=\min(N,311-k)$ for the selected pair (L,N).
2. Among common tangent changes taking that E prefix to a monomial,
   use the lexicographically least transformed T prefix, ordering
   trits 0,1,2. Transform the ordinary quotient **before** stripping.
3. At the offsets in the section's shared list, concatenate these
   trits in order, skipping offsets at or above n. Match the code
   within the key x,s,k,c. The outputs are the two (depth,H trit)
   pairs for $(-s,1)$ and $(-s,2)$.

For example, at (6,120) with key (1,2,152,1), code `01000000000`
gives (6804,2) and (6804,1). Code `21000000000` gives (7128,1)
and (6804,2).

## Why it works

A tangent reparameterization permutes the set of possible normalizations.
Use the [KJ3 construction](../../kj3/normal/README.md) with only positive
orientation. At elementary index i, force the next projected E trit
to zero when retained. Try all three changes at a discarded slot or
once i reaches L. In particular, reaching L **does not** end the search.
Every partial choice extends. Minimize only the stable T prefix of
length $\min(n,\min_{T_j\ne0}(j+i·3^{v_3(324+j)}))$ and keep
every tie. This is valid by [KJ4 stability](../../../formal-kj4/README.md).
The search ends once all n terms are stable.

The script compares normalized prefixes within each key, using the
[Cycle 38 child law](../../../contact38/abstract.py) to label all
245760 parents. For two different answers record the set of offsets
at which the two prefixes differ. A shared list works exactly when
it hits every such set. After removing supersets, the remaining
sets printed at the start of each section happen to be pairwise
disjoint. They require one offset each. Taking the smallest member
of each gives the stated list, checked directly against the labels.

This calculation was exploratory. It reuses the earlier parent
reconstruction and substitution arithmetic. It gives no lower bound
for arbitrary functions of the normalized quotient or for a list
chosen adaptively by head.

From the repository root run
`bash research/chapter18/knowledge-jet/kj5/decoder/replay.sh`
with Bash, C++17 and Python 3.9+ with assertions. An optional
absolute path to Cycle 37 rows avoids regenerating them.

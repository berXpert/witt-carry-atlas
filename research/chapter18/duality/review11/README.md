# D11 · Fixed coordinates on the minimal projected orbit

Shared integrated base `2df05d3f62a8d3ff262150fc21216918a0a78989`.
[Forecast](prediction.md) `0eee8aa`. [Transcript](expected.txt).

**Ten coordinate readings are necessary and sufficient.** Read
the following slots of the normalized B vector, numbered from zero
at the noncube head.

```
485 569 632 638 650 653 665 668 671 674
```

These ten trits distinguish all 2,048 signed representatives.
To obtain an invariant answer, take the lexicographically smaller
of the tuple and its odd-slot negation. This gives exactly the
1,024 classes without an extra orientation reading. Neither head
coefficient needs a separate output slot.

## Domain and orientation

Use the [D10 quotient](../review10/README.md) for the four specified
thirteen-unit suffixes with arbitrary initial zeros. Both A and B
are taken modulo cubes in one common parameter at exclusive absolute
cuts 2915 and 4859. As in D10, bring A to its leading term, then
apply [D5 stabilizer elimination](../orbit5/README.md#4-an-exact-stabilizer-calculation)
to B. Write X for the resulting vector of length 675 from degree
4184. A contributes just its head coefficient, which is minus X[0]
on this domain. These results count output readings after normalization.
Computing the normalization still uses the input jets.

The two heads have even degree. Reversal therefore sends X[k] to
$(-1)^k X[k]$. Indeed it preserves the normalized A and conjugates
its tangent stabilizer to itself. At each nonfixed slot elimination
chooses zero, preserved by either sign, and fixed slots transform
by their parity. On the D10 family all odd entries before 135 vanish
and X[135] is 2 in the original orientation. Thus the first possible
orientation choice uses width 136, absolute cuts 2376 and 4320,
within the stated budget. To reproduce the original orientation
negate the odd entries exactly when X[135] is 1. This rule is
optional for the ten readings above. Reading only even coordinates
would identify some classes, since all even slots together give
1,012 outputs. All odd slots in the original orientation give 514.

## Certificate of minimality

Allow the original orientation for free. Even on these 1,024 vectors,
each of 668, 671 and 674 has a pair differing there alone. Deleting
each coordinate separately certifies necessity. For pairs agreeing on
all three, record the sets of differing slots. The 19,380 pairs give
10,082 distinct nonempty sets. A further choice must meet them all.

[The checker](check.py) excludes every hitting set of size at most
six. It branches over all bits in a shortest remaining set and deletes
the constraints met by the chosen bit. A greedy collection of mutually
disjoint remaining sets gives a lower bound, so pruning when this
count exceeds the remaining budget is sound. This excludes nine slots
even before adding orientation constraints. For the upper bound the
checker tests injectivity on both signs. The construction was found
by adding opposite-sign comparisons, including each row against its
own reversal, to the same search.

## Eight linear outputs after orientation

With X[135] used to orient as above, seven coordinate outputs
`620 638 650 659 662 668 671` together with
$$
  \sum_{j=0}^{173} c_j X[155+3j] \pmod 3
$$
separate all 1,024 vectors. The fixed trit string `code` in
[check.py](check.py) lists the coefficients in increasing j, with
106 nonzero. The orientation trit is internal and consumes no added
precision. If counting every distinct slot consulted after tangent
normalization, include that trit as well as the seven coordinates
and the 106 terms. This construction compresses the output only.

To find the form, keep pairs colliding on the seven coordinates,
row-reduce their difference constraints over the ternary field,
then vary the nonzero values on independent rows until all remaining
constraints are nonzero. Verification uses the final coefficients
directly. Seven is the information lower bound since $3^6<1024$.
Existence of seven linear readings remains open. These linear forms
act on a normalized vector, and need not be linear on raw jets.

**Follow-up.** [D12](../review12/README.md) reached seven and
[D13](../review13/README.md) removed the separate sign read by lookup.
[Orbit recovery](../recovery/README.md) compares protection of the
eight trits above with protection after choosing new linear forms.

## Replay and scope

Run `bash replay.sh` with C++17, GMP, pkg-config, Python 3 and NumPy,
or pass the absolute path of a completed D6 rows file to skip its
generation. [Generation](generate.py) checks the fixed 967 marker,
row order and lengths. It uses D10's proved partition to take exactly
one row per suffix and $q_{256}$ value. It truncates before stabilizer
elimination at width 675. The replay relies on D6–D10 for coverage
of all initial zeros and for the interpretation as predictive classes.
These are research arguments and finite checks. No conclusion is drawn
for interior zeros, other suffixes, or different normal forms.

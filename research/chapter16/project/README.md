# Coefficient projection preserves the full response geometry

Base `50a886d884361ef3f7a5b01b894d930fa70d2cd4`. Fix a prime $p$
and a length $n$. Select a list of ordinary coefficient degrees and
suppose the resulting $p^n$ numeric response vectors, one per word,
are linearly independent over the prime field.

[Local.lean](../../../lean/WittCarryAtlas/Project16/Local.lean)
proves that independent vectors can be sent to any prescribed labels
by a fixed linear map. In particular a decoder at the output site
recovers every original polynomial. The same decoder inverts
projection on the entire linear span of the original responses.
Since projection itself is linear, a realization of either tensor
can be converted into a realization of the other just by composing
the output map. This geometric consequence uses the model's convention
that a local linear map at the existing site has no wire cost.

The theorem `preserved` treats any cut. Write $U$ for the assignment
set on the side away from the output and $V$ for assignments on the
output side. Fixing just one assignment in $V$ suffices if distinct
elements of $U$ still produce distinct words. Evaluating at that
assignment projects the cut rows to an independent subfamily.
The two cut ranks therefore both equal $|U|$.

[Witt.lean](../../../lean/WittCarryAtlas/Project16/Witt.lean)
uses the genuine response polynomial and coefficient projection.
For the line with the output at the end, `line` gives rank $p^j$
at every split $n=j+s$, including the output cut. The theorem
`minimum` proves that at least $p^n$ scalar coordinates are necessary
for projected independence. This concerns linear decoding. The
[Chapter 15 readings](../probeslean/README.md) can identify a word
with fewer coordinates by nonlinear decoding.

[Schedule.lean](../../../lean/WittCarryAtlas/Project16/Schedule.lean)
uses the [Atlas degree schedule](../independence/README.md) indexed
by the $p^n$ exponent vectors. The theorem `scheduled` proves
independence of the projected responses under the following two
conditions on each transformed polynomial.

* Its coefficient at its own scheduled degree is nonzero.
* Its coefficients at larger **scheduled** degrees vanish.

There is no condition at intervening degrees. In any hypothetical
dependence of projected transformed rows, the largest active scheduled
degree isolates a single nonzero term. The projected transformed rows
lie in the span of the original projected rows and have the same count,
so their independence suffices. The theorem `of_topTerms` derives the
result from the stronger existing top-term hypothesis. Neither the
triangular hypothesis nor universal independence is assumed as an axiom
or proved for arbitrary length here.

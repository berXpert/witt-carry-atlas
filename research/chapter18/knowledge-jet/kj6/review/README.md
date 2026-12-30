# KJ6 review · 28 points force at least four shared linear readings

Base `f554ca67e66f7ef735916b2d9d37800f0129ecef`.
One obstruction works for both [KJ5 normalizations](../../kj5/decoder/README.md).
It uses 42 actual parents, all with k=191, and different **depths**
within each conflicting pair. It applies even when the matrix can
read every coordinate of the normalized quotient.

## The obstruction

Embed the following points in the complete normalized vector with
the five trits in order at offsets **111,114,116,117,119** and all
other coordinates zero.

~~~text
00000 11112 22221 00221 22112 11000 21200
01021 01212 21121 20212 02012 10121 12100
12021 02200 10012 20100 12012 02221 22100
01200 11021 21112 20001 10210 12212 02121
~~~

These are auxiliary points. They need not occur as observations.
For each pair, take their difference up to multiplication by a
nonzero scalar in F3, choosing first nonzero trit 1. The 378 pairs
give 64 distinct directions. [The certificate](expected.txt) gives
two words per direction. Within each pair the supplied x,s,k,c
agree and the two depth lists differ. Their normalized vectors have
that exact difference up to sign, **zero outside the five offsets**.

Any successful common linear map must therefore separate the 28
points. An equality on two would kill a certified difference and
force identical readings for two parents with the same supplied key
and distinct answers. Three trits have only 27 outputs. This excludes
all maps with at most three rows, even with an arbitrary downstream
decoder. The argument uses the same matrix across keys. It gives no
such bound for matrices selected separately by key.

## Direct normalization

The [replay](clique.py) starts from [short words](words.txt) with
zero or one initial zero. It uses the [KJ1 ghost arithmetic](../../review/README.md#checks-and-precision)
at inclusive response caps 971 for parents and 2915 for children.
Both continuations are computed directly. The choice of parents was
exploratory, using a search for sets with pairwise conflicting
differences followed by removal of redundant words. The verification
uses neither a population table nor the KJ5 normalization program.

At k=191 the projected E head degree is 839, and the projected A
head degree is 515. Both nominal quotient lengths 120 and 123 clip
to 120 under the raw cut 311. The last three entries of the longer
normalized vector are padded with zeros. Form $E'/A'=t^{324}T$,
retaining the ordinary series, including cube degrees.

For a tangent substitution $tU(t)$, the stripped quotient becomes
$U^{324}T(tU)$. For every nonzero coefficient at offset j the
script checks
$$
 j+4\cdot 3^{v_3(324+j)}\ge120.
$$
Indeed if two units agree below degree four, their powers of
exponent $324+j$ agree below degree $4\cdot3^{v_3(324+j)}$ by
Frobenius. Thus only $U_1,U_2,U_3$ can affect the quotient here.

To reduce the projected E prefix to a monomial, $U_1$ is free
because 840 is discarded. At degrees 841 and 842 the next
coefficient $U_i$ changes the trit by $839\,c\,U_i$. This determines
$U_2,U_3$ uniquely for each $U_1$. The six-term version also
discards 843 and can solve for $U_5$ at 844 after choosing $U_4=0$.
Every four-term solution extends and gives the same quotient as
its extension. The script takes the least of exactly three candidate
prefixes in lexicographic order. It records the winning vector
for each parent sparsely and checks conflicts using all 120 positions.

This is a finite lower certificate. Existence of a successful
four-row matrix and the cost of acquiring the jets are separate
questions.

From the repository root with Bash, Python 3.9+, C++17, GMP and
pkg-config run

~~~sh
bash research/chapter18/knowledge-jet/kj6/review/replay.sh
~~~

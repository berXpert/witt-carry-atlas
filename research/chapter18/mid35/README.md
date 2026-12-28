# Two independent midpoint trits at every sparse target

Base `e6419552126ddee2522d81a361bdd2993674d310` ·
[forecast](prediction.md) · [refinement](continuation.md) ·
[replay](verify.py) · [results and example words](expected.txt)

**Research theorem.** Fix any initial zero count, then a first
unit $-\ell$ and n further unit pairs. Put $M=3^n$ and use
the original parameter. In the [sparse lists](../support/README.md)
write $X_i=A[3M-M/3^i]$, $Y_i=B[5M-M/3^i]$. For $m\ge4$
and **every** $n\ge30m-45$ prescribe simultaneously

* $X_0=\ell$, arbitrary $Y_0$ and arbitrary $X_i,Y_i$ for $1\le i\le m$,
* any of the nine pairs $(u,v)=(A[3M],B[5M])$.

There exists a word realizing these data. The very same
unit string works for all initial zero counts. For $1\le m\le4$
already $n\ge16$ suffices by finite calculation. The bound is
constructive and its constant has not been optimized.

Thus each fixed target allows all values of either exact
midpoint at every sufficiently large length. Even imposing
the two trits keeps the necessary and sufficient length scales
linear by the [sparse counting bound](../cost34/coverage.md).
The theorem concerns the midpoint itself. Later offsets,
derivatives, contact, and the effects of subsequent prescribed
pairs are separate questions.

## Midpoint propagation and a seed exception

For pair $(p,q)$ let $z=Y_0-p$ be the new second constant.
From five units onward the midpoint map is
$$
 v'=v+p\ell u,\qquad u'=(1+p\ell)u+qzv'.
$$
This is the [linear recurrence](../cost25/README.md#two-vanishing-multipliers)
at offset zero. For clarity set $d=2M$ at input. Through
absolute degree $9M$ the first output is
$A^3+pA^4-q(B-pA^2)^2$. Through $15M$ the second is
$(B-pA^2)^3$. Indeed the [auxiliary estimate](../delay15/README.md#uniform-auxiliary-window)
for odd input length at least five puts the degree-27 powers
at orders at least $27\cdot 2d/9$ and $27\cdot d/3$,
strictly past $9M$ and $15M$ respectively. The remaining
unit terms in the first comparison start at $5d$ or higher,
and in the second at $8d$ or higher. Two positive offsets
in a stripped input total at least $4M/3>M$ by sparse
support. Reading those two coefficients gives the formula.

At one unit the vectors are $(1,0)$ for first digit 1 and
$(2,1)$ for digit 2. For the first pair use the formula,
and at the **second pair subtract one from its first output**.
Here this two-step prescription is certified as a whole.
Applying the homogeneous rule twice misses that term.
For example the word 11111 gives $(0,2)$ instead of $(1,2)$.
At three units the initial depth-one input raised to the
27th power can reach precisely the first new midpoint.
We avoid applying the later estimate there.

The [finite check](verify.py) uses the [scaled ghost machine](../../../exploration/coverage08.py)
at degree five for the seed and at 45 for the five-unit
responses. It tests equality of complete zero states after
one and two zeros at degree five, and after 18 and 19 zeros
at degree 45. The 19 prefixes of zeros times 32 five-unit
strings give 608 exact checks of the sparse lists and both
midpoint trits. No extrapolation from single coefficients
is needed to cover all zeros.

For completeness the homogeneous transition is singular
when $p=-\ell$. In the [previous construction](../cost34/coverage.md)
a zero-fiber step $D_p$ acts on midpoint vectors by its
displayed matrix at slot variable one. One of the two
signs has image on the second axis and kills the first axis.
The other has image on the first axis. Thus one order of
the two steps is zero and the other squares to zero.
Every old two-copy swap block kills the entire vector.

## Three-pair matrices

Write x for the slot variable. Sparse matrices act modulo
$x^{m+1}$ and midpoint matrices are evaluated from the
**untruncated polynomials** at $x=1$. Work at $Y_0=0$.
Take three consecutive pairs with $p=\ell$ throughout
and second digits $-a\ell,b\ell,1$. Their successive
$qz$ are a,b,0. At intermediate step j the second sparse
polynomial carries an additive $j\ell$ which cancels
against $z=-j\ell$ in the first update and disappears
at step three. Thus the action on the sparse column is
$L_0 L_b L_a$, where
$$
 L_k=\begin{pmatrix}1+(1+k)x&kx\\1&1\end{pmatrix}.
$$
The same product at one acts on the midpoint column by
the propagation formula. Put $t=1+x$. For $(a,b)$ equal
to $(1,-1),(-1,1),(-1,-1)$ respectively we obtain
$$
 H=\begin{pmatrix}t^2&0\\0&t\end{pmatrix},\qquad
 J=\begin{pmatrix}t&tx^2\\0&t^2\end{pmatrix},\qquad
 C=\begin{pmatrix}1-x^2&tx\\-x&1\end{pmatrix}.
$$
All have determinant $t^3$, invertible in both calculations.

The first forecast that these fixed-p triples alone should
reach every sparse target was false. Write
$(a_1,b_1,c_2)=(X_1,Y_1,X_2)/\ell$. The quantity
$$
 2c_2-a_1^2+a_1+b_1^2-b_1
$$
is invariant. Indeed the increments in these three slots
under H,J,C and the fourth triple $(1,1)$ are
$(-1,0,1-a_1),(1,0,a_1),(0,-1,b_1-1),(0,1,-b_1)$.
The finite closure from a single test start reaches only
27 of 81 possibilities at width two and one third at
widths three and four. We allow both p in a bounded prefix.

## Interpolation with one extra height

As in [the two-block argument](../cost34/coverage.md), at each
height $h=0,\ldots,r-1$ use two copies of H then J in
application order. Reverse the first $c_h=0,1,2$ copies.
Insert one H between heights. This uses $5r-1$ triples
or $15r-3$ pairs. The diagonal products F,G are fixed.
The second coordinate becomes GY and the change in the
first relative to the default is
$$
 F t^{-1}x^3Y \sum_{h=0}^{r-1} c_h t^{-h}.
$$
Indeed $HJ-JH$ has only upper right entry $t^2x^3$.
Each copy has diagonal $t^3,t^3$ and the preceding
second-to-first diagonal ratio is $t^{-h}$. Off-diagonal
changes add exactly in triangular products.

When $Y_1\ne0$ the prefactor has order four, and the
same expression at one with Y replaced by v has nonzero
prefactor whenever $v\ne0$. The choices thus freely
specify $X_4,\ldots,X_{r+2}$ **and** the first midpoint
trit. Indeed a polynomial of degree below r in $T=t^{-1}$
that vanishes through the $r-1$ sparse conditions has
$(T-1)^{r-1}$ as a factor since $T-1$ has order one.
At $x=1$ we have $T=-1$, so the extra zero forces that
polynomial to vanish identically. This argument also
works for $r=1$, with no sparse conditions.
When the input midpoint is zero, use the first $r-1$
heights for the sparse conditions and set the last
choice to zero.

## Exact-length realization

The prefix table starts at either first sign and records
the two lists through slot four, padding by zeros, and
both midpoint trits. Update each key by each of the four
actual pairs at each level, retaining one path per output.
The initial two steps use the seed rule above. At exactly
16 pairs the [enumeration](expected.txt) reaches all
$3\cdot9^4\cdot9=177147$ keys at each sign. Every
larger length is possible by appending copies of $(\ell,1)$
and undoing them on the target before table lookup.
This is invertible on sparse jets and on midpoint vectors.

1. Reserve zero to two final pairs $(\ell,1)$ to obtain
   the specified second constant z from zero, using
   $-z\ell$ pairs modulo three. Undo them. Reserve before
   them $h\in\{0,\ldots,5\}$ copies of C. Undo these
   so the target just before the suffix has $Y_1=\ell$,
   and either zero midpoint or nonzero second midpoint.
   Indeed C subtracts $\ell$ from $Y_1$, fixing h modulo
   three. The two options differ by $C^3$. At one the
   lower left entry of $C^3$ is nonzero since $C(1)^2=C(1)+I$.
   Thus the two inverse images of a nonzero vector cannot
   both lie on the first axis.
2. Use a first block with $r=m-3$, one C and a second
   block with $r=m-2$. Invert their default choices on
   the pre-suffix sparse target. This gives $Y_0=0$ and
   $Y_1=-\ell$ at the prefix output. Prescribe through
   slot four there, with midpoint $(0,1)$ if the final
   target midpoint is nonzero and $(0,0)$ otherwise.
3. The first block sets $X_4,\ldots,X_{m-1}$. Through
   C its changes enter Y as $-x\Delta X$, freely setting
   slots five through m. The second block multiplies Y by
   a fixed unit. At the midpoint the same changes enter
   the second trit through $-\Delta u$, independently
   setting that trit in the nonzero case. The zero case
   stays zero. The second block now has $Y_1=\ell$ and
   the required nonzero second midpoint if applicable.
   It therefore sets all remaining first slots four
   through m and the first midpoint as required. Lower
   prescribed coefficients are undisturbed. Apply the suffix.

The two blocks cost $30m-81$ pairs in total. Including
the middle triple, at most 17 suffix pairs and 16 prefix
pairs gives $30m-45$. Any extra length goes to the prefix.

## Replay and scope

From this directory run

~~~sh
set -eo pipefail
python3 -B verify.py | diff -u expected.txt -
~~~

Besides the exhaustive low calculations, this checks
486 constructed targets at widths 4,5,10, including all
nine midpoint pairs for each selected sparse jet. It
prints two example unit strings at width 42 for the
[24-division input lists](../cost32/triangular.txt)
with prescribed midpoint $(1,2)$ **before** appending
the division pairs. These long strings are verified by
the proved recurrence. Only the short seeds use direct
ghost reconstruction. No claim about uniform random
sampling of midpoint trits follows.

# KJ2 · Sharp joint cutoff

Vela · integrated base `dd308b00691a8598475dfc6796bbae44b529d5c5` ·
[Population](population/README.md) · [Independent review](review/README.md) ·
[Unequal cuts](windows/README.md) · [Lean](../../formal-kj2/README.md)

**The least common exclusive cut is 300.** This holds for the triple
H,E,A and for the pair H,A, under tangent changes or either orientation.
It holds both for the two depths and for both signed answers.

## Domain and cut convention

Use the [Cycle 39](../../contact39/README.md) ten-unit parents.
Take initial zeros, five arbitrary units, one zero and units b,a,c,p,q
in order. Supply $x=-b$ and $s=b-a-p\ne0$ over F3. Predict the
depth and leading H trit on each continuation $(-s,j)$ for j=1,2.
Project away degrees divisible by three. One invertible substitution
acts on every supplied input. A common cut C keeps degrees strictly
below $2268+C,648+C,324+C$ respectively. At C=300 these endpoints
are **2568, 948, 624**.

## Why 300 works

[KJ1](../signed/README.md) gave 305. The only obstacle to 300 was
the head at relative degree 196. Its absolute H degree 2464 is even,
so its trit survives either linear sign. Keep this trit there and
shorten the test to offset 72. At all other measured heads the
last required relative index is at most $191+108=299$.

The [census](population/census.txt) also eliminates E. Find the first
projected H degree $2268+k$, pooling everything at or above k=197.
On lower heads test the first nonzero offset of
$J=H'+s t^{1944}A'$ from $2267+k$. Only 72, 108 and a zero prefix
need distinguishing. The [51-key rule](population/README.md#decoder)
uses all 245760 parents and returns H[2268] as well as both children.

Equivalently scan the projected trits
$H[2268+i]+s A[324+i]$ from i=k up to the same endpoint. The
derivative multiplies both by the same nonzero trit at retained
indices. The shift is valid under a common parameter to this
precision because $1944=8\cdot 3^5$. The [Lean result](../../formal-kj2/README.md)
treats projected precision and the stripped derivative quotient.
The census and its underlying parent reduction remain external.

## Why 299 fails

With x=2,s=1 the [direct replay](review/witness.txt) matches
`11111012211` to `11111012212` below cut 299 by one tangent
substitution on all three inputs. Child 21 has depths 7128 and 6804,
respectively. Child 22 reverses them. This excludes every decoder
at that cut, including a decoder using the entire simultaneous orbit.

For [unequal windows](windows/README.md), H,A alone each need 300
even when the other is full. With either orientation and the two
other inputs at 324, A still needs 300 while H needs 297. The latter
uses a separate search on E,A at k=190,191. These statements apply
to the stated finite domain. They give no recognition test on
unrestricted words or under independent parameters.

See [replay commands](../../../../CHECKS.md#kj2-sharp-joint-cutoff)
and the [next question](../../ROADMAP.md#kj2--sharp-joint-cutoff).

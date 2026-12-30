# Independent KJ1 review from the integer ghosts

Base `2d7f5306e5537ff0df6f4f7c549898a6b2a73c2e`. Direct finite
checks of every tied ten-unit parent with **zero initial zeros**
and both of its twelve-unit children. This slice of 768 parents
realizes all 51 keys of the [signed census](../signed/), including
both exceptional sign choices at k = 196. The [certificate](audit.txt)
reproduces its entire 21-row compressed lookup. Coverage of all other
initial-zero states still depends on the population argument. There
is no Lean or unrestricted recognition claim here.

## What fails and what survives

* For `11111021121`, `11111021122`, `11111021221`, the signs are
  x = 1, s = 2 and projected H,E,A heads are (2459,1), (839,1),
  (515,1). All give Q,N heads (9720,2), (5028,2), yet the children's
  depth pairs are (7128,6804), (6804,7128), (6804,6804).
* At x = 2, s = 1 and R,S heads (1620,1), (1944,2),
  `11111011121` has H[2268] = 1 and Q order 9828. The relative-72
  prediction fails with those hypotheses alone.
* For $F=1+s h a^5/e^6$ the triple gives (108,2), clipped, (72,1).
  Clipped means zero through 108. The pair `11111012211` and
  `11111012212` agrees through 107 and gives clipped versus (108,2).
  Their projected heads coincide. At k = 196, `12211012211` and
  `12211012212` both give order 108 with different trits 2 and 1,
  respectively. Thus the F order alone with x,s,k loses a distinction.
* The [Cycle 39](../../contact39/) weak-quotient pair and the
  [Cycle 40](../../contact40/) and [41](../../contact41/) lower pairs
  all split by Q and by F. Horner substitution with the published units
  verifies the prior projected H, ordinary R and projected E matching
  lengths, including the negative target orientation in Cycle 40.
  The extra A input matters when comparing these experiments.

## Checks and precision

[The script](audit.py) shares only the [integer-ghost engine](../../contact38/ghost.cpp)
and the earlier substitution witnesses with the prior computations.
It builds A,B separately for every word, including both continuations
$(-s,j)$, and obtains the child hits directly, without the twelve-unit
lookup law or the eight-unit parent reconstruction. Supplementary
controls with initial zeros are outside the 768 counts.

For m = 324 on parents and 972 on children, the ghost cap is 3m−1
inclusive. Strip m from A and 2m from B. Keep m coefficients of
each, compute E and then H stripped by 7m, using trits m/3 through
2m/3−1 of stripped E for the cube. Thus parent H,E,A are available
below 2592,972,648. Child H is below 7776. Base 65536 convolution
is exact since each digit is at most 4m. All tested words, including
the extra controls, use at most 18 ghost stages with the two response
digits, so $2916\cdot3^{38}<2^{128}$ and $21\cdot3^{18}<2^{64}$.

Take $tD$ on the stripped inputs. For stripped visible orders i,j,k'
the common relative width is $324-\max(i,j,k')$. Compute Q by
Newton reciprocals and N by direct products, aligning their summands
separately. Both leading terms are visible for every word checked.
The F test on i below 197 uses only 109 terms on aligned rows.
An early trial inverted the ratio and flipped leading signs. The
correct $F=(S^5+sR^6)/S^5$ now also satisfies the separately tested
$Fe^6=e^6+s h a^5$ throughout that window.

The first table pools all i ≥ 197 and records 109,0 for either an
unused or clipped F. The second groups i by lower endpoints 152,
188,196,197. Witness records start with the fields used in the slice
digest, in lexicographic word order for the digest only. These are
word, x, s, i, H head trit, H[2268], Q and N orders and the two
depth/trit pairs. EA gives stripped orders and head trits. RS uses
absolute quotient orders. Odd Q,N leading trits are omitted.

## Reproduction

From the repository root with Python 3.9+, C++17, GMP and pkg-config,
run the standalone test or include the optional row-for-row comparison.

~~~sh
d=research/chapter18/knowledge-jet
bash "$d/review/replay.sh"
tmp=$(mktemp -d)
bash "$d/population/replay.sh" - "$tmp/slice"
bash "$d/review/replay.sh" "$tmp/slice"
sed -n '/^x s band/,+21p' "$d/review/audit.txt" | diff -u <(sed -n '/^x s band/,$p' "$d/signed/expected.txt") -
~~~

The last comparison uses Bash. All 768 rows agreed with the census
export and the compressed tables matched exactly.

# Predicting a cutoff without finding every pair

The [forecast frozen before the full census](https://github.com/berXpert/witt-carry-atlas/commit/cd3c7e7c302afa54f98a563306837f311fccb3b2)
got all four thresholds right. It missed 1,470 vulnerable pairs.
This distinction matters for the next experiment.

## What we predicted

Use the Cycle 4 [candidate rule](../suffix4/README.md). Within each
fourteen-digit prefix, retain opposite flags with matching formal
responses through weight 161. For residues 0, 1, 2 there are 4, 10,
10 suffix pairs respectively. The [predictor](predict20.py) takes
only the 4,096 ghost seeds and makes 32,512 comparisons. This tests
all candidate routes, including ones that failed at eighteen digits.

Here d = 1944. Each formal weight is d/4 = 486 degrees. The inclusive
limit 80676 has weight 166. We carry weights through 23, 59 and 167
for the successive A rows. These lie below the omitted terms at 24,
72 and 216. In normalized variables A is available through relative
degree d, and Z through d/2. When a larger precision in Z appears
necessary its power is divisible by three, so the first omitted term
is stretched past the limit. The script checks the inequalities.
For these data all four changes are visible for every candidate.

For each pair let $k_j$ be its j-th differing degree. Forecast the
first usable endpoint by the maximum $k_1$. Retain all pairs still
short there, with their first four changes. The [independent census](../twenty/README.md)
starts from the same seeds and recurrence and makes no prefix or
suffix selection.

| Statistic | Forecast | Census |
|---|---:|---:|
| First flag separation | 80136 | 80136 |
| Safe after one erasure | 80352 | 80352 |
| Safe after two erasures | 80514 | 80514 |
| Safe after three erasures | 80568 | 80568 |
| Short pairs at 80136 | 3107 | 4577 |
| Participating words | 4581 | 6373 |

Every predicted pair is present with all four positions correct.
The [comparison](comparison.txt) finds 942 missed pairs sharing 12
digits, 524 sharing 13 and four sharing 18. The last four meet the
shared-prefix requirement but fail the formal filter. The first miss
in lexical order is 12011111211211121121 versus 12011111211221122222.
Its left-minus-right changes are +1 at 80082 and 80109, then −1 at
80136 and 80163. The last missed fourth change occurs at 80316,
before even the second threshold. At the first threshold every pair
is already separated, as verified by the independent sort.

## Why 80568 is three times 26856

Let w be 210221121122 or 210222121122. Use left-minus-right differences
with these tails appended to w.

| Difference | Left tail | Right tail |
|---|---|---|
| $D_{18}$ | 112212 | 122121 |
| $D_{20}$ | 11211211 | 11221121 |

Pull the new suffix polynomial back through the inserted 11. In the
twelve-digit variables, add the cube of the old suffix polynomial.
Through degree 80595 the sum is

$$
-Z^{54}+A^{63}Z^{27}-A^{90}Z^{15}-A^{117}Z^3
+A^{95}Z^{13}+A^{104}Z^9-A^{122}Z.
$$

The [calculation](bridge.py) specializes this to the twelve-digit
ghost rows. For both stems the only term left is $-t^{78732}$, so

$$
D_{20}=-t^{78732}-D_{18}^3\pmod{t^{80596}}.
$$

The new first change pushes the old first three changes into slots
two through four. Cubing sends 26784, 26838, 26856 to 80352, 80514,
80568. The old fourth change at 26865 becomes the **fifth**, at
80595. This also explains the signs. Of 352 twelve-digit stems with
residue 2, only 68 give this same monomial residual. There are
[39 distinct residuals](bridge.txt). The identity is conditional on
the stems and suffixes, and alone cannot bound all competing pairs.

## Fixed-window cost for three known erasures

A check is one ternary symbol calculated from already available
readings. Erasures may remove checks. The [verifier](compare.py)
contains the actual check matrices as columns indexed by degree.
Unlisted columns are zero. It checks every signed short direction
and computes the ranks of the exhibited maps by counting their images.

| Inclusive last degree | Minimum linear symbols | Rank of exhibited map | Minimum unrestricted symbols |
|---|---:|---:|---:|
| 80136–80243 | 4 | 4 | 3 |
| 80244–80270 | 3 | 3 | 3 |
| 80271–80351 | 3 | 1 | 3 |
| 80352–80513 | 2 | 1 | 2 |
| 80514–80567 | 1 | 1 | 1 |
| 80568 onward | 0 | 0 | 0 |

Before 80136 opposite flags collide. No function of those readings
can restore them. After separation a decoder can always append copies
of the flag itself. This may be expensive to compute. For shortest
distance m the exact unrestricted minimum is max(0, 4 − m), by the
[distance argument](../formal5/README.md). In each interval the
construction at the left endpoint remains valid as readings accrue.

Through 80243 both singleton directions on 78732 and 80028 and both
relative signs of their pair survive. With three linear checks each
singleton column must be nonzero in all three rows. Each row then
cancels one of the two relative signs. Across three rows one sign
loses at least twice, leaving distance at most three. This proves
the fourth check necessary. At 80244 the distance lower bound
becomes attainable by three different checks. At 80270 exhaustive
testing of the ten active coordinates still rules out a single
repeated linear separator. At 80271 three repetitions of

$$
a_{78732}-a_{79704}+a_{80109}+a_{80217}+a_{80271}
$$

work. This is an example of rank falling while symbol count stays
fixed. The table does not claim all the exhibited ranks are minimal.

# 16.15 · Where does reversal first fail?

Base `fd070d9cba0c95cb8950c2cf7cf15c49816150ad`. Finite census, with
a separate calculation in a normalized power series parameter.

**Every failure through length twelve belongs to a pair starting with
122 and 211.** These prefixes are necessary in this census and far from
sufficient. The polynomial responses already differ earlier under the
normalization below. The unrestricted prefix question remains open.

[Cycle 25](../roots/reversal.md) follows the original gap into the high branches and summarizes the length-thirteen evidence.

## Census

Write −w for digitwise negation, exchanging 1 and 2 while preserving 0.
For a tie $e=2d$, compare $E(w)=(d(w1),d(w2))$ with the reversed
$E(-w)$. A failure is any mismatch, even when the larger entries agree.
We include leading zeros and count each exceptional pair once, taking
the lexicographically smaller member as representative. The negative
of every tie was also tied through twelve.

| Length | Tie words | Ties starting 122 | Exceptional pairs | Different parent depths |
|---|---:|---:|---:|---:|
|1–6|312| |0|0|
|7|714|34|2|0|
|8|1,830|54|0|0|
|9|6,266|260|9|0|
|10|17,126|558|0|0|
|11|55,194|2,218|42|4|
|12|157,030|5,430|12|12|

Of 797,160 nonempty words, 238,472 are ties. There are 65 exceptional
pairs. The longest common initial segment on the representative side is
exactly 122. The two earliest pairs share 1222, but 122111111 already
breaks the longer pattern. The words 122 and 211 themselves give (12,15)
and (15,12), a successful reversal.

At eleven the absolute differences of the larger orders are
3, 4, 9, 10, 12, 15, 20, 28 and 45. At twelve **eight pairs have equal
larger orders**. For example 122211120101 gives (1458,1128) against
(1160,1458) for its negative. The other four show a difference of 20.
This disproves an odd-length-only rule. All twelve descend from one of
the length-seven exceptions. See [full output](results.txt), with each
exception printed as word, d, e, positive and negative child orders,
then the four measurements on its negative. The d and e summary rows
also compare all words, regardless of tie status.

## Position matters

For each exceptional suffix we tried all 27 replacements of its first
three digits. No prefix other than 122 or 211 worked. Four of the 42
length-eleven representatives allow either orientation with the same
suffix. This reuses the census. [Controls](controls.txt) also check
every recorded signed order through eleven against the next level and
both cached sets of distinct edges at eight and nine.

[Padding](padding.txt) is a targeted test beyond the census. Prepend
one, two or three zeros to both words in each pair. **All 195 comparisons
restore reversal**, with ties retained. Each new common edge equals
one of the original edges after aligning signs. For each padding length
52 match the representative and 13 match its aligned negative.
The test establishes neither arbitrary padding nor a result for all
words of lengths 13–15. In particular an internal occurrence of 122
alone cannot predict failure.

## The earlier difference in coefficients

Set $x=U([])=-t-t^2$. It has a compositional inverse since the linear
coefficient is a unit. Evaluate $P_w(x)=U(w)(t(x))$ and compare it with
$Q_w(x)=-P_{-w}(-x)$. The choice makes the empty responses identical
and preserves orders. By the empty-word identity $B([])=-x^4$ and the
signed child rule,

$$
P_1=-x^2-x^4,\qquad Q_1=-x^2+x^4.
$$

The first difference is at degree four. That is a coefficient difference,
distinct from the later four-degree difference of orders.

| Prefix | Order of P | Order of Q | First difference | First difference with leading zero |
|---|---:|---:|---:|---:|
|1|2|2|4|5|
|12|4|4|6|7|
|122|6|6|11|13|
|1222|15|15|17|20|
|12221|18|18|29|31|
|122211|36|36|47|49|
|1222111|54|54|90|93|
|12221112|141|145|141|148|

At the last step the difference reaches the leading term. With the
extra zero the two orders are both 141, and the first difference at
148 cannot affect them. Replacing 122 by 121 in this example gives
orders 126 and 126 with first difference 138. The same trace of degrees
holds on the second exceptional path 12222112. These comparisons
describe detection of a discrepancy. They do not prove that a single
early coefficient causes the later split.

[Independent replay](cause.py) solves the inverse series through degree
149 and uses two Witt additions with integer ghost arithmetic. First
compute the tail Y of [1]+[t(x)]. Since the input is the Teichmüller
head plus the Verschiebung of the word, the positive coordinates of
the total sum are Y plus the word in Witt arithmetic. Negating that sum
at −x is coordinatewise negation at an odd prime. The script compares
the last coordinates with the two aligned tails. [Output](cause.txt).

## Computation

[Scanner](scan.cpp) implements the residual ghost recurrence used in
[16.8](../symmetry/README.md). Each step subtracts a digit lift
raised to successive powers of three and divides by three exactly.
The constant coordinate is the input digit. Lifts modulo three suffice
since cubing increases the congruence precision by one. GMP polynomial
products use integer slots sized by the bound
$L^{r-1}\max(f)^r$ for length L and exponent r. The scanner starts
at precision 128 and revisits only unresolved leaves, doubling the
precision until every order has a nonzero witness. It recovers B by
appending zero, then computes both signed orders via the child identity.
Output order is lexicographic. The degree checks and [replay commands](../../../CHECKS.md#cycle-five)
use assertions. There is no unrestricted theorem or Lean certification
of this census.

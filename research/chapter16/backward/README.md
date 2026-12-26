# Looking backward from a descent

Base `58305b2bbe3a7b4c47c7f0ea7ef418df39657de3`. Write d and e for
the orders of A and B, respectively. A descent means d > e.

**Through length thirteen** the [forward rule](../guard/descent.md)
is exhaustive. Each descent has the unique form s0bb, where s is a
unit-ending tie of depth m, and b its fast sign. All satisfy

$$ e=6m,\qquad 6m<d<8m. $$

The upper constant 8 is necessary in any uniform bound of this form.
We prove this by an infinite family below. The upper bound itself,
even with 9 in place of 8, remains open in general.

## Why twelve levels of the census suffice with one extra check

At a length-twelve parent write a and c for its two orders and put
$L=\min(W_0,3a,3c)$ using the [row windows](../transfer/README.md).
Then C has order at least L by the second ghost comparison. Every
child's B has order at least L as well. The zero correction is
$-AB(A+B)$ and the unit corrections have orders at least
$\min(4a,2a+2c,4a+c)$. When $W_0>3a$ and $c>a$, the unit child's
B starts with the parent's A cubed, hence has order exactly $3a$.

The atlas already gives both unit-child depths. Whenever one exceeds
L, the replay checks the two strict inequalities just stated. These
and only these unit children descend. For the zero child the depth
is $\min(a,c)$ unless the two orders coincide. At all 9,290 equal
parents the [targeted scan](build.py) computes the order of A+B by
appending zero directly. Every zero-child depth is at most L. The
largest ratio to a among these equal parents is 253/192.

Thus the test covers all 1,594,323 words without assuming the converse
or computing a full thirteenth atlas. The resulting 17,126 descents
match the predicted set exactly. The [replay](check.py) also compares
sets directly at lengths four through twelve.

## An infinite family approaching eight

Start with 102 or 201, optionally prefixed by one zero. Each stem
has $m=4$ and delayed order $r=13=4m-3$. Its first and second indexed
windows satisfy $W_1\ge8m,W_2\ge12m$. The [seed check](seeds.py)
verifies $C-A^3+A^5=O(22)$ by computing
$C(s)=A(s00)-A(s0)+A(s)B(s)A(s0)$ through degree 21.
All three words begin in degree four, so omitting degrees zero and
one is harmless.

Apply [fast transfer](../transfer/README.md) repeatedly. Each block
0b doubles m, flips the fast sign and preserves $4m-r=3$.
At any stage the repeated child s0bb therefore has
$d=4m+r=8m-3$. At s0b the orders are $2m,4m$ and its zeroth window
is at least $\min(W_2(s),9m)=9m$. The unit-child comparison above
gives $e=6m$, proving descent. Hence the ratios tend to eight.

For each length from six through thirteen, these are exactly the
two maximizing stems of that length minus three. The maximum d/m
at twelve and thirteen is 253/32. The [results](results.txt) split
stems by r below, equal to or above 3m. Every observed stem with
$r\ge3m$ ends in zero followed by a sign and gives $d=4m+r$.

## An obstruction to a simple bound

The same transfer estimate fails in both directions on short delays.
For s = 110220122 the depth is 108 and delayed order 270. Its fast
sign is 1 and s011 has depth 708, exceeding $4m+r=702$. There are
eight overshoots at length twelve, the first observed, and eight at
thirteen. At thirteen there are also 520 undershoots. A proof via
$d\le4m+r$ on every tie would therefore fail even though these
exceptions remain well below the desired bound.

With Python 3.10+, g++, OpenMP, GMP and atlas1 through atlas12 in /tmp,
run from the repository root

```sh
export OMP_NUM_THREADS=4
python3 research/chapter16/backward/check.py /tmp
python3 research/chapter16/backward/seeds.py
```

# Descent for the alternating contact test

Base `18cd603a6fc6574e07a67ec3fd57740aa375ed82` · [Forecast](prediction.md) `74a9938` · [Checks](expected.txt)

For **any initial zeros and 7, 9, …, 25 units** ending in a tie,
take any number of [alternating extensions](../contact18/README.md#the-alternating-branch).
At the resulting scale $h=3^{(k-1)/2}$ for k units and second sign
$\sigma$, let u be the raw first response after appending
$(-\sigma,\sigma,-\sigma)$. Each alternating extension appends
$(-\sigma,-\sigma)$ instead and reverses the sign. Then

* $\operatorname{ord}u\le16h+1$. Equality occurs only along the two
  [propagating starts](../delay15/README.md), with no initial zeros.
* If $[t^{15h}]u\ne0$ and every lower coefficient and every coefficient
  strictly between $15h$ and $16h$ vanishes, then $[t^{16h}]u\ne0$.

Thus neither mechanism gives the required gap through $152h/9$.
These are research results for words. They give no uniform estimate
for unrestricted starts or formal arcs.

## A descent step

Write $h=3r$ and orient the second sign to 1 by simultaneous sign
reversal if necessary. Remove the last pair a,b. Use stripped
responses A,B at scale r and x,y at h, dividing by the respective
baseline monomials of degrees $2r,4r$ and $6r,12r$.
Write $n=t^{2r}$, $N=n^3$, $U=B-aA^2$, $G=aA^4-bU^2$.
Then $U_0=1$. The [pair windows](../cost18/README.md#reductions-carried-forward) give
$$
 x=A^3+nG+n^2A^5+O(n^3),\qquad y=U^3+bn^2U^4+O(n^3).
$$
For $q=y-x^2$, the [delay expansion](../cost18/README.md#delay-at-k--1)
at the next pair gives the oriented u as $t^{42r}V$ with
$$
 V=(q/n)^3-x^3(y^2+q^2)\pmod N .
$$
Indeed the intermediate first row is $y+x^2$, and the correction
to the next first row divided by N is $-x^4-(y+x^2)^2=y^2+q^2$.
Here $q$ has order at least $2r$ by sparse support. The central
offset in V is $3r$ and the window ends just before $6r$.

Let $d(F)=\operatorname{ord}(tF')$. We use
$r-1\le d(A)<5r/3-1\le d(B)$, and the same inequalities one
pair earlier. The [differential estimates](../differential10/README.md)
supply the outer bounds. For the strict inequality append any pair
giving a matching tie at the next scale. If the inclusive matching
endpoint is E, the differential identity gives $d(A)\le E-14r$.
[The budgets](bounds.py) use the [previous list](../contact18/README.md#one-more-pair-detects-an-earlier-obstruction)
for input lengths 9 through 21 and [2742502](../cost19/README.md)
for input length 23. The sixth endpoint is proved independently of this descent. At seven units the direct maximum
is 41. We apply the step starting with 11 units.

**If b is negative**, the derivative of G has order strictly above
$d(A)$ since the factor $A^2+bU$ has zero constant and B has
later derivative. Hence $d(x)>2r+d(A)$ while $d(y)=4r+d(A)$.
The derivative of $q^2$ starts strictly later than $4r+d(A)$.
Consequently V has a nonzero coefficient at $4r+d(A)<6r-1$.
Its distance to $6r$ is prime to three and greater than one.
This excludes a late start and leaves a non-slot whenever the
order is central. Such a term cannot disappear under any number
of extensions by the [window argument](../contact18/README.md#the-alternating-branch).

**If a is negative and b positive**, $B_0=0$. The previous pair
therefore began with its trigger. Call the intermediate stripped
first response L. We have $2r/9\le\operatorname{ord}L\le d(L)<5r/9$
by support and the preceding derivative inequality applied to the
difference defining L. Thus $w=\operatorname{ord}B=3\operatorname{ord}L$
lies in $[2r/3,5r/3)$. Indeed $B=L^3+c t^{4r/3}L^4+O(t^{2r})$
for the preceding last digit c.

The [Laurent calculation](bounds.py) below $6r$ gives
$$
 V=B^9/n^3-A^{15}B^3+n(A^{16}B^3+A^{14}B^4-A^{12}B^5)
    +n^2(AB^2-A^3B).
$$
The certificate scales exponents by setting $r=729$ for comparisons
only. It uses $A^{18}=1+O(t^{6r})$ and $w\ge2r/3$. The omitted
$n^3$ errors in x,y enter the divided cube at or above $6r$.
For $w<r$ the first term wins below $3r$. For $w>r$ the second
wins strictly between $3r$ and $5r$.

At $w=r$, put $Z=B/t^r$. Its first positive offset l is strictly
below $2r/3$, since $Z=(L/t^{r/3})^3+O(t^r)$ and the first
noncube of L is strictly above $r/3$ and below $5r/9$.
Modulo $t^{2r}$ we get
$$
 V/t^{3r}=Z^9-A_0^{15}Z^3 .
$$
The term at $3l$ survives regardless of the constant. Its distance
to the window end is strictly between r and $3r$, hence a non-slot.
This also explains why a bound for the preceding derivative suffices
in place of a new census of centered coefficients.

**If both are positive**, the previous sign was negative and the
pair is exactly an alternating extension. Remove it and count it
among the subsequent extensions. The [delay law](../delay15/README.md#when-does-the-delay-propagate)
preserves the late test in both directions and triples all orders
below the window end. This exhausts the cases.

## Starting rows and reproduction

[scan.py](scan.py) tests the compatible slots before computing the
delayed response through $16h+1$ by the [cycle 18 formulas](../contact18/scan.py).
It uses the 78 complete degree-164 states for seven units and
403 degree-814 states for nine. Only offsets through $2h+1$ of
both stripped rows are required. The polynomial multiplicity bound
in cycle 18 covers all extension counts. At seven units the two
hits after one extension reappear as the nine-unit hits at zero
extensions. The last two trits printed are for the **input** start.
For positive initial-zero counts the four seven-unit hits already
occur at zero extensions. Their next trit is 1 or 2. At nine units
the only hits are `122212122` and `122222122` without initial zeros,
with next trit 2. The two late equality counts at each length are
accounted for by the known propagating starts.

Run here with Python 3.9+, C++17 and assertions enabled.

~~~sh
set -eo pipefail
rows=$(mktemp -d)
python3 -B ../scale13/rows.py "$rows"
( python3 -B bounds.py && python3 -B scan.py "$rows" ) | diff -u expected.txt -
~~~

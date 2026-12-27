# The second seed also forces the block

Base `0b6a70dd3d413c640a8b8f6a603c58cadba793c4` · [Forecast](prediction.md) `61f7a8a` · [Checks](check.py) · [Output](expected.txt)

**Theorem.** Use the second prefix `211112122` with the same cut
and suffix as in the [first-seed theorem](../contact21/README.md).
In normalized digits insert k arbitrary unit pairs before
`112112121222`, exchanging both insertion and suffix for the physical
word. Among ties, reaching or exceeding the record forces the
insertion to be a power of `2211`. These powers give equality.
Thus either seed suffices separately, at every length.

The eight [five-pair counterexamples](../contact21/expected.txt)
still pass sparse silence. We allow a longer window than the forecast
and do not claim that the extra precision is necessary. This is a research
argument under the chapter's response windows. It says nothing
about unrestricted cuts, seeds or suffixes.

## Stop at the first pair that loses a power

Use the [shifted graph row](../contact21/README.md#absorb-the-injections)
and $Tg=g^3$. A pair a,b takes the second constant from $\beta$
to $z=\beta-a$. Write $e=bz$. Pullback gains one common T if
the primitive row after the pair has first constant zero, and
gains none otherwise. This is the [valuation rule](../blocks/README.md#the-row-and-its-valuation).

Assume sparse silence. The seed row after stripping its common
$T^d$ has first constant zero. Read forward until the first pair
with $e=-1$, including the suffix. Before that pair, each row
again has first constant zero. Indeed a nonzero first constant
after a pair with $1+e\ne0$ would give a nonzero one before it.
Each such pair thus gains one T on pullback. At $e=-1$ the
later primitive row must have nonzero first constant, since
otherwise removing T gives first constant $axV_0\ne0$ with
x the first sign and V the second row entry. Such a pair exists
because the final graph row has nonzero first constant.

Suppose i pairs precede this first loss. Put $h=81\cdot3^i$
and let j be the common valuation after it, so $i+j=d$.
For any nonpower $d\le k+3$ by the [suffix and reverse argument](../blocks/README.md#the-forced-digits).
If no prefix sign was zero before the loss, the preceding pairs
are alternating. The [delayed branch](../contact21/README.md#the-delayed-branch-at-every-length)
already excludes that case. We prove below that after visiting
zero the first stripped response X at the loss satisfies
$$
 0<u=\operatorname{ord}(DX)-3h\le h+10,\qquad D=t\,d/dt.
$$
This gives a graph hit at $u3^j$, possibly preceded by others.
Indeed $3\nmid u$, so higher T powers miss it. The second stripped
response has derivative order at least $5h-1$ by the
[differential bound](../differential10/README.md). Subtracting
$3h$ still leaves it later than u. For subsequent steps at
scale l the transported errors begin at or above $h3^j$, with
next possible slot at least $5h3^j/3$, by the same valuation
and [sparse error argument](../contact21/README.md#the-delayed-branch-at-every-length).
The first possible slot cannot coincide with u because $3\mid h$.
Finally $(h+10)3^j\le91\cdot3^{k+3}<51\cdot81\cdot3^k$.
This proves strict failure once the derivative bound is shown.

## Derivatives before and at zero

At a scale h strip the response baselines $2h,4h$ and write A,B
for the two rows. Write $d(A)=\operatorname{ord}DA$ locally.
Throughout the run before the loss
$$
 d(A)=h+1.
$$
The [seed check](check.py) gives 82. The [pair derivative](../contact20/README.md#a-direct-reduction-of-the-strict-derivative-estimate)
adds $2h$ at every step with $1+e\ne0$ since
$d(B)\ge5h/3-1>h+1$. The statement is unchanged by sign reversal.

At any zero second constant, say at scale m, call the stripped
rows P,Q. The preceding trigger response L at scale $m/3$ is the
difference of the preceding second row and a signed first square.
Its derivative has order $m/3+1$, and its order is at least
$2m/9$ by the sparse gaps. Thus
$$
 Q=L^3+c t^{4m/3}L^4+O(t^{2m}),\qquad
 2m/3\le w=\operatorname{ord}Q=3\operatorname{ord}L\le m+3
$$
for the intervening unit c. If $w=m$ the first positive offset
after the leading term is exactly three. If $w>m$ then $w=m+3$.
By the [differentiated pair window](../cost19/README.md#the-inherited-comparisons),
$$
 d(Q)\ge\min(4m/3+w+m/3+1,8m/3).
$$
In particular $d(Q)-d(P)>m+9$ for $m\ge243$.
If the loss acts on this very zero, $a=b$ and the first
derivative after stripping $t^{2m}$ starts with $PQ DP$.
The other product involves DQ and the fifth-power term adds
$2m$ to $d(P)$. Hence $u=1+w$.

## Two quantities at a tie

Otherwise start at the **last** zero before the loss. The next
pair enters a tie, and all subsequent pairs before the loss
are alternating. Orient each tie so $B_0=1$. At scale h put
$$
 n=t^{2h},\quad F=B-A^2,\quad b_*=DB/DA,\quad x=A_0,
$$
$$
 K=AF+(B+F)b_*,\qquad W=F^3/n-A^3(B^2+F^2).
$$
The quotient is integral by the strict gap. K has positive order.
The loss digits in this orientation are $-1,1$. Differentiating
the [pair formulas](../cost19/README.md#the-inherited-comparisons)
gives $DX=-n DA(K+nA^4)+O(n^3)$. Thus $u=1+\operatorname{ord}K$
if $\operatorname{ord}K\le h+9$. The [delay expansion](../contact19/README.md#a-descent-step)
identifies W modulo n with the oriented delayed triple response
divided by $t^{14h}$.

### Enter from zero

Here $h=3m$. Use the orientation of this tie also on P,Q and
put $r=t^{2m}, y=P^2+Q,G=-P^4-y^2$. The pair is $-1,1$.
Then
$$
 K=P^3 Q^3+O(t^{3m+10}).
$$
To verify, divide K by r and work below $m+10$. The contribution
of $DQ/DP$ is invisible. From $A=P^3+rG+O(r^2)$ and
$B=y^3+r^2y^4+O(r^3)$ we get
$$
 AF/r=P^3Q^3/r+P^6 G,\qquad
 (B+F)b_*/r=-P^{12}/(P^2-Q).
$$
In the latter expression $Q^3$ has order at least $2m$.
The remaining sum vanishes because
$G=P^4+P^2Q-Q^2$ and $G(P^2-Q)=P^6+P^2Q^2+Q^3$,
where $2w\ge4m/3$. In particular K first occurs at $3w$.

By the [Laurent identity](../contact19/README.md#a-descent-step)
if $w<m$ then $\operatorname{ord}W=9w-6m<3w$.
Otherwise through degree $h+9$,
$$
 W=Q^9/r^3-xQ^3,\qquad K=xQ^3.
$$
Indeed $P^{15}-x$ and $P^3-x$ have order at least $2m$.
Whether $w=m$ or $m+3$, $W-K$ has a nonzero term at **h+9**.
It comes from $xQ^3$ since the ninth power has no term there
by the gap of Q described above.

### Iterate without a length cutoff

Write primes for the next oriented tie under the alternating
pair $-1,-1$. Then
$$
 W'=-W^3+O(t^{4h}),\qquad
 K'/n=A^3W-\frac{A^{12} K}{(A^2-F)(A^3+K)}
 \pmod {t^{2h}}.
$$
The first follows from the [weighted delay law](../delay15/README.md#the-weighted-comparison-with-both-corrections-retained).
The error beyond cubing has absolute order at least $46h$;
divide by $t^{42h}$ and reverse orientation.

For the second identity set $H=B+A^2=F-A^2$ and let X,Y denote
the outputs before changing signs. The pair gives
$$
 X=A^3+nFB+O(n^2),\quad Y=H^3+O(n^2),\quad
 DX/(nDA)=A^3+K+O(n),\quad
 DY/(n^2DA)=-H^3(b_*-A)+O(n).
$$
The derivative error for Y before division is $O(n^4)$.
Even at input scale 81 the [uniform auxiliary estimate](../delay15/README.md)
at scale $2h$ has only cubes and 27th powers below $20h$.
Their derivatives vanish. Stripping $12h$ leaves order at least
$8h$, and division by $n^2 DA$ leaves at least $3h-1\ge 2h$.
Substitute $A'=-X,B'=-Y,F'=-F^3+nA^3FB+O(n^2)$,
$b_*-A=(K-A^3)/(A^2-F)$. Modulo n this gives
$$
 K'/n=A^{12}\frac{K-A^3}{(A^2-F)(A^3+K)}
       +A^3W+A^6(A^4+A^2F+F^2).
$$
The last term is $A^{12}/(A^2-F)$ modulo n since $F^3=O(n)$.
Combining proves the identity.

If $v=\operatorname{ord}W<h$ and $v<\operatorname{ord}K$,
the next orders are $3v$ and $2h+v$, preserving both strict
inequalities at scale $3h$. Otherwise the entry calculation has
both orders at least h. Through $h+9$ the second identity reduces
to $K'/n=x(W-K)$, since both multipliers are constant through
offset 9. Thus K' has a nonzero term at $3h+9$.
W' has no term there, since W has no term at $h+3$ by the entry
formulas. At all later steps cubing moves any positive offset
beyond nine, while the K coefficient at offset nine persists
up to a nonzero factor. This proves the required bound for every
length after the last zero.

## Why the coefficient at 506 survives

The [cycle 21 control](../contact21/README.md#the-next-derivative-test-also-cancels)
uses a different start. Here the initial zero-sign row
`111111111` has scale 81 and $w=87$, outside the narrow bound
above. Use the actual jets instead. After `12`, at scale 243
and in the tie orientation, $x=1$, $d(A)=245$. The first terms
of K and W are $t^{261}$ and $-t^{261}$, respectively, obtained
by integer ghosts and division of the Euler derivatives.
After the alternating pair `11`, the second recurrence above
still applies since the derivative error after division has
order at least $4h-245>2h$ here.
The term of $W-K$ at 261 is $+1$, so the new K starts at
$486+261=747$. The new first derivative order is $486+245=731$.
The loss `21` therefore gives $1458+731+747=2936$ on the
stripped first row. Removing the previous comparison's shift
2430 leaves **506**. This identifies the term after the earlier
cancellation at 407.

## Replay

Run here with Python 3.9+, assertions, C++17 and GMP.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The driver reads both rows through eight times the scale. The
largest cutoff is 52488. The derivative quotient uses 2h slots
after removing the first derivative order. Products have fewer
than $2^{32}$ contributions after weighting by the trits.
The eleven loss controls include zero, re-entry and an alternating
extension. They check offsets on genuine words. The proof for
arbitrary length uses the recurrences above.

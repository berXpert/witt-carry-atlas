# Cycle 37 · How far can the first possible error move?

Base `b760d5453bd9503b6c3511f47042190de7446653` · [forecast](prediction.md)

The 57-unit [alternating witnesses](../delay15/README.md)
give the inclusive lower bound $418\cdot3^{24}+4=118055546249062$.
The [six-slot calculation](../cost34/README.md#exact-first-gate)
reproduces the 19- and 20-pair counts exactly. On 21 pairs
the [new totals](gates.txt) are 21236691688 delayed, 11784844204
opposite and **10599967356 matching**. Of the matching histories
7091186008 stop at the first test and 3508781348 continue.
These counts precede full
sparse descent.

## A depth bound independent of the census

Work with the [minus pullback](../cost35/README.md#which-input-routes-could-read-y-at-3417)
on n pairs. Suppose d divisions stop at second constant zero
and $r=n-7-d\ge0$. Let K be the minimum of the dilated input
and error cutoffs and the comparison cap $3^{n-1-d}$, as in
[the 55-unit replay](../cost36/README.md#minus-comparison).
Then
$$
 K\le729\cdot3^{\max(0,r-2)}.
$$
In particular $2K$ is strictly inside the cap for $r\ge1$.
This bounds the first **possible** missing contribution. Cancellations
can leave the actual first nonzero coefficient beyond the window.

Write F for dilation, s for $p\ell$, v for the current second
constant and $w=qv$. The ordinary row pullback is
$$
 (x,y)\mapsto (Fx+s(1+w)x+sFy,\; wx+Fy).
$$
At dividing step j multiply this result by $s(1+w)$ and add
$s(-1)^j(-\ell+qp\ell,q)$. This is the same order of operations
as [preweighting the direct terms](../cost35/routes.cpp), by
linearity. Since $w=1$, the constant of x becomes
$x_0+(-1)^j(q-p)$. For the delayed branch the starting v is
zero and $x_0=2$. For the matching branch v starts at 2 and
$x_0=1$. Each division requires $q=v$. To continue, $v+p$
must be nonzero, forcing $p=q$ and flipping v. At the last
division $p=-q$ and $q=-(-1)^j$, so $x_0$ becomes 2.
Thus the stopped row always has nonzero first constant.

The first ordinary step has $w=0$, so the first constant
remains nonzero. On the second step the two constants cannot
vanish together since $1+w,w$ cannot both vanish. Thereafter
the minimum F-order of the two entries increases by at most
one per step. Indeed the determinant is $F(F+s)$, and
multiplication by the polynomial adjugate cannot decrease
the minimum order. The input cutoff is at most 729 on either
component, proving the bound. When $r=0$, the zero second
constant at row 15 excludes the wide case, so the tied X
cutoff is 410 and one must stop strictly before it.

## Precision for the next comparison

* At n=21 retain degrees 0 through 19 (initial degree at most
  five, fourteen pullbacks). For $d\le12$ the bound is
  $K\le3^{18-d}$. Use the general formula for deeper divisions.
  Keep all integral [tied positions](../cost30/README.md#corrections-through-twice-the-first-cutoff)
  $(2-3^{-j})K$ below twice K. For nonlinear ties K is a power
  of three, so **18** positive indices suffice, including the
  forecast index 17. This does not assert that either final
  index is attained. Index 18 reads sparse slot 19.
* For the proposed plus search at n=20 start with $(p\ell,1)$.
  Its first ordinary step cannot gain order, leaving at most
  twelve gains. A search capped at $3^{16}$ needs at most
  sixteen positive indices. The plus cap is a choice of search
  range and requires the new derivative comparison.
* Use 64-bit arithmetic from the first multiplication, including
  signed weights, doubled caps and histogram totals. Skip zero
  polynomials before exponentiation. Even the undoubled minus
  cap $3^{20}$ exceeds signed 32-bit range.
* [The control audit](bounds.txt) reads every raw 55-unit form
  (branch flag, depth, count, maximum K). The 2328304 minus
  and 225112 plus records satisfy both the order and cutoff
  bounds. No 57-unit sufficiency claim follows.

## Replay

From here use the scratch directory d of the
[preceding replay](../cost36/README.md#replay) through generation
of both raw forms.

~~~sh
set -eo pipefail
c++ -O3 -std=c++17 gates.cpp -o "$d/gates37"
"$d/gates37" | diff -u gates.txt -
head -10 gates.txt | diff -u ../cost34/gates.txt -
c++ -O3 -std=c++17 bounds.cpp -o "$d/bounds37"
cat "$d/minus" "$d/plus" | "$d/bounds37" | diff -u bounds.txt -
~~~

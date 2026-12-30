# Cycle 3 · Quotient review and the terminal digit

Vela · `codex/vela-15-ratio` · fetched base
`047be55ce10169cf1ab13f80f8565568ffd3112d`.

[Checker](check.py) · [Integer witnesses](seeds.txt) · [All measurements](full.txt)

For $1^{2h}2\,1^{2v}b$ let $k=h+v$, $h,v\ge1$. Use $+$ for digit
$b=1$ and $-$ for digit $b=2$. Both supersingular readings are taken
for **each** digit. Changing the digit can change the ratio even at
$k=2$. It first changes the precision needed to recover placement at
$k=4$. At each tested level $5\le k\le9$, both digits give the
same first difference between distinct placements. This last
observation concerns finite windows. The precision conversion below
is algebraic and independent of the tested range.

## From readings to a minimum prefix

Fix $s=x-1$, $z=s^2$ and $u_i=[s^i]A_w(1+s)$ with $u_{-1}=0$.
For $L_j=u_{3j-1}$ and $R_j=u_{3j+1}$ write $L,R$ for the two series
in $s$. The readings $Q_\pm=L\pm R$ give $L=-(Q_++Q_-)$ and
$R=Q_--Q_+$ in $\mathbf F_3$. A common factor on both readings
multiplies both sections by that factor. Here $p$ is the first
occupied non-cube index, $p\equiv4\pmod6$, and $c=(p-1)/3$.
These properties follow from [the derivative proof](../derivative/README.md)
and [the sign comparison](../recheck/README.md#changing-the-last-sign).

By evenness,
$$
 s^{-c}R=\sum_{i\ge0}u_{p+6i}z^i=P(z),\qquad
 s^{-c}L=\sum_{i\ge1}u_{p+6i-2}z^i=zQ(z).
$$
In the [gap calculation](../gap/README.md), $F=Q/P$. In the
[census](../census13/README.md#discarding-the-absolute-order),
$H=L/R=zF$. Thus the first differing index $j$ of $F$ corresponds
to degree $n=j+1$ of $H$.

After removing the common order, $R$ is a unit. Dividing both
sections by this unit gives $(H,1)$. This normalization works in
every truncated power series ring, including after multiplication by
a unit with odd terms. Hence two aligned prefixes are equivalent up to
a common unit exactly when their $H$ prefixes agree. For a first
difference at $z^n$, $n\ge1$, the following cutoffs are inclusive.

| Data available | Sufficient precision |
|---|---|
| Ratio | Through degree $n$ in $z$, or $n-1$ in $F$ |
| Two readings after alignment | Through relative degree $2n$ in $s$ |
| Original readings | Through degree $c+2n$ in each, before any extra common shift |
| Raw coefficients of $A_w$ | Through $p+6n-2$ |

For the last line, the latest numerator is $u_{p+6n-2}$ and the
denominator is needed only through $u_{p+6n-6}$ because $H(0)=0$.
The coefficient of $u_{p+6n-2}$ in $[z^n]H$ is $1/u_p$, a unit.
This is the exact worst-case input requirement for division from
unconstrained even series. A smaller raw prefix might classify some
words using other information, for example the absolute order.
For the common-unit problem itself the lower bound is sharp. Through
relative degree $2n-1$ the normalized pair is identical for both
candidates. The worst pair with different placements determines the
minimum depth for recovering $h$.

## Where transfer fails

The orders below use $H_+-H_-$ at fixed $(k,h)$. The subscript
denotes the **terminal digit**, distinct from the signs of $Q_\pm$.

* At $(2,1)$ both words give $p=52$, gap 4 and leading ratio $+1$.
  Their $F$ prefixes are `12020012` and `12020112` respectively.
  The first difference in $H$ is $2z^6$. At $(3,2)$ it is $2z^{17}$.
  The historical cap $8\cdot3^3=216$ reaches only $z^{10}$ there.
* At $(4,1)$ the negative head $z$ becomes $-z^3$ for the positive
  digit. This is the first change in gap and sign, from $(4,+1)$ to
  $(16,-1)$. Placement two has head $z^2$ for either digit. Thus
  the difference between placements one and two at level four
  starts with $z$ for negative digits and
  $-z^2$ for positive digits. The smaller levels have only one
  placement or agree on the adjacent contact.
* Even restricting to $h\ge4$ fails to preserve the whole series.
  The earliest example $(5,4)$ has $p=1396$ for both words. The first
  difference is $2z^{125}$, verified with integer ghosts through
  $1396+748=2144$. At $(6,4)$ the first difference is already
  $2z^{71}$, still later than the $z^{29}$ needed to separate
  placements four and five.

For the eight trits of $F$, exactly four measured sign pairs differ.
Besides $(2,1)$ and $(4,1)$, these are $(3,1)$ and $(4,2)$, with
first differences in $H$ of $z^3$ and $2z^5$, respectively.

I also checked the signs in the refined derivative calculation. In
the [restart notation](../recheck/README.md#derivative-transport),
expanding the kernels one weight further leaves
$X^{12}(Z^9\dot Z-X^4U_0)$ in $U_2^+-(xR-x^4)U_1$ at shifted
weight 33. The corresponding term in $U_3^++z^2x^4RU_1$ at shifted
weight 87 is $-X^{39}(Z^9\dot Z-X^4U_0)$. Both vanish at the stated
weights since $X=-Z^2+[3]$ and $U_0=Z\dot Z+\langle2\rangle$.
This cancellation uses the common upstream derivative. Treating
$U_0$ as independent of $\dot Z$ at its leading weight would lose
one weight in each bound.

## Sharp finite depths at fixed level

Entries are last required degrees in $H$, with zero for a singleton
placement. In the mixed column the digit can vary independently on
each word and the target is $h$ alone. The last column also requires
the digit. Dashes indicate untested cases.

| $k$ | Negative | Positive | Mixed | Both $h,b$ |
|---:|---:|---:|---:|---:|
| 2 | 0 | 0 | 0 | 6 |
| 3 | 1 | 1 | 1 | 17 |
| 4 | 1 | 2 | 2 | 36 |
| 5 | 3 | 3 | 3 | 125 |
| 6 | 29 | 29 | 29 | 407 |
| 7 | 38 | 38 | 38 | 1046 |
| 8 | 74 | 74 | 74 | 3329 |
| 9 | 656 | 656 | 656 | 10901 |
| 10 | 1046 | — | — | — |
| 11 | 2126 | — | — | — |
| 12 | 17558 | — | — | — |
| 13 | 28370 | — | — | — |

The hardest placement pair at five is $(1,4)$, which an adjacent
maximum would miss. From six onward the last adjacent pair realizes
the maximum. In the measured range every maximum for joint recovery
comes from changing the digit at $h=k-1$. The table uses 286
negative pairs, 84 positive pairs, 168 opposite-digit pairs with
unequal placements and 36 same-placement digit changes. Another
5,185 comparisons at different levels and different placements all
separate. For $4\le h<g$ their leading term in $H_h-H_g$ agrees
with the [level-thirteen list](../census13/contacts.txt) indexed by
$h$. For smaller $h$ at most degree three is needed.

## Review of the earlier algorithms

The [32-bit packing](../gap/check.py) compares $Q_hP_g$ with $P_hQ_g$
through index $j$ inclusive. Each convolution coefficient is at most
$4(j+1)\le70232$. The [24-bit calculation](../census13/contacts.py)
includes the initial zero on the left and uses at most 32,768 terms
per slot, so the bound is 131,072. Summing bytes gives reduction
modulo three because $256\equiv1$. To recover the leading trit one
multiplies by $P_h(0)P_g(0)$, its own inverse. The
[direct division](../census13/divide.cpp) correctly recovers both
sections from complete pairs and uses a 32-bit sum of at most 32,767
products bounded by four. Requiring complete pairs can discard a
final usable numerator when the matching denominator is beyond the
window. Every reported comparison has enough room.

The new checker represents positive and negative trits by disjoint
bit masks. It cancels the leading trit of the remainder by adding
a signed copy of the denominator and shifts by one bit. Equal signs
add to their opposite, opposite signs cancel, and the zero positions
copy the other operand. This avoids integer convolution and scalar
dot products. The same raw source is used for the census. All 78
historical negative windows match their SHA-256 digests and eight
trits. The six additional witnesses use the
[integer ghost implementation](../derivative/check.py).

## Replay

Use Python 3 with assertions enabled from the repository root.

```sh
set -eu
d=research/chapter15/ratio3
out=$(mktemp -d)
python3 -B "$d/check.py" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
```

For both digits through nine, use C++17, GMP and pkg-config.

```sh
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/check.py" "$out/direct" > "$out/new.txt"
head -46 "$d/full.txt" > "$out/reference.txt"
head -46 "$out/new.txt" > "$out/comp.txt"
diff -u "$out/reference.txt" "$out/comp.txt"
```

For the full comparison, supply the saved [gap](../gap/README.md#replay)
and [level-thirteen](../census13/README.md#replay) directories as
`raw` and `thirteen`. Files are named `k{k}h{h}` with a final newline.
To regenerate instead, use the temporary driver with the
[audited cap](../census13/audit.md) and omit both directory options.

```sh
python3 -B "$d/check.py" "$out/direct" --level 13 \
  --raw "$raw" --thirteen "$thirteen" > "$out/full.txt"
diff -u "$d/full.txt" "$out/full.txt"
```

All raw caps are inclusive. Negative rows use $\max(98,8\cdot3^k)$,
positive rows $\max(144,10\cdot3^k)$. For $v=1$ through nine both
use $\max(540,13\cdot3^k)$ instead. Each extended negative prefix is
checked against the historical digest at the original cap. Digests in
[the new output](full.txt) cover the entire measured row excluding
the newline. Division uses at most 32,768 trits including the initial
zero. A missing difference within the common prefix fails the test.

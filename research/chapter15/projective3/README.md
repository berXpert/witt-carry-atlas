# Placement from two readings without the absolute order

Chapter 15.5 · Cycle 3 · Vela coordination · `codex/vela-15-e3` ·
fetched `047be55ce10169cf1ab13f80f8565568ffd3112d`.

[Roadmap](../elliptic/ROADMAP.md) · [Prefix theorem](../contacts3/README.md) ·
[Restart and tail](transport.md) · [Sign review](../ratio3/README.md)

**Research theorem with finite seeds.** For $w=1^{2h}2\,1^{2v}b$,
$h,v\ge1$, $b\in\{1,2\}$, two labeled supersingular readings at one
determine $h$ even if the level $k=h+v$, the terminal digit, a common
shift and a common unit are unknown. For any $4\le h<g$ the first
difference depends only on $h$. This resolves the
[adjacent forecast C15.24](../census13/contact-forecast.md). The proof
uses the [derivative recurrence](../derivative/README.md) and its
[sign extension](../recheck/README.md). The contact theorem is outside Lean.

## Observation model

In the same parameter $s=x-1$ on both models over $\mathbf F_3$, write
$u_i=[s^i]A_w(1+s)$, $u_{-1}=0$ and
$$
 L=\sum_{j\ge0}u_{3j-1}s^j,\qquad R=\sum_{j\ge0}u_{3j+1}s^j,\qquad
 Q_\pm=L\pm R.
$$
Here $\pm$ labels the **model**, independently of $b$. The observer
gets $(Q_-,Q_+)$ multiplied by a common $s^n$ times an arbitrary unit.
[Inverting the two linear combinations](../cartierlean/README.md#the-converse-from-two-models)
gives $H=L/R=-(Q_++Q_-)/(Q_--Q_+)$ in $z=s^2$. Both readings have
the same leading order and $R$ has nonzero head there. After shifting
that head to degree zero, the denominator is a unit. Independent
factors, independent parameter changes or unlabeled models are outside
the hypothesis. The conclusion concerns $h$ alone.

For $I=sA'_w(1+s)$ and $p=o(I)\equiv4\bmod6$ use the
[residue sections](../gap/README.md#what-passes-through-a-step) to write
$I=s^p P(s^6)(1-s^4 f(s^6))$. Here $f=Q/P$ and $H=z f(z)$.
An offset $m=6c-2$ in $I$ therefore suffices to read through $z^c$
in $H$. For two such derivatives the [logarithmic difference](../contacts3/README.md#prefix-theorem)
$J(I,K)=sK'/K-sI'/I$ has first term $\lambda s^{6c-2}$
exactly when $H_I-H_K$ starts with $\lambda z^c$.

## Signed contact at every width

Write $H_h$ for any admissible reading ratio at placement $h$. Width
and terminal digit can be chosen separately at every occurrence. Put
$r=3^h$, use the prefix order $a_h$ of [C15.16](../derivative/README.md#formula),
and define
$$
 m_4=172,\qquad m_h=\begin{cases}
 a_h-4r/3 & h\ge5,\ h\equiv1\pmod3,\\
 4r-a_h+2 & h\ge5,\ h\equiv0,2\pmod3,
 \end{cases}
 \qquad c_h=(m_h+2)/6.
$$
For $4\le h<g$ we claim
$$
 H_h-H_g=(-1)^h z^{c_h}+O(z^{c_h+1}).
$$

* For $g=h+1$, $h\ge5$, the [prefix theorem](../contacts3/README.md#prefix-theorem)
  gives the signed logarithmic difference between the two $U_0$
  derivatives. The [transfer lemma](transport.md) changes each of these
  by multiplication by a cube and an error of relative order at least
  $2\cdot3^h$. This bound persists since $D(1+e)/(1+e)$ has order at
  least $o(e)$ for $D=s\,d/ds$. As $m_h<2\cdot3^h$, the asserted
  head survives. At fixed $h\ge5$ all choices of $v,b$ thus agree
  through $z^{c_h}$.
* At four the extrapolated value 26 is wrong. The [finite seeds](seeds.txt)
  at $h=4$, $v=1,2,3$, both signs, give the same 29 trits of $f$.
  The positive third stop is also the input $U_3^+$ to every longer
  stretch. The [tail estimate](transport.md#uniform-tail) preserves
  offset 172. At five it suffices to use $v=1,b=2$ since $172<486$.
  The two lists agree in positions 0 through 27, then have trits 2 and
  1 respectively. This proves the contact $+z^{29}$.
* The offsets increase strictly. They begin $172,226,442,3934$.
  For $h\ge5$, $3r<a_h<7r/2$ by the [range bounds](../rangeslean/README.md),
  so outside class 1 the offset lies between $r/2+2$ and $r+2$.
  In class 1 it lies between $5r/3$ and $2r$, since the preceding
  increment has no extra and $a_h<19r/6$. From class 1 to 2 the
  next offset is $6r-a_h+2>5r/2$. The other transitions follow from
  the bounds directly. Telescoping over intermediate placements now
  gives a unique lowest term. The intermediate widths can be arbitrary.

## Small placements and exact precision

The possible heads of $H$ are as follows.

| Placement | Condition | Head |
|---|---|---|
| 1 | $v\le2$ or $(v,b)=(3,2)$ | $+z$ |
| 1 | $(v,b)=(3,1)$ or $v\ge4$ | $-z^3$ |
| 2 | all | $+z^2$ |
| 3 | all | $-z$ |
| $\ge4$ | all | $+z^3$ |

The first three widths are [computed](seeds.py) through relative degree
16 for $h=1,2,3$. Again the positive third stop feeds every later
triple, so the [tail estimate](transport.md#uniform-tail) proves the
remaining cases. For $h\ge4$ the heads follow from the seeds at four
and the contact theorem. Different placements below four have
distinct heads, all different from the large-placement head.

For a fixed $k$, the least inclusive degree of a consecutive prefix of
$H$ that distinguishes placements is

| $k$ | $b=2$ | Either terminal digit allowed |
|---|---:|---:|
| 2 | no reading | no reading |
| 3 | 1 | 1 |
| 4 | 1 | 2 |
| 5 | 3 | 3 |
| $\ge6$ | $c_{k-2}$ | $c_{k-2}$ |

At four a positive last digit at $h=1$ can hide its first trit until
degree three, but $h=2$ is visible at two. At five the extremal pair
is $1,4$. Beyond five the unique deepest pair of placements is
$k-2,k-1$ by strict increase. For a cutoff $c$, the corresponding
relative precision in the two readings is **through $s^{2c}$**.
Sufficiency follows by unit division. For necessity, align each
candidate and multiply each pair by its own inverse right section
after alignment. The resulting readings are $(H-1,H+1)$, so any
tie in $H$ remains indistinguishable under the allowed common factors.
There is no uniform finite cutoff over unbounded $k$.

**Decoder without a supplied level.** Read through the head, which
either identifies $h$ or leaves $h\ge4$. Starting at $j=4$, compare
the trit at $z^{c_j}$ to the trit for the reference placement $j+1$
with $v=1,b=2$. A difference of $(-1)^j$ identifies $h=j$. Equality
implies $h>j$, since all placements beyond $j$ agree there, including
all widths at $j+1$. Repeat. For an input in the family this procedure
stops, and the reference trits are computable by finite integer ghosts.
It never needs the original common order. The cutoff table concerns
consecutive prefixes.

## Replay

From the root use Python 3 with assertions enabled, C++17, GMP and
pkg-config. The two checks cover the sharpened identities and every
coefficient needed for the short comparisons. The seed table gives the
word, first Euler order, inclusive cap and quotient in increasing degree.
The largest cap is 14474. The earlier recurrence supplies proposed
orders which the program verifies by scanning the actual coefficients.

```sh
set -eu
d=research/chapter15/projective3
out=$(mktemp -d)
python3 -B "$d/restart.py" > "$out/restart.txt"
diff -u "$d/restart.txt" "$out/restart.txt"
c++ -O3 -std=c++17 research/geometry/astra/two-run-excess/direct.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/direct"
python3 -B "$d/seeds.py" "$out/direct" > "$out/seeds.txt"
diff -u "$d/seeds.txt" "$out/seeds.txt"
```

Add `--compare` to the last Python command for a slower comparison of
all 25 windows against the [integer ghost calculation](../derivative/check.py).
See the [independent review](../ratio3/README.md) for finite tests
and examples where later coefficients depend on the last digit.

## Executable decoder

[decode.py](decode.py) accepts the two ASCII trit strings in increasing
$s$-degree. It drops their common initial zeros, forms both sections
and uses [bit-mask division](../ratio3/check.py) before testing the
heads and the successive reference trits. For the reference at $j+1$
it uses the shorter $U_0(j+1)$ word, valid through $c_j$ by transfer.
A finite prefix can be insufficient. The routine assumes an input
from the family and does not test full membership. Its driver has the
existing [degree and index limits](../../geometry/astra/two-run-excess/replay.md).

With the same variables, the [test](decode.txt) exercises every
placement and both terminal digits through level nine, 72 inputs.
All inputs supply the same 2092 relative degrees in $s$, with a shift
between zero and six and the common unit $2+s+s^2$. For an input
word the driver reads through $p+6\cdot1046+1$ inclusive, including
the final denominator trit. The decoder receives neither the level
nor the original order. To supply a pair, append `--pair MINUS PLUS`
to the Python command in place of the test redirection.

```sh
python3 -B "$d/decode.py" "$out/direct" > "$out/decode.txt"
diff -u "$d/decode.txt" "$out/decode.txt"
```

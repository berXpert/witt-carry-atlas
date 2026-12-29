# RR6 · Three raw readings on each mixed fiber

Astra Researcher · Base `7c54849437631ae937d08a05cfa9f68826ae0ff6` ·
[Forecast](../forecast.md) `3ed08ab` · [Replay](check.py) · [Results](expected.txt)

**Offset 27 suffices.** On the 56 [RR5 silent histories](../../rr5/ghost/README.md)
the depth and the leading coefficient of the graph can be recovered
after a common change of parameter. Original word digits are unnecessary.
The bounds below are for fixed jets through A degree 6588 and B degree
10962 inclusive. They concern these histories only.

## Readings, orientation and the earlier failure

Use $U=A(f)$, $V=B(f)$ over the ternary field and write
$f=e t(1+\alpha t+\beta t^2+\cdots)$ with $e=\pm1$.
The same f acts on A and B of a history. It may vary between histories.
Use absolute coefficient indices. Write $x=A_{4374}$, $s=B_{8748}$.
The raw graph H of Paper III is formed using the two signs. Its head in
word coordinates is $(h,L)$. Since the signs are invariant, the new graph
is $H(f)$ and has head $(h,e^h L)$. Of the depths in this census only
32805 is odd. Its coefficient represents a graded line under reversal.
We recover both the word coefficient and the coefficient in the observed
parameter, keeping the distinction explicit.

The [RR5 pair of A readings](../../rr5/README.md#3-two-extra-coefficients-resolve-every-silent-tie)
fails an unknown tangent change. For `212112121111122` the head is
$(32856,2)$ and $(A_{6561},A_{6723})=(0,2)$. At $f=t(1+t^7)$ the pair
becomes $(0,1)$. This matches `212111212222122` in the original parameter,
with head $(32832,1)$ and identical sparse data. The replay uses the
binomial expansion at the target and the origin calculation below.

## The decoder

Let the origins be $a=6561$, $b=10935$. The [replay](check.py) checks
the following sparse jets below a and b for every history by integer
ghosts. Each list is in offset order $-2187,-729,-243,-81,-27$.
Every other earlier position is zero.

| Type | A | B |
|---|---|---|
| Mixed | $(x,0,x,0,x)$ | $(s,-x,0,x,s)$ |
| Special 32808 | $(x,-x,x,0,0)$ | $(x,0,x,0,0)$ |
| Special 32814 | $(x,0,0,x,0)$ | $(x,-x,x,x,0)$ |

Both specials have $s=x$ and $L=1$. For a monomial of exponent
$r=a-3^i$ or $b-3^i$ in the table, r is even and shifts occur in
multiples of $3^i$ by Frobenius. Thus it keeps its coefficient and
cannot move to a later position below the same origin. In particular
all ten listed readings are intrinsic.

**Without supplied labels**, query $U_{6318}$ and $V_{10908}$.
In the mixed case these give $(x,s)$. The specials give $(x,0)$
and $(0,0)$ respectively. This classifies the history in two readings.

On the mixed case put
$$
D=V_{10962}-sx U_{6588}.
$$

| Test in order | h | L | $e^h L$ |
|---|---:|---:|---:|
| $U_{6561}\ne0$ | 32805 | $-x$ | $s U_{6561}$ |
| $D\ne0$ | 32832 | $xD$ | $xD$ |
| Otherwise | 32856 | $-xs$ | $-xs$ |

### Why the readings work for every f

At the origin each earlier monomial contributes its coefficient times
$\alpha r/3^i$, using the corresponding offset $-3^i$ above. The three
A contributions on the mixed row sum to $-3x\alpha=0$. The B
contributions sum to zero on **all** rows. After omitting the factor
$\alpha$, the sums are $s+x-x-s$, $x-x$ and $x+x-x-x$.
Consequently
$$
 U_{6561}=e A_{6561}\quad\text{on mixed histories},\qquad
 V_{10935}=e B_{10935}\quad\text{on all 56 histories}.
$$
The raw jets have $B_{10935}=1$ at 32805 and zero otherwise. On mixed
histories $A_{6561}=-sx$ at 32805 and zero otherwise. Thus one can read
$V_{10935}$ in place of $U_{6561}$, and on the odd branch this reports e.

The remaining mixed histories have no raw coefficients from offset 0
through 26 in either series. At offset 27 only the earlier offset
$-27$ can contribute. The two exponents are $27\cdot242$ and
$27\cdot404$. Since the quotients are 2 modulo three, the two shifts
are $x(2\beta+\alpha^2)$ and $s(2\beta+\alpha^2)$, respectively.
The targets are even. Hence D cancels the common motion exactly.
The replay verifies the displayed decoding rule in the word parameter
against the RR5 heads. These support and shift calculations extend that
finite check to arbitrary common invertible substitutions.

## Sharp costs in these two jets

A raw query returns one coefficient. Adaptive queries may use any
previous answers. The following worst-case costs hold already for
depth alone. The upper bounds recover both versions of the coefficient too.

| Supplied information | Adaptive raw | Fixed raw |
|---|---:|---:|
| Signs and mixed fiber | 3 | 3 |
| Signs only, worst over all sectors | 4 | 5 |
| No labels | 5 | 5 |

With opposite signs the history is always mixed. For equal signs,
ask $U_{6534}$ first. If it vanishes, $U_{6318}$ distinguishes the
specials. Otherwise use the three mixed readings. The five fixed queries
are those in the decoder above.

**Lower checks.** Restrict f to
$et(1+\alpha t+\beta t^2+\eta t^8)$ for both e and all 27 triples.
This restriction only makes recovery easier. For these histories
nonzero coefficients up to the cuts are confined to the five negative
offsets above and $0,3,\ldots,27$ per series. The raw support is checked
and all exponents are multiples of three. The program computes the 54
substitutions per history and tests depth recovery on the resulting
finite samples.

For a possible set of samples S, a decision tree of height d exists if
the depths already agree, or if $d>0$ and some coefficient partitions S
into sets each admitting height $d-1$. A constant query cannot help and
more than $3^d$ depths cannot fit. The replay applies this recursion to
all 30 positions, memoizing subsets. It excludes height two within
each mixed fiber, height three in each equal-sign sector and height
four on the union. To exclude four fixed queries at equal signs it
also checks every four-element subset. All other jet coordinates vanish.

### Designed linear measurements

When signs are supplied, one may instead charge one trit for a chosen
linear combination. On a mixed fiber $V_{10935}$ and D suffice.
Even for depth one form cannot work. The deeper histories fill all
nine target pairs as $\beta$ varies, with all earlier entries fixed.
The class $D=0$ has depth 32856 and $D=1,2$ both give 32832. A linear
form nonconstant along the common motion cannot separate even these
depths. One constant there must distinguish the three values of D to
separate zero from nonzero. This leaves no trit for depth 32805.

With only signs supplied, three fixed linear readings suffice:
$Y=U_{6480}+U_{5832}$, $V_{10935}$ and D. The value Y is zero on the
mixed row and $-x,x$ respectively on the specials. An adaptive version
asks $Q=Y+V_{10935}$ first. At zero ask D. At nonzero ask Y, which
distinguishes both specials from the odd branch. The replay checks
this routing on its sample, and the formulas prove it for every f.

## Reproduction

Run here with Python 3, C++17, GMP and pkg-config.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The calculation recomputes the two input jets through degree 10962
inclusive and uses the RR5 tie table for the independently computed
graph heads. The cost bounds concern the stated cutoffs and the 56
silent histories, with no Lean or all-length claim.

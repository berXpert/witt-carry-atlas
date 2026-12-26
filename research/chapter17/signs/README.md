# The third residue constructs a vulnerable partner

Start a prefix w with 2101 and append k pairs of units p,q.
Initialize $(\beta,h,c)=(1,0,0)$. Work modulo three. For each pair put
$g=\beta-p$ and $f=p-qg^2$, then replace

$$
(\beta,h,c)\gets(g,\ h-gf,\ c-qg^2).
$$

**Whenever $\beta=2$ and $k\ge2$, the endings 112122 and 211212
give opposite flags and differ in at most three positions through the
scaled cutoff below.** The first has gap zero. Set $d=8\cdot3^k$ and

$$
I=81d/2,\quad J=493d/12,\quad K=247d/6.
$$

Through degree K inclusive the first response minus the second equals

$$
t^I+h t^J+c t^K.
$$

At sixteen digits these are 8748, 8874, 8892. Once h is zero,
c selects a singleton, an equal-sign pair or an opposite-sign pair.
This predicts a partner from digits, with no fit to the list of
endpoints at the new length. It is a sufficient test for this motif.
It neither characterizes every vulnerable word nor predicts the first
flag cutoff. In particular the scaled cutoff is too short to recover
the flag at every even length from eighteen onward, as proved below.

## Four directions at both sixteen-digit windows

Start with 21011, then **either** digit 1 or 2, then the four-digit
key and one of the two endings. The following finite certificate gives
all four directions, even through 8910. Differences are left minus right
and zero outside the two listed coordinates through that degree.

| Key | Gap-zero ending | Positive-gap ending | 8748 | 8892 |
|---|---|---|---:|---:|
| 1121 | 111211 | 121121 | 1 | −1 |
| 1212 | 221211 | 112121 | 0 | 1 |
| 2121 | 112122 | 211212 | 1 | 1 |
| 2122 | 122121 | 112212 | −1 | 0 |

The [linear obstruction](../localization/README.md) therefore uses
only eight words for a fixed choice of the sixth digit. The third row
also follows through 8892 from the three-register rule above.

## Proof of the digit rule

Use the [seed notation](../ancestry/README.md). Write $Z=B-\beta A^2$,
$a=A/t^d$, $z=Z/t^{9d/4}$ and $T=t^{d/12}$. Fractional exponents here
only mark relative position. Missing nonintegral degrees have zero
coefficient. All windows in this section are inclusive.

To see c directly, a starts with −1 and its next possible term is
at $T^4$. Through $T^2$ the normalized residual z is $1+hT+cT^2$.
The [last-digit calculation](../flip/README.md) gives the first two
terms. The following refinement proves the third and also supplies
the extra precision needed for a companion construction.

Retain a through $T^5$ and z through $T^{8/3}$. With four additional
registers u,v,j,l initially zero, the invariants are

$$
a=-1+uT^4+T^{9/2}+vT^5,
\qquad
z=1+hT+cT^2+jT^{7/3}-hT^{5/2}+lT^{8/3}.
$$

The seed check needs only degrees through 19. Use old register values
on every right side. In addition to the three updates above, set

$$
u'=u+f,\qquad v'=v+qg,\qquad
j'=j+g(fu-qgh),\qquad l'=l+g(fv-qgc).
$$

Indeed, the [pair expansion](../../chapter16/states/README.md)
under the seed bounds gives $A'=A^3+L+O(9d/2)$,
$B'=(Z+gA^2)^3+O(8d)$ where
$L=pA^4-q(Z+gA^2)^2$. The expansion of $M=L/t^{4d}$ through $T^5$ is

$$
M=f(1-uT^4-T^{9/2}-vT^5)+qgT^3(1+hT+cT^2).
$$

At the seed, $d=8$ and the window bounds are 36, 84 and 108.
These suffice for the weaker pair expansion here. Its A remainder
starts at 36, above the last retained degree $3d+15d/12=34$.
The residual remainder starts at 60, above
$27d/4+8d/12=59\tfrac13$. Both strict inequalities scale with d
under the propagated seed bounds.

Now $T'=T^3$. Through $T^{15}$ the new a is $a^3+T^{12}M$.
Since $Z'=Z^3+gA^3L+O(15d/2)$, through $T^8$ the new z is
$z^3-gT^3M$. Reading the coefficients proves the register formulas.

## Two six-digit identities

At $k\ge2$ the [stronger prefix windows](../localization/README.md)
permit three iterations of the [two-unit formula](../../chapter16/unitstates/README.md).
Treat A and Z as indeterminates with weights 4 and 9 in units of d/4.
Start B at $Z+\beta A^2$. At each step set $X=B-pA^2$ and substitute

$$
(A,B)\gets (A^3+pA^4+A^5-qX^2,\ X^3+qX^4).
$$

The [short formal expansion](check.py) retains A through weights 21,
57, 165, respectively, and B through 33, 93, 273. These follow from
initial relative precision $5d/4$ and adding the current depth on
each step. The omitted remainders start strictly beyond these bounds.
At K the maximum integer weight is 164. For the following pairs of
endings the surviving differences are

| Prefix residue | Left / right | Difference through K |
|---|---|---|
| 2 | 112122 / 211212 | $A^{41}+A^{32}Z^4+Z^{18}$ |
| 1 | 221211 / 112121 | $A^{41}-A^{32}Z^4+A^{27}Z^6+Z^{18}$ |

The residue update gives opposite flags in each row. Divide the first
difference by $t^I$ and retain through $T^8$. The result is
$1+T^6(-1+z^4)=1+hT^7+cT^8$. This proves the announced law.

For the second row require $(\beta,h,c,j)=(1,0,2,0)$. After division
the result is $1-z^6-T^6(1+z^4)$. Through $T^8$ this equals
$(1+l)T^8$. In particular l=0 or 1 gives the missing singleton at K,
while **l=2 produces an exact opposite-flag collision** through K.
The extra term matters because cubing a term at $T^{8/3}$ moves it
to $T^8$.

## Reachability and its consequence

From the seed, enumerate the set of register states after each pair by
taking the union of the four possible transitions. The [replay](results.txt)
checks that for k from 3 through 10, the first row admits all three
c values with h zero and the second admits l=0 or 1 under its stated
conditions. It also checks that l=2 there is possible for every k
from 4 through 10. The state set at 10 equals that at 7, so the
same conclusions repeat indefinitely by deterministic set update.

The finished word length is $10+2k$. At every even length at least
sixteen the scaled window therefore contains both singleton directions
and both joint signs. At every even length at least eighteen it also
has an opposite-flag collision. For example at eighteen append
221211 and 112121 to 210122211111. These words agree through 26676.
No check computed solely from identical readings can repair such
ambiguity. This says nothing about protection at a longer window.

## Replay

Run `python3 -B check.py "$T" | diff -u results.txt -` here, with
the Cycle 2 scratch directory T containing f14, s10 and s12.
The code checks the formal expansions, the reachable sets, the eight
sixteen-digit examples and the indicated two routes through length
eighteen. The length-fourteen rows use the ghost scan. At sixteen and
eighteen the numerical checks use the same pair expansion as the
proof, starting from actual shorter ghost seeds. This is a research
proof with finite calculations and no Lean formalization.

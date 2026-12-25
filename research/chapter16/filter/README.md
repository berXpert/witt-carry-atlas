# 16.35 · Why one family stays symmetric

Base `993a4173789309bfd8948ce642afe3ea7faf02cb`.
[Earlier test](../cover/README.md) · [Six endings](../triplet/README.md) ·
[Replay](../../../CHECKS.md#cycle-ten)

The three groups reach state 19 in cover A before the same
six endings. At the measured endpoints the first group **stays**
symmetric. It has no previous reversal failure to undo. The machine
identifies possible paths but loses the following arithmetic data.

## The distinction at generation nine

At k of length nine take the next sign b=2 (−1 in the field), or
its opposite on the negative word. Put $E=B(k)-bA(k)^2$. Its order
is $5s$ and the order of A is $2s$. Look at

$$
K=A(k)^5-bE^2,\qquad j=\operatorname{ord}K-10s.
$$

Both terms start at the same degree. The leading coefficient of K
is the leading coefficient of A minus b, since every nonzero ternary
coefficient squares to one. A nonzero difference gives j=0. Otherwise
look for the first surviving coefficient.

| k | s | Leading A on k / negative | j on k / negative | Excesses δ | Short gap | Long gap |
|---|---:|---|---|---|---:|---:|
|122202202|54|+1 / −1|0 / 0|0 / 0|0|0|
|122212222|81|−1 / +1|6 / 9|54 / 81|27|81|
|122222222|81|−1 / +1|6 / 9|54 / 81|27|81|

The sign test decides whether cancellation starts. Only the next
orders decide whether the two sides separate. The two successful
prefixes are exchanged by the [12221 and 12222 swap](../language/README.md).
Here the same readings persist on these specific paths beyond the
original census. This does not establish an infinite subtree symmetry.

The continuation is b0bb0 followed by one of the six endings. At
the endpoints the two short endings use delay $39D+δ$, the four
long ones $45D+3δ$, with $D=18s$ and $δ=9j$ in the strict range below.
This explains both exact reversal at 37908 and 43740 in the first
group and the splits 56916/56943 and 65772/65853 in the others.

## Six-digit rule and the prospective test

Let $v=u0$ as in the [triplet proof](../triplet/README.md).
Take $d(u)=D$, $e(u)=5D/3$, $W_0(u)\ge4D$, $W_1(u)\ge6D$
and the remaining window hypotheses there. Write $T=A(v)$ and
$X=A(vaa)$ for either unit a. Then

$$
X+T^5=B(u)^3+A(u)^5+O(17D/3).
$$

Here O is an absolute degree bound. Indeed $T=A(u)+B(u)$ and
$B(v)=T^3+O(11D/3)$ by the zero formula. Ghost two at v agrees
with the third ghost at u below $9D$ and thus gives
$C(v)=B(u)^3+O(6D)$. The repeated unit formula now gives
$X=C(v)+O(17D/3)$, since $T^2(B(v)-T^3)$ starts at that cutoff
and the term involving $B(v)^2$ starts at $6D$. The fifth powers
of T and A(u) agree below the same cutoff. Thus X has order $5D$
and the excess is the order of $B(u)^3+A(u)^5$ minus $5D$
whenever this is below $2D/3$.

We used this last expression, six digits before each endpoint,
to [freeze twelve length-21 forecasts](frozen21.txt) in
`757afe70f0622ec51d12ea40a9a97cffcfe0a85d` before direct traversal.
The [checker](verify.py) compared the paired depths, tie orders,
delayed signs, exact delays and absence of earlier failures. All
twelve matched. Both prefixes 1221111222220220 and 1221112222220220
give D=4374 and excesses 189 and 54. The four long endings per
prefix give 197397 and 196992, the other two 170775 and 170640.
These prefixes are related by an earlier swap, so the twelve
measurements do not represent twelve independent mechanisms.

## Moving the test ten digits back

This is a research deduction, not a Lean theorem. It was developed
after recording the six-digit forecasts. Set $h=kb$, $u=h0bb$,
$v=u0$. Assume b is a unit, $s>0$, orders $2s,4s,5s$ for A(k), B(k),
E and windows at k of at least $9s,18s,27s$ at indices 0,1,2.
The [window recurrence](../transfer/README.md) gives the following
lower bounds in units of s, using the orders established below.

| Word | d/s | W0 | W1 | W2 | W3 | W4 |
|---|---:|---:|---:|---:|---:|---:|
| h |5|18|27|54|81|162|
| h0 |5|15|45|81|162|243|
| h0b |10|45|81|135|243|486|
| u |18|81|135|243|486|729|
| v |18|54|162|486|729|1458|

Write $F=A(h)=E$, $G=B(h)=A(k)^3+O(8s)$ by the unit formula.
At h0 put $P=F+G$ and $Q=B(h0)$. The zero formula and ghost
comparison give $Q=P^3+O(16s)$ and $C(h0)=G^3+O(27s)$.
The latter uses the zero shift at h and reduction below $45s$.
Then $Z=A(h0b)=Q-bP^2$ has order $10s$, and $B(h0b)$ has
order $18s$ since its leading contribution is $G^3$.
Repeating b gives $A(u)=G^3+O(26s)$ because the first error
$P^2(Q-P^3)$ starts at $26s$. The unit rule at h0b gives
$B(u)=Z^3+O(40s)$ using $W_0(h0b)\ge45s$. In particular the
orders at u are $18s,30s$. Cubing and taking fifth powers gives

$$
\begin{aligned}
B(u)^3+A(u)^5
 &= -b F^{18}+G^{15}+O(98s)\\
 &= (A(k)^5-bE^2)^9+O(96s).
\end{aligned}
$$

Indeed $Z^9=Q^9-bP^{18}$ and $P^{18}-F^{18}=O(99s)$ by
Frobenius. Replacing G by $A(k)^3$ in $G^{15}$ costs $96s$.
Thus $9j<6s$ suffices to read $δ=9j$. At the cutoff the test
abstains. For instance the 13-digit development family is outside
this strict range on both sides. Its six-digit rule still works.

[Early readings](early.txt) list target length, k, and triples
(leading A in field notation, j, inferred excess or None).
The length-23 rows are deductions for the selected endings only.
They predict one group with zero gaps, two groups with short/long
gaps −108/−324 and four groups with 81/243. They have no direct
length-23 traversal or check for earlier failures. No global
coverage or recall estimate is implied.

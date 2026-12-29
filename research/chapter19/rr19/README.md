# RR19 · Every six-line grid extension

[Chapter 19](../README.md) · [Forecast](forecast.md) · [Cell proof](cells/README.md) ·
[Generator](complete.py) · [Counts](expected.txt) · [Independent audit](review/README.md) · [Lean](formal/README.md)

**Each of the 40,824 residual supports admits exactly 13,122 sets of
six grid lines.** Every set consists of three pairs of opposite lines.
Two trits of the residual data determine which line sets work.
The triple signs then determine whether each set has three or six
ways to occupy its lines.

| Object counted | Count |
|---|---:|
| Line sets per residual support and grid allocation | 4,374 |
| Line sets per residual support across all allocations | 13,122 |
| Distinct grid line sets across all residual supports | 118,098 |
| Compatible combinations of residual support and grid line set | 535,692,528 |
| Distinct optimal 37-site supports | **2,008,846,980** |

Counts distinguish actual RR8 observations, with no ordering on the
lines or sites. They do not count changes of basis. The last two
numbers follow from the parametrization and multiplicities below.
The [audit](review/README.md) checks one full example for every
distinct set of six grid lines.

Base `f69072a01e0c63f456b38b73c0b427cb41968729`. The [forecast](forecast.md)
at `2efac6c` predicted opposite intercepts and six free trits per
cell layout. Both predictions hold.

## Select the six lines

Use the [RR8 coordinates](../rr8/image/README.md). Write
$x=U_{-2187}$, $D=U_0-V_6$, $q=U_9$ and $u=U_{27}$. The two
[RR17 labels](../rr17/README.md) $t_1,t_2$ determine r and b by
$t_1=r+b$, $t_2=r-b$. Work over the ternary field throughout.

1. Pick the allocation 01, 18 or 26. Choose a sign j and any trit s.
   Set $jt$ equal to 0, 2 or 1 respectively.
2. At $x=1$ use one cell $(D,q)=(-j,s)$ and the two cells
   $(j,s+i)$ for $i\ne t$. At $x=-1$ negate these three labels.
3. Choose one vector $c$ of six trits indexed by offsets
   $6,12,15,18,21,24$. In each cell set
   $V_k=x c_k$ at those offsets except
   $$V_{18}=x c_{18}+r q-bD/2.$$
   The remaining free coordinates are $V_9=x-q$ and
   $V_{27}=q+x-u$. Let u run over the three trits.

These data specify actual sites by the [grid parametrization](count.py).
Equivalently take the intercept at $u=0$ and add multiples of
$e_{U_{27}}-e_{V_{27}}$. The formula gives $2\cdot3\cdot3^6=4374$
choices per allocation. Each set recovers its split sign j, singleton
value s and omitted t. In the positive half, subtracting the two
split values of $V_{18}$ determines r. Comparing across D then gives
b and the constant term. Thus different $(r,b)$ give disjoint families.
All nine classes occur, each for 4,536 residual supports.

## Why every extension has this form

The [cell proof](cells/README.md) solves the first moments on the
six labels and proves steps 1 and 2. For step 3 take any of the six
transverse coordinates y, using the corrected linear form
$$
y=V_{18}-r q+b(V_0+D)/2
$$
at offset 18. All six vanish on the selected residual lines by RR17.
The [replay](count.py) checks this on the entire relevant residual
image. On G we have $V_0=0$, and y is constant along each line.

Let $m_i$ be the three first moments in u on line i. Cubic cancellation
for $uy,xuy,quy$ gives zero for the sums of $m_i y_i$ multiplied
respectively by $1,x,q$. The first two equations separate the two
halves. Within each half the three m columns sum to zero and span
the B,C plane, so all three y values coincide. The B component of
the q equation then forces the two half values to be opposite,
since each half has $\sum q_i m_i=e_B$. This proves step 3 and
antipodality in the full observation space. [Lean](formal/README.md)
checks this equivalence for vector values of arbitrary dimension.

## Why every choice extends

Start from the [RR18 witness](../rr18/construct.py) for the requested
key. It has $j=s=1$ and $c=0$. The RR18 omission changes translate
points along their lines, leaving all intercepts fixed. On G apply
$$
x'=jx,\quad D'=D,\quad q'=q-x+s x',\quad u'=u,
\qquad y'=y+x'c
$$
where y now denotes the six corrected coordinates together.
This gives exactly the requested cell labels and intercepts, including
when the two halves exchange. The grid coordinates depend linearly
on these parameters. Each change is therefore a fixed multiple of x.
Replacing x in the **increments** by $-U_{-729}$ gives a global
linear transformation that fixes R pointwise. It is bijective on G
by the displayed equations. Pullback preserves degree at most three,
so the transported weights still annihilate cubics. The three residual
pairings and all grid costs are unchanged.

## Counting individual sites

Let S be the sum modulo three of the three residual triple signs.
The [placement equations](cells/README.md#triple-placement) allow
two choices of grid triple locations when $S=0$ and one otherwise.
In the former case the two grid triples lie in the same half and
their uniform A weights are opposite. To exchange halves negate
their sites and their A weights, keeping B and C fixed. This
preserves the A moments because a full line sum of a cubic is
affine in the intercept and the constant contributions cancel.
Each affected line has B,C weight zero at exactly one site.
The exchange turns the previous triples into pairs and their
opposites into triples. The pure A columns and the two shifted
column types on each triple give the same allocation.

For each placement there are [exactly three choices](cells/README.md#exactly-three-site-choices-per-placement).
All arise by adding $x z$ to u simultaneously on the six lines,
for one trit z. This is a grid translation along the fixed direction,
again extended by the selector $-U_{-729}$. It moves every pair's
omitted site, so the resulting supports are distinct. Conversely the
second moments leave only this one parameter once the placement
is fixed.

The two constant sign words among eight give $S=0$. The RR18 counts
are independent of those signs. Thus 10,206 residual supports admit
six completions per line set and 30,618 admit three. The total is
$$
13122(10206\cdot6+30618\cdot3)=2,008,846,980.
$$
There is no double counting. Each union recovers its residual sites,
the six grid intercepts, triple locations and omitted sites.
[RR13](../rr13/README.md) also gives uniqueness of the normalized
tests on an optimal support.

## Generate and verify

Run from the root with Python 3.10+ and the pinned Lean toolchain.

```sh
python3 -B research/chapter19/rr19/complete.py '01 0 111 0000000000 2200011' 2 0 012012
bash research/chapter19/rr19/replay.sh
```

The first command takes a quoted [RR18 key](../rr18/README.md#counting-and-replay),
j, s and the six digits of c. It emits all completions as consecutive
100, 010, 001 triples. The example emits six triples. The replay
checks the cell equations, all RR18 key counts and all 118,098
distinct line sets. It also verifies [7,290 placements and shifts](placements.py)
on one layout per RR17 case. The arithmetic inputs, counting argument
and finite audits remain external to Lean.

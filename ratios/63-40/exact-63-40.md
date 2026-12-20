# An exact ternary Witt word for 63/40

**Research note · December 19, 2026**

## The witness

Let $U(w)$ be the response of the last coordinate of $(1,w,0)+[t]$ in 3-typical Witt addition over $\mathbb F_3[t]$, with $t$ formal. The interior $w$ runs from the low to the high coordinate. Put
$$
d=\operatorname{ord}_t U(w),\qquad e=\operatorname{ord}_t(U(w0)-U(w)),\qquad r=e/d.
$$
Always keep the orientation of $r$ during a construction. At the end, if $3/2<r<2$, the family is $\{r,3/r\}$.

The following 67-digit interior gives the exact ratio. Its length excludes the outer 1 and 0.

~~~
1020110011010101101010101101011010110101101011010101101010101101011
~~~

The common scale is $528958107648$. The orders are $(d,e)=528958107648(40,63)$. The partner of $63/40$ is $40/21$. There is no claim of minimal length.

Start from 102011001101. Append the blocks $A,S,A,B,A,A,S$ from left to right.

| Appended block | Total digits | $d$ | $e$ | Ratio |
|---|---:|---:|---:|---:|
| Seed | 12 | 270 | 432 | $8/5$ |
| A | 19 | 6,912 | 9,720 | $45/32$ |
| S | 31 | 1,492,992 | 2,340,576 | $301/192$ |
| A | 38 | 37,931,328 | 53,747,712 | $384/271$ |
| B | 41 | 161,243,136 | 227,587,968 | $271/192$ |
| A | 48 | 3,945,417,984 | 5,804,752,896 | $128/87$ |
| A | 55 | 97,955,205,120 | 142,035,047,424 | $29/20$ |
| S | 67 | 21,158,324,305,920 | 33,324,360,781,824 | $63/40$ |

In fact this gives infinitely many exact interiors. Insert $k\ge0$ copies of $S$ immediately after the seed. Since $S(8/5)=8/5$, each insertion multiplies both final orders by 216 and adds 12 digits.

## Three maps and a backwards test

The following laws hold for the certified starting states and generated words below. Write $m=d,n=e,q=n/m$. Use $4/3<q\le8/5$ for A and S. Use $4/3<q<3/2$ for B.

| Block | Digits | $(d',e')$ | Ratio |
|---|---|---|---|
| A | 0101101 | $(16m+6n,36m)$ | $18/(8+3q)$ |
| B | 011 | $(3n,6m)$ | $2/q$ |
| S | 010101101011 | $(216m,288m+36n)$ | $(8+q)/6$ |

For the search, combine A then B into $P(q)=(8+3q)/9$. The three maps $A,P,S$ preserve $(4/3,8/5]$. B exchanges the outputs of A and P. Two B steps in the permitted range restore the ratio, and B cannot follow S. For each permitted low seed in the final list its B partner is included. Thus A, P and S suffice for the ratio search. This concerns the particular certified language of blocks, not arbitrary digit sequences.

For a target $y$, try all of
$$
A^{-1}(y)=6/y-8/3,\quad P^{-1}(y)=3y-8/3,\quad S^{-1}(y)=6y-8.
$$
Keep values in $D=[4/3,8/5]$, including the lower endpoint for limits. A finite path to a seed yields an exact word by reversing the path. Starting seeds are strictly above $4/3$, and all forward images stay strictly above it. The search for $63/40$ runs through $29/20,128/87,271/192,301/192,45/32,8/5$. At $271/192$ there is a genuine choice of inverse. Taking the P branch leads to the seed.

Here is why the other outcomes can also be certified when the inverse graph is finite.

* If there is a path to a seed, the value is exact. This criterion is necessary as well as sufficient within the specified construction.
* If all possible paths terminate without a seed, the value lies outside this orbit closure.
* If no seed is reachable but a cycle is reachable, the value is a limit only within this construction.

In the last case traversing arbitrarily long inverse paths and applying their forward compositions to any seed approximates the target. Indeed A, P, S have absolute derivatives bounded by $3/8,1/3,1/6$ on $D$. The target and the approximant are in the same image of $D$, whose width is at most $(3/8)^k |D|$ after $k$ steps. Conversely, if distinct finite images converge to the target, their depths must be unbounded. For every $k$ a subsequence shares the last $k$ maps, so their closed image of $D$ contains the target. This yields arbitrarily long inverse paths and hence a reachable cycle in a finite graph. A search that exceeds the graph size cap is marked unresolved. No such case occurred in the table.

## How changing the seed changes exactness

Take $43/27$. Its only inverse chain is
$$
43/27\xleftarrow{S}14/9\xleftarrow{S}4/3\xleftarrow{P}4/3.
$$
From $8/5$, $S(S(P^k(8/5)))$ tends to $43/27$ with error $1/(135\cdot3^k)$ and never reaches it. No other path from this seed reaches it either. Starting at 1212011, whose ratio is $14/9$, a single S gives 1212011010101101011. The independent ghost calculation gives $(11664,18576)$, exactly $43/27$.

The census covers every reduced fraction in $[80/51,8/5]$ with positive denominator at most 1,000. Each row adds to the preceding set of allowed starting ratios. The maps are unchanged. Counts of exact and limit-only values below refer to this system.

| Added starting ratios | Exact through 500 | Limit only through 500 | Exact through 1,000 | Limit only through 1,000 |
|---|---:|---:|---:|---:|
| $8/5$ | 14 | 57 | 32 | 115 |
| $3/2$ | 44 | 27 | 97 | 50 |
| $14/9$ | 64 | 7 | 134 | 13 |
| $53/36,72/53$ | 69 | 2 | 141 | 6 |
| $161/108,216/161$ | 71 | 0 | 144 | 3 |

Through 500, 2,320 of 2,391 fractions lie outside the restricted closure. Through 1,000, 9,395 of 9,542 do. These numbers provide no general exclusion for unrestricted words. The additional seeds were selected after inspecting the inverse paths, so this experiment is not a random sample or a frequency prediction.

### A repeatable cycle with denominator 647

The first two remaining cases have a common cycle. Read arrows in forward order.

$$
\frac{1016}{647}\xrightarrow{S}\frac{1032}{647}
\xrightarrow{S}\frac{3104}{1941}
\xrightarrow{P}\frac{920}{647}
\xrightarrow{S}\frac{1016}{647}.
$$

The lap is $L(q)=(q+1016)/648$. Its fixed point is $1016/(648-1)$ and its error multiplier is $1/648$. Inverse search has one extra branch at $920/647$, to $2143/1380$, which has no predecessor in $D$. No node is a chosen seed. This proves nonattainment for these seven seeds with these three maps. Exact attainment by unrestricted ternary interiors remains open here. The denominator comes from closing the cycle. Neither primality nor the appearance of 647 implies global exclusion.

### A separate route to the third case

The remaining value $1544/969$ illustrates the danger of generalizing a restricted exclusion. The wider block law in wider/witt-density.md gives the route
$$
72/47\xrightarrow{F_2}224/141\xrightarrow{G_5}94/55
\xrightarrow{F_4}1147/660\xrightarrow{F_1}323/220
\xrightarrow{B}440/323\xrightarrow{S}504/323\xrightarrow{S}1544/969.
$$
Start at 101010122201. The resulting 94-digit word and orders are in extra.txt. Here $G_5$ uses five repetitions of 10, outside the earlier seven-map covering list. Sections 5–7 of the wider argument apply for every $k\ge1$ with $\tau>27M/4$ for G, which holds here. The starting row bounds are checked directly and $72/47<5/3$, so no additional high-range hypothesis is needed at the start. This extra example depends on the wider induction. The 67-digit witness and the census have their own check below.

## Verification of the carry laws

This is a computer-assisted derivation. It has not been externally reviewed or formalized. The seeds and the 19-digit example are checked directly from the Witt equations. Large orders use weighted polynomial identities, without expanding trillions of coefficients.

Choose integral lifts $b_i=0,1,-1$ of the digits and integral lifts $u_i$ of the responses, with $u_0=t$. At the next coordinate $\ell$ set
$$
L_i(b,z)=\frac{(b+z)^{3^i}-b^{3^i}}{3^i},\quad
f_{b,i}=L_{i+1}(b,z)-L_i(b,z),\quad
R_j=\frac{t^{3^{\ell+j}}}{3^{\ell+j}}-\sum_{i<\ell}L_{\ell+j-i}(b_i,u_i).
$$
Take $a_0=R_0$ and $a_i=R_i-R_{i-1}$ for $i>0$. Ghost addition gives $U=a_0$ modulo 3. A digit $b$ sends row $i$ to $a_{i+1}-f_{b,i}(U)$ using an integral lift. The zero change is $a_1-U^3/3$. Changing lifts by a multiple of 3 is harmless because every cubing gains at least one digit of precision. Compare rational coefficients modulo the additive subgroup $3\mathbb Z_{(3)}$, retaining fractions before combination. Row order is the first degree outside that subgroup.

The first surviving correction power for 0 is $3^i$. For a unit it is $2\cdot3^s$ at $i=2s$ and $4\cdot3^s$ at $i=2s+1$, with unit coefficient. For the coefficient proof see section 4 of the bundled wider note. Briefly, the coefficient at $k$ for the unit 1 is the difference of the products $(-1)^{k-1}\prod_{h<k}(1-3^i/h)/k$ at successive indices, with $h$ positive. For $k>1$ the difference vanishes if $\lfloor\log_3(k-1)\rfloor+v_3(k)<i$. Up to the leading powers this leaves the endpoints and, in the odd case, $3^{s+1}$, which vanishes by pairing denominators $3^s,2\cdot3^s$. At each endpoint the single denominator with highest valuation yields a unit. The index 0 follows by expansion.

Use the following input bounds. Row 0 has order $m$ and each row $2s+1$ has order $3^s n$ with a unit leading coefficient. Each row $2s$ for $s>0$ has order at least $3^{s-1}\min(3m,2n)$. Since $n<3m$, the first odd row order indeed equals $e$.

**Seed check.** trace.cpp uses the ghost equations with modular cubing for every prefix. allseeds.txt records each prefix order and leading coefficient. The initial rows equal $f_{0,i}(t)-f_{1,i}(t)$. For an output row $i$ after a word of length $l$, compare the shifted incoming row $i+l$ and each digit correction of order at least $g_{b_j}(i+l-1-j)d_j$, with $g$ the correction power above and $d_j$ the response order before digit $j$. At row 1 the minimum is a unique unit correction. At row 2 the lower bound suffices. Raising the row index by two triples unit costs and multiplies zero costs by nine, so the checks extend to all positive rows. The same argument applies to the ends of the three blocks because incoming bounds triple.

**Within-block check.** carry.py assigns weights in units of $m/90$. The input order is 90. The third positive row has exact weight $270q$. The program checks each proposed leading monomial in the input response and row 3, denoted by variables $z_0,z_3$. Their respective powers at successive positions, including position zero, are stored in expected. In particular the final monomials for A, B and S are $z_0^{16}z_3^2,z_3,z_0^{216}$ up to units. These give the stated new first orders.

At position $j$ the polynomial carried from earlier corrections is combined with incoming row $j$. Fractional monomials are grouped with this incoming remainder. Their weights are checked to be at least its lower bound and strictly higher than the exact bound for row 3. The aggregate is integral because the response and the other terms are integral. It can therefore be represented by a new variable $z_j$ of at least that weight, with exact weight for $j=0,3$. No independence of variables is assumed. A unique leading monomial involving only the two known leading variables ensures no cancellation at the proposed degree.

Truncation bounds propagate backwards. A correction of initial power $p$ with input order at least $d$ needs that input only through $K-(p-1)d$ to compute through $K$. The forward pass uses exact rational coefficients. Monomial weights are affine separately on $(4/3,3/2]$ and $[3/2,8/5]$. The code checks competing terms at both endpoints, permitting a tie at the excluded lower endpoint only. Positive row estimates are verified at both endpoints too. Thus the calculation covers every generated input. For B only the lower interval is used, with $3/2$ excluded from the actual transitions.

## Reproduction

Use Python 3.9 or later with assertions enabled. Run these commands in the extracted folder. The precomputed seed traces are included.

~~~sh
python carry.py
python classify.py 63/40
python classify.py
python extra.py
~~~

To repeat the direct integer checks use GNU C++17 with GMP. The optional wider identities require SymPy.

~~~sh
for name in trace special direct
do
  g++ -O3 -std=c++17 "$name.cpp" -lgmpxx -lgmp -o "$name"
done
./trace > new-seeds.txt
diff -u allseeds.txt new-seeds.txt
./special > new-special.txt
diff -u special.txt new-special.txt
./direct < sample.txt > direct-result.txt
diff -u sample.txt direct-result.txt
python wider/first.py
python wider/identities.py
~~~

The census.csv status columns refer to successively larger seed lists. The source, path, word and orders refer to the final list. P expands to AB. Import long integers and digit strings as text. The wider note is included as background for the scalar coefficient bound and the extra example. Its earlier experiments are separate from the present census.


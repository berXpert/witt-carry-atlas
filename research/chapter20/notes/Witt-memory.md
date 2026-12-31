# Arithmetic memory and scaling equivalence

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Witt Carry Atlas · 30 December 2026

**Result.** The four-seed equivalence conjecture is false. The first eight counterexamples occur at extension length eight. A separate result gives infinite families of continuations preserving agreement and disagreement. The all-length arguments below are research proofs, not Lean-verified results. The finite disproof does not depend on them.

## 1. What was compared

Use the [Chapter 15 convention](https://github.com/berXpert/witt-carry-atlas/blob/main/research/chapter15/README.md). Digits run low to high, retaining zeros. For the ordinary ternary word $w$ of length $n$, the response is $A_w=((1,w,0)+[t])_{n+1}$ in ternary Witt coordinates. The profile $G(w)$ lists its orders at $0,-1,1$. The first two agree by reflection. For seed $w$ and finite extension $u$, record the common ratio $k$ if $G(wu)=kG(w)$ and a single failure symbol otherwise. The ratio may be rational. A failure does not require distinct failure values to be distinguished.

| Seed | Conventional base 3 | Atlas word | Initial profile | After 10111221 | Common factor |
|---|---|---|---|---|---|
| 31 | 1011 | 1101 | (10,10,18) | (810,810,1458) | 81 |
| 35 | 1022 | 2201 | (10,10,8) | (828,828,648) | None |
| 58 | 2011 | 1102 | (10,10,18) | (816,816,1458) | None |
| 62 | 2022 | 2202 | (10,10,8) | (810,810,648) | 81 |

The final numbers are 344200, 344204, 344227 and 344231. In all cases the order at 1 scales by 81. The order at 0 exposes the difference. In conventional digits $a0bb$, exactly the two seeds with $a=b$ scale uniformly.

Every shortest witness has the form $s0aab\bar a\bar a a$, with $s,a,b$ independently 1 or 2 and $\bar a=3-a$. The first sign swaps the exceptional orders 828 and 816 on 35 and 58. The other two choices leave the displayed profiles unchanged. This is an exhaustive classification at length eight.

| Extension length | All four uniformly scale by the same factor | All four fail | Split |
|---|---:|---:|---:|
| 1 | 1 | 2 | 0 |
| 2 | 7 | 2 | 0 |
| 3 | 11 | 16 | 0 |
| 4 | 57 | 24 | 0 |
| 5 | 119 | 124 | 0 |
| 6 | 473 | 256 | 0 |
| 7 | 1,167 | 1,020 | 0 |
| 8 | 4,073 | 2,480 | 8 |
| 9 | 10,951 | 8,724 | 8 |
| 10 | 35,701 | 23,276 | 72 |

All 88 splits have exactly the same successful pair, 31 and 62. The two pairs are candidate equivalence classes through ten digits only. Extending a witness is not guaranteed to preserve its split. For example 101112211 makes all four fail.

## 2. What the last sign detects

After 1011122 the zero orders are all 324. Let $A$ be the response there and $B$ the second coordinate of the Witt residual. The two sign responses are $B-A^2$ and $B+A^2$. The second has order 648 on every seed. The first has order strictly above 648 on each, so $B$ and $A^2$ agree at their leading term. The first mismatch is at degree 810, 828, 816 or 810 respectively. Thus the final sign reveals how far cancellation continues. The extra delays beyond 648 are 162, 180, 168 and 162. This is an exact explanation at the coefficient level. Deriving the extra 18 and 6 directly from the seed digits without series evaluation remains open.

For an especially direct memory test, compare histories 0101 and 0012 from 35. Both reach the same profile (40,40,32). The suffix 12 gives (120,120,96) and (140,140,112). These need different outputs even with equal width and equal current orders.

### A lower bound on memory

Consider a deterministic machine initialized by the seed, reading one extension digit at a time. After any stop it must answer just yes or no to uniform scaling relative to the initial seed. The state includes any stored seed, clock or history. Two prefixes cannot occupy the same state if some common continuation, possibly empty, gives opposite answers. In the finite census we only compare suffixes fitting both horizons. The following are certified lower bounds, not claims of minimality.

| Maximum length | Seed 35 alone | Machine handling all four |
|---|---:|---:|
| 6 | 25 | 25 |
| 7 | 28 | 28 |
| 8 | 37 | 44 |
| 9 | 52 | 59 |
| 10 | 67 | 78 |

The replay greedily selects histories with distinct remaining decision trees, restricting longer trees to the available depth before each comparison. It then checks every pair of the 78 selected histories by searching the actual suffix answers. Consequently at least seven binary bits of state are necessary even for 35 alone. This does not show that finite memory is impossible.

## 3. Why agreement persists on an infinite family

Use the scalar bounds in Witt-neighborhoods.md and the C and E conditions in Witt-blocks.md, both included in the replay. Details of the seed extension and the new split argument follow. At each place write $v$ for local order, $r=y-Vy$ for the residual of the padded output suffix, $A=r_0$ and $d=v(A)>0$. The [residual update](https://github.com/berXpert/witt-carry-atlas/blob/main/exploration/residuals.md) is $r'=Sr+D_b(A)$ with $S$ the coordinate shift, $D_0(X)=[X]$ and $D_b(X)=S([X]+[b])+[X+b]-[b]$. For signs, coordinate $j$ has order at least $L_j$ in $X$, where $L_{2h}=2·3^h$ and $L_{2h+1}=4·3^h$. The even bounds are attained. The two conditions are

* C requires $v(r_j)≥d L_{j+1}/5$ for $j≥1$.
* E requires $v(r_{2h})=3^h d$ and $v(r_{2h+1})>3^h·3d/2$ for all $h≥0$.

E implies C. From C, zero preserves $d$ and C, and 0 followed by either sign doubles $d$ and establishes E. From E, two signs triple $d$ and preserve E. To see the tripling, at the intermediate step even and odd bounds are respectively $>1.5d·3^h$ and $=3d·3^h$. The next shift gives even order $3d·3^h$ and odd order $>4.5d·3^h$ since the scalar terms have strictly higher orders than these thresholds. The carry bounds follow from Witt homogeneity, as in the included proofs.

**Checking the four seeds.** For 35 and 62 the previous calculation starts at 22 in C and appends 01 or 02. At zero and minus one, the identical lower-bound argument for 11 gives $v(r_j)≥L_{j+1}$ and $d=5$, hence C. It remains to check 31 and 58 at 1. This requires care because the intermediate word 11 has order zero at 1.

Write $t=1+s$ and $T(s)=S([1]+[s])$. The empty suffix is $[1]+Y$ with $Y=-T(s)-T(-s)$. Its variable residual is $R=Y-VY=-D_1(s)-D_1(-s)$. It satisfies $v(R_j)≥L_j$ with equality at all even indices. Indeed the even leading powers have the same coefficient for both signs of $s$, and carries from earlier coordinates have strictly higher order. When the suffix is $[1]+Y$, appending a 1 produces $[1]+S(Y+[-1])$ by $[1]+[1]=[-1]+V[1]$. Appending 0 gives $S(Y+[1])$. Thus the variable residual follows four ordinary sign steps with signs $-1,-1,+1,b$ for the word $110b$.

The first-coordinate orders **before** the four steps are 2, 4, 6 and 12. The first is the order of $Y_0=2s^2$. The other three are the orders at 1 of $A_1-1$, $A_{11}-1$ and $A_{110}$ respectively. The first two differences start with $2s^4$ and $2s^6$, and the last response starts with $s^{12}$. These small computations are checked by audit.py. After $i$ steps the bounds are $L_{j+i}$, with equality whenever $j+i$ is even. At each step compare the shifted bound $L_{j+i+1}$ with $d_iL_j$ for $d_i=2,4,6,12$. The scalar bound is at least the shifted one and strictly greater whenever $j+i+1$ is even. Adjacent bounds grow by less than three, so lower carries cannot upset equality. At $i=4$ the even orders are $18·3^h$ and odd ones at least $36·3^h$. This is E.

## 4. Disagreement can also reproduce

Let $W$ be any of the eight shortest witnesses. Appending one zero after $W$ preserves every order and puts every seed in C. Here is a finite certificate covering the infinite residual tail.

Maintain $v(r_{2h+1})≥u3^h$ and $v(r_{2h+2})≥v_*3^h$. Begin at E with $u=3d/2,v_*=3d$. At a digit, using the actual order $d$ from the local prefix table, set

$$
f=\min(u,2d),\quad o=\min(v_*,4d,3f),\quad e=\min(3u,6d,3o).
$$

For a zero replace $2d$ by $d$ and omit the $4d,6d$ terms. Use the new bounds $u'=\min(o,e)$ and $v_*'=e$. This follows by comparing the shifted and scalar contributions, then weakening to enforce $u'≤v_*'≤3u'$ and $u'≤3f$. These inequalities ensure that lower Witt carries satisfy the same bounds at every index. After $W$, $u>d$ at every point, so the next zero preserves $d$. After that zero $5u≥6d$ and $5v_*≥12d$, precisely the required C bounds. The 64 local checks for the eight witnesses, four seeds and two independent points are in bounds.py.

It follows that **after W001**, all four seeds are back in E with twice their post-witness profiles. The same holds for W002. The same safe continuation can now be applied to all four. At every complete block boundary 31 and 62 scale uniformly relative to their original profiles, whereas 35 and 58 keep their mismatch. Thus infinitely many longer counterexamples follow from each shortest one.

## 5. The address fractals

Take the 3-adic space of infinite low-to-high extension digits. Distance is $3^{-j}$ when the first $j$ digits agree and the next differs. We study paths whose finite block endpoints obey the scaling law. No Witt polynomial or finite order is being assigned to an infinite word.

From E the six pairs 01, 02, 11, 12, 21, 22 give six branches shrinking distances by $1/9$. All checkpoint factors are products of twos and threes. At depth $m$, exactly $\binom{m}{k}2^k4^{m-k}$ paths have common multiplier $2^k3^{m-k}$. In particular $6^m$ different histories produce only $m+1$ multipliers.

| Allowed blocks | 3-adic Hausdorff dimension |
|---|---:|
| 01, 02 | $\log 2/\log 9≈0.315465$ |
| 11, 12, 21, 22 | $\log 4/\log 9≈0.630930$ |
| All six | $\log 6/\log 9≈0.815465$ |

Allow any positive number of zeros before the single sign in a doubling block. The resulting prefix-free alphabet contains the four two-sign blocks and $0^kb$ for $k≥1$ and either sign $b$. A run of zeros preserves C and the final zero-sign pair returns to E. Its dimension $s$ is the unique positive solution of

$$
4·3^{-2s}+\frac{2·3^{-2s}}{1-3^{-s}}=1,\qquad s≈0.8977809463.
$$

For the upper bound, cover by all cylinders of a fixed number of blocks. Above the stated exponent the sum of their powered diameters tends to zero by the geometric series. For the lower bound truncate the allowed zero runs at a finite length. Give each retained block probability $3^{-s_m |b|}$ where $s_m$ solves the truncated sum. Prefix freeness and bounded block lengths give a ball mass bound by a fixed constant times radius to $s_m$. Thus the dimension is at least $s_m$, and these exponents increase to $s$. The same proof covers the finite alphabets.

Prepending W001 is a similarity of ratio $3^{-11}$, so the agreement construction has an equally large copy giving disagreement at all subsequent complete block boundaries. These are dimensions of specified families under the address metric. They are not estimates of the full sets of agreement or disagreement, and they are not dimensions in coefficient Hamming distance. The combinatorial dimensions are independent of the arithmetic proof. Their interpretation as scaling families uses the residual argument above.

## 6. Open questions

Do 31 and 62 ever separate in their common-factor record? Do 35 and 58? Can a digit-level rule predict the excess delays 18 and 6 before computing the response? Does the number of distinguishable decision states grow without bound? The current census answers none of these for arbitrary length.

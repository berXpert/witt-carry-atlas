# The Cantor sets inside the ternary Witt ratios

We can compute the Hausdorff dimension of the original two-block construction. Its largest gap contains four independently checked finite ratios and a third repeatable branch. The same phenomenon occurs in every gap. The full closure of all ternary Witt families could be larger.

## Which set has a fractal dimension?

Write $U(w)$ for the response of the last coordinate of $(1,w,0)+[t]$ in the ternary Witt vectors over $\mathbb F_3[t]$, with $t$ formal. Read an interior word from low to high coordinates. Use $d=\operatorname{ord}_t U(w)$ and $e=\operatorname{ord}_t(U(w0)-U(w))$. A trapped family is represented by its smaller member $p=\min(e/d,3d/e)$ when the word ends in a nonzero digit and $3/2<e/d<2$.

Let $F$ consist of all such smaller members attained by finite words. Every element is rational, so $F$ is countable and has Hausdorff dimension zero. Its closure $\overline F$ contains the uncountable sets below. Any irrational point of those sets is a limit that no finite word attains. We make no general claim that every rational limit is attained.

Define $I=[x,y]=[80/51,8/5]$. Both endpoints are attained. The earlier block calculation in third-order.md and the extended checks in blocks.py give the increasing maps
$$
T(p)=\frac{40}{27}+\frac p{18},\qquad S(p)=\frac43+\frac p6 .
$$
They send the endpoint seeds and the certified input words used here to new exact words. Write $K_2$ for the intersection of all stages, starting with $I$ and repeatedly taking the union of the T and S images. The images are separated, each infinite address gives a single point, and finite-interval endpoints are dense in $K_2$. Thus $K_2$ is a Cantor set and $K_2\subseteq\overline F$. The map $p\mapsto3/p$ has derivative magnitude bounded above and away from zero on $I$, so the dimensions also apply to the larger members. The stated gap lengths are on the smaller-member axis.

## Lengths and multiplicities

In coordinates $u=(p-x)/(y-x)$ the maps are $u/18$ and $(5+u)/6$. Equivalently, the first surviving intervals occupy the first 1 and the last 3 of 18 equal parts. The middle 14 parts form an open gap, with the two boundary points retained. In the original ratio coordinate,
$$
G=(T(y),S(x))=(212/135,244/153),\qquad |G|=56/2295.
$$
For every outer-to-inner address $h$ of length $n$ with $j$ letters T, the corresponding gap is $h(G)$ of length
$$
g_{n,j}=\frac{56}{2295}\frac1{18^j6^{n-j}}=\frac{56}{2295\cdot6^n3^j}.
$$
These are the gaps opened in round $n+1$. The $2^n$ gaps have $n+1$ different widths, each with multiplicity $\binom nj$. They have a factor of three between consecutive sizes in the same round. The distinct sizes cannot coincide across rounds either, since their powers of two determine $n$. The sum of the surviving lengths after $n$ rounds is $|I|(2/9)^n$, which tends to zero. The sum of all gap lengths is $|I|$.

| Round | Widths as fractions of the first gap, largest first | Multiplicities |
|---|---|---|
| 1 | 1 | 1 |
| 2 | 1/6, 1/18 | 1, 1 |
| 3 | 1/36, 1/108, 1/324 | 1, 2, 1 |
| 4 | 1/216, 1/648, 1/1944, 1/5832 | 1, 3, 3, 1 |

## A gap can contain many exact words

All four examples are strictly inside $G$. The independent integer recurrence in examples.cpp gives the two orders directly.

| Smaller member | Partner | Interior word | $d$ | $e$ |
|---|---|---|---:|---:|
| $162/103$ | $103/54$ | `121020211101` | 412 | 648 |
| $27/17$ | $17/9$ | `1020211101` | 136 | 216 |
| $62/39$ | $117/62$ | `10110011011` | 234 | 372 |
| $43/27$ | $81/43$ | `1210202201011` | 648 | 1032 |

The script geometry.py also verifies the incoming row conditions H from third-order.md for all four examples. This means that appending further blocks gives a corresponding exact point in every copy of the gap. For the address TS, for example, the geometrical image is $T(S(G))$. Append the S block first and the T block second to the word. The complete ternary strings are given in the CSV files.

## An additional branch inside every original gap

Take $A=$ `0101101`, $B=$ `011`, $C=$ `01010110101`. The previous two blocks are $T=ABC1$ and $S=C1$. Replace B in T with another A. The new block $R=AAC1$ acts by
$$
a(p)=\frac{18}{8+3p},\qquad
R(p)=S(a(a(p)))=\frac{123p+544}{72p+354}.
$$
Here the affine expression for S is used at the intermediate ratio, which is covered by the extra row checks below. The entire image
$$
R(I)=[232/147,1852/1173]\subset (212/135,244/153)
$$
lies strictly inside the first gap. Its normalized position is $[15/49,15/46]$. These two new endpoints are attainable. The solid interval in a finite-stage picture denotes a containing interval. Only the limiting set is guaranteed to be approximated by the associated words.

Let $K_3$ be the corresponding limit set for $T,R,S$. For any finite address $h$ made of T and S, the original gap $h(G)$ contains $h(R(K_3))$. This set has the same dimension as $K_3$, because a fixed finite composition is bi-Lipschitz on $I$. Its finite-word endpoints are dense in it. In particular, **each original gap contains infinitely many exact ratios and an uncountable set of limit points**. The four separate examples above also show that the new three-branch set does not exhaust $\overline F$. Both first-level gaps of $K_3$ already contain examples.

### Extension of the carry checks

The base proof, including notation for the rows, is in third-order.md. The arguments here rely on the indicated polynomial checks, not on a fit to a finite sample.

* Starting at $q\in I$ in row class H, the first A gives $a(q)\in[45/32,17/12]$, inside class L. The previous proof verifies this transition.
* The new check for A on L, with $q\in[126/90,128/90]$ and even-row lower factor $84/90$, gives $(16d+6e,36d)$ again. The second A gives $a(a(q))\in[72/49,576/391]$ when $q$ denotes the original input. This interval is contained in $[132/90,133/90]$. The normalized positive even-row lower factor after the second A is at least $24/(16+6(64/45))=45/46>88/90$. The odd rows have the required exact leading orders.
* With that stronger even-row bound the weighted check for C1 succeeds on $[132/90,133/90]$, giving $(216d,288d+36e)$ in terms of its own input. The outgoing conditions are H. For the outgoing row comparisons the weaker bound $84/90$ suffices. Thus arbitrary finite strings of T, R and S can be used on the certified seeds.
* In addition to the polynomial argument, checkAA.cpp verifies both successive A blocks directly at `1020211101`, giving $(84928,124992)$ before C1.

## Dimension calculation and proof

For $K_2$ the Hausdorff dimension $D$ is the unique positive root
$$
18^{-D}+6^{-D}=1,\qquad D=0.301930039882507\ldots
$$
The left side decreases from 2 to 0. The formula follows from separation and the cover and mass arguments below.

For $K_3$ the new branch is not a similarity. Its derivative is
$$
R'(p)=\frac{486}{(118+24p)^2}.
$$
Write $b_-=R'(y)$ and $b_+=R'(x)$. For each sign, solve $18^{-s}+6^{-s}+b_\pm^s=1$. The lower and upper roots are approximately 0.4044989808044 and 0.4048110338681. The file geometry.py uses exact integer comparisons to certify the slightly looser bounds
$$
0.40449<\dim_H K_3<0.40482.
$$
In particular $\dim_H\overline F>0.40449$. No upper bound below one is inferred for the full closure.

Here is a self-contained justification.

1. If the branch Lipschitz constants are $b_i$, a level-$n$ interval cover has sum of lengths to the power $s$ at most $|I|^s(\sum_i b_i^s)^n$. For any $s$ larger than the upper root this tends to zero, proving the upper bound.
2. For disjoint similarities of ratios $a_i$, set $\sum a_i^s=1$. Give each branch probability $a_i^s$ independently at each step. For a small length $\rho$, stop each address the first time its interval has length at most $\rho$. The stopped intervals are disjoint and have lengths between $(\min a_i)\rho$ and $\rho$. Any interval of length $\rho$ can meet at most $2+1/\min a_i$ of them, counting the two possible edge crossings. Each carries mass at most $(\rho/|I|)^s$. Consequently every sufficiently fine interval cover of the set has a sum of lengths to the power $s$ bounded below by a positive constant, since its masses must sum to at least one. This proves the matching lower bound for $K_2$.
3. For $K_3$ take $a_i$ to be the minimum derivative of each branch. Build a comparison set on a unit interval from disjoint similarities of ratios $a_i$, possible because their sum is below one. Map each point of $K_3$ to the comparison point with the same address. For two different addresses sharing a prefix, their separation in $K_3$ is at least the smallest first-level gap times the product of the $a_i$ along that prefix. Their image separation is at most that product. This gives a Lipschitz map onto the comparison set. A Lipschitz map cannot raise Hausdorff dimension by the cover definition, proving the lower bound.

## Reproduction and scope

The calculations are computer-assisted and have not been checked in a proof assistant. The enclosed previous note gives the original row argument. Keep assertions enabled. The two Python commands need only the Python 3.9+ standard library, using the saved traces. To regenerate the traces also use GNU C++17 and GMP.

~~~sh
python3 blocks.py > repeat.txt
diff -u checked.txt repeat.txt
python3 geometry.py
g++ -O3 -std=c++17 examples.cpp -lgmpxx -lgmp -o examples
./examples > other.txt
diff -u examples.txt other.txt
g++ -O3 -std=c++17 checkAA.cpp -lgmpxx -lgmp -o checkAA
./checkAA > both.txt
diff -u checkAA.txt both.txt
~~~

The commands in third-order.md regenerate verified.txt and seed17.txt. The extended blocks.py also prints additional checks. gaps.csv lists all 1,023 gaps opened in the first ten rounds, with an exact interior witness for each one. ratios.csv lists six seeds mapped by every address up to length five in the three-branch system, with repetitions kept. Treat words and fractions as text when importing into a spreadsheet.

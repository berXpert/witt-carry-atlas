# All zero patterns through sixteen positions

[Overview](README.md) · [Arithmetic](arithmetic.md) · [Reproduction](CHECKS.md) · [Graph](bands.py) · [Coefficient tests](bands_jets.py)

Starting at 35 after 000, the new graph accepts all $3^{16}$ words at depth 16. It also accepts arbitrary concatenations of runs of one to seventeen signs separated by at least four zeros, for **every** assignment of signs. The second statement is a finite closure calculation valid for indefinitely many runs. The first describes one finite level. Both transfer to arithmetic under the local hypotheses of this investigation.

This extends [the deep graph](deeper.md). We add a small interval of orders closed under certain sign and zero exits, and 84 guarded suffix tests on 78 distinct strings. All old proof choices stay in the graph.

## 1. Remembering an interval through a zero

Use the notation of [the local calculation](arithmetic.md). Suppose we are at T with nonzero label $a$. Take either a flag X, Xfast, Xi or Xm, or an order $7/3\le t\le 5/2$ with the h test. Write $b=-a$. The word $0abbb0$ gives a state called BandG in the program.

Indeed $0a$ gives $g=-1$ and
$$
                19/6\le\kappa\le13/4 .
$$
Below half use $\kappa=2+t/2$, and at half use the nonvanishing h test. In an X state the slot-two discrepancy forces $\kappa=13/4$. The next pair $bb$ gives label $b$ and discrepancy of order $5+\kappa$ in the R units, strictly below 9. The following $b$ is a tie and the zero leaves
$$
             e=(5+\kappa)/3\in[49/18,11/4].
$$
This is a G state. In particular $e<3$ and $e>27/11$. A further zero gives below by [the entry estimates](jet-tests.md).

A sign from this G enters the interior state BandI. Every additional sign alternates the ratio $q$ between
$$
 \frac{9}{2e}\in[18/11,81/49]\quad\text{and}\quad
 \frac{2e}{3}\in[49/27,11/6].
$$
Both exceed $3/2$, and neither equals $5/3$. Two zeros give contact in either case. For the larger ratio, $0c$ gives fresh at $t=e$ and $0cc0$ gives BandG again. For the smaller ratio, $0c$ gives T with label $c$ and
$$
             v=\frac{27}{4e}\in[27/11,243/98]
                          \subset(22/9,67/27).
$$
These are the I exits of [§4](arithmetic.md).

### The order after any number of pairs

Call this last T state Band. Start with label $c$ and coefficient $\delta=0$ at order $7/3$. In the notation of [the two-series proof](coupled.md), take $Y=X$, $H=E$ and $\alpha=v-2$. Then $r_2<\alpha<r_3$, where $r_i=(1-3^{-i})/2$. Below relative order $1/2$ the two sequences now have orders
$$
               r_i,\qquad r_i+\alpha/3^i .
$$
The same linear update applies since all quadratic errors lie at or beyond the endpoint. The sequences are disjoint. Indeed equality would give $\alpha=r_j$ for some positive integer $j$. The bottom row has constant component $(0,1)$, so the term of order $\alpha$ persists. Only $r_1$ and $r_2$ can precede it there. A pair $ij$ changes the label $\beta$ and coefficient by
$$
       u=\beta-i,\qquad \delta'=\delta+u(i-ju^2)
                        \quad\text{in }\mathbb F_3 .
$$
This is the coefficient of the first shift in the bottom row. The first coordinate divided by the reference is $1+O(1/3)$, which preserves that coefficient. Thus at nonzero $\delta$ use seven with that coefficient. At $\delta=0$ the order is either $22/9$ or $v$, and the ordinary inter exits apply. We use unmarked inter on the tie-and-zero branch because $v$ can equal $27/11$. The generator keeps the stronger update for sign pairs and uses exactly the existing zero exits of these two labels.

## 2. Completing the three gaps at length sixteen

Use [the oriented Z expansions](jet-tests.md) and [the direct and square tests](transverse.md). Let $d$ be the resulting first order in thirds of $z$ and $E=J-\beta X^2$. For each suffix after sign 1, [the finite list](bands_jets.py) supplies its budget and one polynomial. E means the discrepancy with comparison order $5d/2$. M means $E^2+X^5$ with comparison order $5d$, after the check that $E$ has order at least $5d/2$. Each winning monomial is strictly between the comparison order and that order plus $d/6$. All these starts have the strong spreads after two pairs. Both tests give D phase 2 and E also gives early. Reflection handles the initial sign 2. The base transitions must validate all intervening stops in both orientations before a new block is emitted.

Here $h$ means excess in thirds over the nominal order of the distinguished variable. The labels in the first column name the lists in the program.

| List | Suffixes | Input and guard | E comparisons | M comparisons |
|---|---:|---|---:|---:|
| finite | 24 | Weak expansion, excess over 5 in $(0,2)$, also $(2,5)$ on 18 suffixes | 34 | 8 |
| outer | 6 | Strong expansion, excess over 6 in $[0,3)$ | 2 | 4 |
| contact | 2 | Strong expansion, excess over 7 in $(0,3)$ | 2 | 0 |
| tall | 52 | Prepared tall input, no distinguished variable | 28 | 24 |

* For finite and below, $5<\operatorname{ord}\delta<20/3$ and $\operatorname{ord}\delta\ne17/3$. The six words with positions 3 through 6 of the suffix equal to 1212 get **only** the first interval. They are used after G at $e=5/2$ followed by zero, giving $h=3(2+9/e-5)=9/5$. Outer uses the closed lower endpoint separately.
* The contact tests are used only after positive-speed I at half followed by two zeros. Here $q=9/5$ and the contact has order $3q<6$. With $C_\sigma=Y^5+(1+\sigma Y)I$ the two-zero calculation gives $u-z^5=-Y^2C_\sigma+O_Y(8)$ in the sign orientation. The leading order is $2+3q=37/5<8$, so $h=3(2+3q-7)=6/5$.
* Tall uses the prepared entry after 000 or a proven return to that state. For the pair 22 at the first step, use the extra degree-12 even term from [the prepared calculation](transverse.md). For indices $i\ge5$ use $U_i=X+z^3+O_z(10/3)$ and $V_i=J+O_z(6)$ as in [the deep tests](deeper.md).

For the tall tests only, [pair_jets.py](pair_jets.py) may bound a product of two unknown remainders by a fresh remainder. Split each factor as $u+r$ with $u$ containing only known powers and the distinguished variable. Multiply $(u+r)(v+t)$ as $u(v+t)+rv$ plus an independent error of order at least $\operatorname{ord}_{\rm lower}r+\operatorname{ord}_{\rm lower}t$. This loses possible cancellations and keeps a valid lower bound. No other product is discarded by this optimization. The affine comparison first selects a possible winner immediately to the right of the lower endpoint and checks it against every term, including all such errors.

## 3. What the graph certifies

Use the [same subset and counting argument](continuation.md). The input has 11,821 block labels, 172,805 trie vertices and 512,947 nonempty digit subsets. Minimization gives 5,346 digit states. Simultaneous sign choices give 32,694 live subsets and 4,047 minimized mask states. The integer row ratios give the following enclosures.

| Count | Lower growth | Strict upper growth | Strict lower exponent |
|---|---:|---:|---:|
| Ternary histories | 2.99988410763288 | 2.99988410763289 | 0.99996483606 |
| Ternary histories in full masks | 2.98700921678490 | 2.98700921678491 | 0.99604986777 |
| Full masks, base two | 1.99936558098012 | 1.99936558098013 | 0.99954229081 |

The largest sign runs certified by closure for gaps of at least 1, 2, 3, 4 and 5 zeros are respectively 1, 11, 15, 17 and 17. These are limits of this test. Even with at most two consecutive signs, a single separating zero does not suffice for general closure in this graph. A breadth-first search of digit state and current run length gives 101010110011012011021 as a shortest omitted word in that restricted family. This identifies an unresolved rule at length 21, without inferring a failed order test. The graph still has 14 missing digit transitions. Its own strict growth ceiling is below 3. A strict upper bound for arithmetic survival does not follow.

At length 16 the three omissions in [the deep graph](deeper.md) disappear. At length 17, 131,064 of 131,072 masks are full, covering 129,004,995 words. Including the other masks gives 129,139,795 of $3^{17}=129,140,163$. The smallest fraction is $127/128$. These are all eight incomplete masks. Here s denotes one free sign.

| Mask | Omitted assignments |
|---|---:|
| `s00ssssssssssssss` | 104 |
| `s0ss000ssssssssss` | 8 |
| `s0ss0sss0ss0ss0ss` | 32 |
| `ss0s0ss0s0ssss0ss` | 32 |
| `ss0ss00ssssssssss` | 80 |
| `sss00ssssssssssss` | 48 |
| `sss0ss0s0ss0ss0ss` | 16 |
| `ssss0s0ssssssssss` | 48 |

The construction proves no arithmetic failure among these 368 words. The uniform and typical-mask bounds in [the overview](README.md) still use the preceding deep graph, whose five-zero reset and context inequalities were checked separately.

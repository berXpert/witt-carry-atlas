# How long can the 17/9 cancellation last?

[Follow-up on Frobenius structure and the eight exceptional entrances](frobenius-entrances.md)

[Signed collision](signed-cancellation.md) · [Source search](ratio_sources.cpp) · [Coefficient tests](ratio_seventeen.py) · [Entry data](ratio_seventeen.csv)

**[Lean 08.7](../lean/STATUS.md#milestone-087-results).** Isolation, both pair windows, the cleared numerator law, the graph diameter and the finite tests used by this search are verified. The general fractional-series discussion, entrance search and individual word checks remain separate. The inequality is still open for unrestricted words. The results here concern safe words, and distinguish the finite entrance search from the argument for arbitrarily many subsequent units.

For a unit-ending word with $k=d$, $9e=17k$, write $a=A(w), h=B(w)$ and define

$$
 R=h^9-a^{17},\qquad \lambda=\frac{o(R)-17k}{k}.
$$

The question is $\lambda<1$. It is immediate for opposite signs, where $\lambda=0$. For equal signs the following conclusions emerge.

* **Isolation.** For every safe input with $\lambda\ge4/9$, every positive even-length nonzero extension has $\lambda'<4/9$. In particular two failures of the proposed inequality cannot occur on the same uninterrupted run at positions of ratio $17/9$.
* **Finite test with an infinite conclusion.** For 4,160 distinct entries from the source search below, every continuation by any number of unit pairs, including none, satisfies
  $$\boxed{\lambda<\frac49,\quad\text{equivalently}\quad 9o(R)<157k.}$$
  The input checks are computations. Lean proves propagation under the explicit input hypotheses. The source cutoff is length 15 and **first order at most 816**, both applied before the last zero. There is no length cutoff on the subsequent run.
* **Connection to the earlier question.** Under the [signed reduction](signed-cancellation.md) this implies $\rho=4+\lambda/2<38/9$ for the constructed $5/3$ crossings. It also puts every one of these inputs below the strict $14/27$ threshold for the six-digit halving return. After one such return $\lambda<2/9<7/27$, where arbitrary further unit pairs preserve it exactly.

## A computed example

Appending three copies of `11` brings three low coefficients to zero. The surviving excess is larger than any observed at the initial entries. These rows were computed directly from genuine integer Witt ghosts and polynomial powers with leading monomials removed.

| Word | $k$ | $o(R)-17k$ | $\lambda$ | State $(p,q,s)$ modulo 3 |
|---|---:|---:|---:|---|
| `101020101222011` | 864 | 288 | $1/3$ | $(0,0,2)$ |
| `10102010122201111` | 2,592 | 672 | $7/27$ | $(2,0,0)$ |
| `1010201012220111111` | 7,776 | 2,016 | $7/27$ | $(1,1,0)$ |
| `101020101222011111111` | 23,328 | 8,748 | $3/8$ | $(0,0,0)$ |

Two further words, `102010202111022121212` and `201020101222011111111`, reach $31/81$ at the same depth with excess 8,928 and coefficient $-1$. These hit the exact endpoint of the three-coefficient test. No extremality is claimed.

## 1. The pair calculation

Use weights in units of $k/9$, so $a,h$ have weights 9 and 17. For a new pair of units $i,c$ put $a'=A(wic),h'=B(wic)$. Depth triples and signs are preserved by the [band step](../lean/WittCarryAtlas/Ternary/TrapRuns.lean). Using $O_j$ for weight at least j in the **old** units gives

$$
\begin{aligned}
 a'&=a^3-ch^2-ic\,ha^2+(i-c)a^4+O_{81/2},\\
 h'&=h^3-i a^6+O_{68}.
\end{aligned} \tag{1}
$$

Indeed $A(wi)=h-ia^2$ and $B(wi)=a^3+i a^4+O_{81/2}$ by the [unit formula](../lean/WittCarryAtlas/Ternary/UnitResponse.lean) and [07 comparisons](tie-spectrum.md). At wi the orders are 17 and 27 in these units, so $C(wi)$ agrees with $A(wi)^3$ below $153/2$. The next fourth power starts at 68. This justifies both remainders without a hypothesis on R.

## 2. A finite model that can never lose every term

Take the unique $T$ with $T^{17}=h$ and order $k/9$. The unit coefficients are determined recursively because 17 is a unit modulo 3. Use cube roots of T by dividing exponents when needed. Then

$$
 a=T^9(1+U),\quad o_T(U)=9\lambda,\qquad
 \psi=\frac{R}{h^9}=1-(1+U)^{17}=U+O(U^2).
$$

Here $o_T$ is X-order divided by $o_X(T)$. A *triadic* weight is in $\mathbb Z[1/3]$. The test uses only finite sums, with no assumption that every U has a series in T.

**Sufficient test.** Suppose there is a finite sum P of positive triadic powers of T of weights below 4 such that one of the following holds.

1. The first error $U-P$ has weight $\delta<4$ which is not triadic.
2. $U-P$ has weight at least 4 and $P\ne0$.

Then the initial word and **every** continuation by pairs have $\lambda<4/9$. Case 1 even gives $\lambda_n\le\delta/9$. In case 2 with $P=0$ the conclusion holds for every positive number of pairs, proving isolation.

### Proof of the error estimate

Start a polynomial model at $\bar a=T^9(1+P),\ \bar h=T^{17}$ and iterate (1) with its errors discarded. Use the same digits throughout. Both model orders triple each step. For step n divide the original T weights by $3^n$, so the current orders are always 9 and 17.

In case 1 the error in a has relative weight exactly $\delta$ and the error in h has relative weight at least $\delta+1$. These statements propagate. In the first equation the cube transports the first error at relative weight $3\delta$. The other possible error weights in old units are bounded below by
$$
 7+(\delta+1),\quad 8+\delta,\quad 9+\delta,\quad 81/2-27.
$$
All exceed $3\delta$ for $\delta<4$. In the second equation the error bounds are $3(\delta+1),3+3\delta,68-51$, using $a^6=(a^2)^3$. Divide by 3 for the next step. In case 2 the same argument gives weak lower bounds 4 and 5, respectively, even if the errors tie.

At step n the model discrepancy $\bar h^9-\bar a^{17}$ is a finite polynomial in $T^{1/3^j}$ for some j. Its relative weights are triadic. In case 1 the discrepancy error has exact relative weight $\delta$, by the nonzero linear coefficient 17 and the ninth power in h. A model term at this weight is impossible. Any lower model term already proves the bound. This proves case 1. In case 2 we still have to show a model term strictly below relative weight 4.

### Proof that a model term survives

Use the fixed variable $S=T^{1/3^j}$ with j minimal so the initial model consists of integer powers of S. Track the first exponent **not divisible by three** in $\bar a$. All comparisons of exponents in this paragraph refer to S. At any stage where the initial exponents of both coordinates are divisible by three and $\bar h$ is a cube, let v be the relative weight of that first term in $\bar a$.

In the first line of (1) the cube and the pure $\bar h^2$ term have only multiples of three. The first exponent outside those multiples in $\bar a^2$ comes from twice its leading term times the tracked term, so it survives. In $\bar h\bar a^2$ its relative weight is $8+v$. The fourth power cannot contribute before $9+v$. The new $\bar h$ is again a cube. Hence

$$
 \boxed{v'=\frac{8+v}{3},\qquad 4-v'=\frac{4-v}{3}.}
$$

The first such term in $\bar a^{17}$ survives for the same reason, since $17\ne0$ in the field. The ninth power of $\bar h$ cannot cancel it. Thus the discrepancy has a term at or before this relative weight.

If $j>0$, minimality supplies a tracked term of weight below 4 at the start. If $j=0$, the initial $\bar h=T^{17}$ need not be a cube. After the first pair, $-cT^{34}$ is the first term in $\bar a'$ whose exponent is not divisible by three. The other noncube candidates start at 35 and 36, and $\bar h'$ is a cube. This starts the induction at $v_1=7/3$, including when $P=0$. In particular for $P=0$ and $n\ge1$,

$$
 \lambda_n\le\frac{4-5/3^n}{9}.
$$

For a nonzero P the initial discrepancy already has relative weight below 4. This finishes the proof.

**One general consequence.** If $3\nmid k/9$, all positive pair continuations satisfy the bound. In the test subtract the finitely many integral powers $T,T^2,T^3$ as long as they match the next weight. Every remaining weight below 4 has denominator dividing $k/9$ and is therefore nontriadic unless integral. The initial word itself still requires a check if $U=O_4$.

## 3. Why 27 states help, and why they do not suffice

If $\lambda<7/27$, (1) gives $R'=R^3$ up to relative weight 7 in the old units and hence $\lambda'=\lambda$. Otherwise use Laurent series
$$
 Z=\psi^3,\qquad V=h^2/a^3,\qquad W=h/a,\qquad L=a .
$$
The last three have weights 7, 8 and 9. Select $p,q,s$ by successively removing the coefficient at these weights in $Z-pV-qW-sL$. The script clears denominators by multiplying by $a^3h^{27}$. This gives the numerator
$$
 N=a^3R^3-p h^{29}-q h^{28}a^2-s h^{27}a^4 .
$$
The leading weight of the common denominator is 486. Matching at the three specified positions makes sense even when other terms intervene.

Direct expansion of (1), below weight 31 in old units, gives
$$
\begin{aligned}
 Z'&=Z^3-cV^3-icW^3+(i-c)L^3+O_{31},\\
 V'&=V^3+iW^3+L^3+O_{31},\\
 W'&=W^3-iL^3+O_{31},\qquad L'=L^3+O_{31}.
\end{aligned}
$$
For example the relative perturbation of $a^3$ is $-cV-icW+(i-c)L+O_{27/2}$. The coefficient $-17=1$ in the field gives the first line after cubing. The second line uses $(h^3-ia^6)^2/a^9$. In the third line the denominator correction can occur at weight $24+7=31$.

The unique transformed coefficients are
$$
 \boxed{(p',q',s')=(p-c,\ q-ip,\ s+i+p+iq).}
$$
Subtracting with these coefficients leaves the cube of the old residual below 31. The new denominator differs from the cube of the old denominator at relative weight at least 21 and the cubed residual has weight at least 21. Thus even the normalized **numerator** agrees with its previous cube below relative weight 31 after removing the leading monomials.

All four maps are permutations on the 27 triples. A breadth-first check gives diameter four. In particular all three coefficients can become zero. A residual below relative weight $31/3$ in the original units gives a bound on every future $\lambda$ strictly below $31/81$. This resolves 4,104 entries. At the other 56 entries we use section 2.

### The longer test without extracting roots

All 416 inputs reaching the three-coefficient test in the search have $q=0$. For these use
$$
 P=pT^{7/3}+sT^3.
$$
Below weight 4, $U$ and $\psi$ agree since $2(7/3)>4$. Cubing the comparison requires precision below 12. There $T^7=V+O_{14}$ and $T^9=a(1-\psi)+O_{9+14/3}$. Thus the exact test through this strict window is to look for the first term of
$$
 \boxed{a^3R^3-p h^{29}-s h^{18}a^{21}}
$$
after removing degree $54k$. The last term differs from the short test. A surviving term at relative degree j supplies $\delta/9=j/(3k)$. If the comparison vanishes throughout, check that p or s is nonzero. The test requires only integer polynomial powers and trit coefficients. The other 3,744 inputs already have $\lambda<7/27$.

### Integer polynomial formulation verified in Lean

Here write $K=k/9$ for the integral unit of weight. The [parameter](../lean/WittCarryAtlas/Ternary/FineParameter17.lean) is a polynomial t of order K approximating $h^8/a^{15}$ via Bézout division. In the high branch $o(R^3)\ge466K$, we have $a^3=t^{27}$ below $34K$ and $h=t^{17}$ below $22K$. Consequently, below $498K$,
$$a^3R^3-p h^{29}-s h^{18}a^{21}=t^{459}(a^3-t^{27}-p t^{34}-s t^{36}).$$
The cubed model has second coordinate $t^{51}$. A first error at $486K+j$ with $0<j<12K$ and $K\nmid 3^n j$ for all n gives $\lambda_n\le j/(27K)$ by [fine_error](../lean/WittCarryAtlas/Ternary/FineTest17.lean). If the numerator vanishes below $498K$, [fine_complete](../lean/WittCarryAtlas/Ternary/FineTest17.lean) works at all positive pair lengths and also at length zero when p or s is nonzero. The zero polynomial is permitted in the latter lower bound.

### Certificate architecture

A future kernel check can share prefix calculations among siblings. First certify safety, both orders and signed coefficients at the source. For the 3,744 low cases one early residual coefficient and the preceding zeros suffice for the exact pair law. The short numerator test covers another 360 cases. For the remaining 56, certify the long numerator, with 48 nontriadic survivors and eight exhausted windows. At each of the latter eight, $K=192$ and the only additional inputs are the two lower bounds and a nonzero model parameter. Truncate after removing leading powers. The long test needs only $12K$ relative coefficients of each coordinate, irrespective of subsequent run length. A practical generator could supply packed multiplication witnesses with separate kernel checks of convolution, ghost divisions and the safety path. The current CSV alone does not certify those hypotheses.

## 4. Where the initial words come from

Strip pairs off the end of the final nonzero run, leaving one or two units. By the [trapped transitions](../lean/WittCarryAtlas/Ternary/TrapRuns.lean) the ratio alternates between $17/9$ and $27/17$ and two units restore both signs. A strict band child of a unit-ending parent requires a strict band parent. A word made of units alone cannot enter since its first digit gives a tie. The same reversal as in the [short entry proof](entry-sources.md#1-exact-source-classification) therefore reaches a final zero followed by the first trapped unit.

Write v for the word before this zero, $(m,n)=(d(v),e(v))$, $x=A(v), y=B(v), z=x+y$ and $\beta=\operatorname{lc}y$. The safe zero-to-unit scale equations force v to end in a unit, the zero to preserve m and the first trapped child to have orders $(2m,3n)$ and signs $(-b,\beta)$. Indeed if $D=d(v0)$, the strict band requires $3D<3n<4D$ by the low-source lemma, so $D=m$. A preceding zero would have $e(v)>2m$. The equal-sign choices are therefore exactly

| Source ratio | Entry | Depth k | Choices |
|---|---|---:|---:|
| $34/27$ | $v0b$, $b=-\beta$ | $2m$ | 1 |
| $18/17$ | $v0bc$, $b=-\beta$ | $3n$ | 2 |

For the first row the entry windows give $a=-bz^2+O(X^{3m})$ and $h=y^3+bz^4+O(X^{5m})$. For the second we need
$$
 a=y^3+(b-c)z^4+O(X^{9n/2}),\qquad
 h=-bz^6+O(X^{8m}).
$$
The stronger hypothesis $10m\le9n$ of the earlier five-m window fails at $18/17$. Instead use the [shift to C](scale-nine.md#1-two-reusable-coefficient-comparisons) below $9n/2<5m$ and the unit formula at $v0$ to get $B(v0b)=y^3+bz^4+O(X^{9n/2})$. Since $o(B(v0))=3m$, subtracting $c A(v0b)^2$ gives the claim. The cube comparison at $v0b$ supplies the second response. These precisions suffice for the short test. The longer test for all 416 high entries recomputes the actual rows at the entry directly.

### Search coverage

For a safe source v of either target ratio, if the preceding word ends in a unit it must be a cancelling tie, since the child ratio is strictly below $3/2$. At tie depth D, $n=3D$ and the target m is $17D/6$ or $81D/34$. A second possible history is $v=r0i$ with a first-zero rise. Then $n=3e(r)<3d(r0)$ forces $d(r)=e(r)=D$ and $m=2d(r0)$. These are the two screens in the C++ search. The search includes leading zeros. Each ancestor of the relevant stem of depth D has run weight at most $D\le34\cdot816/81$, by monotonicity of weight and [05.3](../lean/WittCarryAtlas/Ternary/RunLaw.lean). This permits pruning even when the actual first order can decrease. Both target m and the relevant D are within the integer-ghost cutoff.

| Search | Sources | Equal-sign entries |
|---|---:|---:|
| $18/17$ | 2,068 | 4,136 |
| $34/27$ | 24 | 24 |
| Total | 2,092 | 4,160 |

All sources in this run came from the tie screen. The extra rise screen gave zero. Direct ghost rows confirmed the source orders and 3,716 distinct earlier unit-to-zero edges passed the safety test. In all, 4,152 entries have a first nontriadic error below weight 4, with largest observed $\delta/9=7/16$. For eight entries the long comparison vanishes below 4 and P is nonzero. For example `10201020101222011` has $P=-T^3$ and its sibling ending in `12` has $P=-T^{7/3}-T^3$. These eight use the exponent argument in section 2.

### Reproduction

~~~sh
g++ -O3 -std=c++17 -fopenmp exploration/ratio_sources.cpp -lgmp -o /tmp/ratio-sources
g++ -O3 -std=c++17 exploration/fast_suffix.cpp -lgmp -o /tmp/ratio-ghost
OMP_NUM_THREADS=6 /tmp/ratio-sources 15 816 | LC_ALL=C sort > /tmp/ratio-sources.txt
python3 exploration/ratio_seventeen.py /tmp/ratio-sources.txt /tmp/ratio-ghost \
  --jobs 7 --csv /tmp/ratio-seventeen.csv
cmp /tmp/ratio-seventeen.csv exploration/ratio_seventeen.csv
python3 exploration/ratio_models.py /tmp/ratio-ghost
~~~

OpenMP is optional. The search was run in two passes for the unit-tie and rise histories. The combined version above includes both. Use a third argument `rise` to isolate the latter. The sorted source file has SHA-256 `5179ccdf6fa2a28e3546cbd5c41d04d5f179bc7095583ab7ef7663d9ce3c4165`.

The original exporter at 72e3999 computed the fine bound and omitted it from every data row. The corrected eight-column CSV retains all seven original fields unchanged. The [model check](ratio_models.py) also verifies the eight exhausted cases by direct quotient construction, independently of the numerator computation, using the same ghost engine.

The Python checks include 152 direct pair edges selected across different state and residual classes. They compare the full short numerator window on the high inputs. Blank state fields indicate the low case. Blank `coarse` fields mean the first window ran out. Blank `fine` fields mean the nonzero finite model argument applies, with no first error below 4. The bounds in the two columns need not be attained.

## Remaining question

For an arbitrary safe equal-sign entrance, can successive subtraction of triadic terms continue indefinitely at weights below 4? The finite test does not preclude this. Nor does it rule out an entrance that already satisfies $U=O_4$ with no earlier term. The latter can affect only the initial word along that run. An unrestricted theorem would also need to handle any paths outside the safe-word hypotheses.

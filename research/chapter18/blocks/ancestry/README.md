# Ancestry of the twelve Chapter 18 matches

[Block rigidity](../README.md) · [Replay instructions](../README.md#replay) · [Audit](audit.txt) · [Frozen predictions](predicted.txt)

27 December 2026 · Starting point at cycle 13. The [block study](../README.md) extends the census through level 14.

The twelve matches split into three groups of four. Two different seven-digit states explain the eight words with no adjacent deletion. All three groups give the same leading graph comparison. The four with a deletion differ from the cubed earlier comparison first at 1455. The other eight differ at 1431.

**A repeatable construction.** For the silent unit words specified in Section 5, inserting `2211` immediately before that suffix preserves the graph through the record offset after scaling by nine. The first difference is forced at a later offset. This gives infinite families attaining the observed ratio. It leaves the global upper bound open.

The derivation below uses the Chapter 18 unit windows and transfer as research results. The new finite algebra has a 486-case certificate. No Lean verification of this argument is claimed.

## 1. Reproduction and chronology

The starting point was [the cycle 13 roadmap](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/ROADMAP.md#resume-here--cycle-14) and [the contact derivation](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact13/README.md) at `baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75`. I used the pinned [graph](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact13/graph.txt) and the silent lists at [eight](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact12/expected.txt) and [nine](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact13/expected.txt). The original computations were run separately before integration.

A forward calculation regenerated every raw linear/cube pair in all 30 graph rows. Its text agrees byte for byte with the pinned graph. Each of the twelve 19-digit words has a length-17 prefix whose comparison already fails at **−729** relative to its own sparse boundary. The test of all 216 adjacent deletions gave four hits.

| Word | Deleted | Earlier record |
|---|---|---|
| `1222112221221212111` | initial 12 | `22112221221212111` |
| `1222212221221212111` | initial 12 | `22212221221212111` |
| `2111121112112121222` | initial 21 | `11121112112121222` |
| `2111221112112121222` | initial 21 | `11221112112121222` |

I froze a qualitative forecast, then a 48-word forecast using only nine-digit response data and the suffix calculation. Both precede my level-ten scan and first reading of the later results. The hashes document what was frozen locally. They do not establish priority over the repository. After the freeze I compared against [cycle 14](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter18/contact14/README.md) and [cycle 15](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter18/contact15/README.md). Cycle 14 already reports the two mismatch offsets and the reason for the repeated response to digit 11. Cycle 15 identifies the block `2211` and proves sparse silence for its families. The six-pair projection here gives a short-prefix explanation and a proof past the sparse boundary.

## 2. Three ways to reach the same contact

In this section exchange 1 and 2, when needed, to name each word with last digit 2. Set

$$
S=\mathtt{112112121222}=(11)(21)(12)(12)(12)(22).
$$

Each row below represents both choices of `k` in {1,2} and both orientations. The state columns are the two sparse lists of the named prefix, beginning with the leading trit. The last two vector columns give contributions to the **normalized graph** at offsets $(27n,45n,51n)$ with $n=3^{(|p|-1)/2}$. Their sum is computed in $\mathbb F_3$. Section 4 derives both contributions from the prefix.

| Level | Prefix p before S | A slots | B slots | Inherited I | Correction D | First mismatch vs cubed eight |
|---|---|---|---|---|---|---|
| 8 | `11k21` | 222 | 110 | 210 | 121 | — |
| 9 | `11k1211` | 2001 | 1220 | 212 | 122 | 1431 |
| 9 | `1222k21` | 2010 | 1200 | 220 | 111 | 1431 |
| 9 | `2111k21` | 1210 | 1200 | 220 | 111 | 1455 |

Every sum is **001**. The eight nondeletable cases are the first two level-nine rows. In the first, both contributions at the deciding offset are 2, so their sum is 1. In the second, the inherited contribution there is zero and the correction alone supplies 1. This second group even shares its three-entry decomposition with the deletion group. Their later terms separate them. The displayed I and D are different from the two raw summands in the original graph table. Both orientations were computed on their actual responses.

With coefficients divided by $\epsilon$, the entire nonzero part from offset zero to just below $54n$ is as follows. A pair $(r,c)$ means coefficient $c$ at offset $r$.

| Prefix | Nonzero terms |
|---|---|
| `11k21` | (459,1), (485,2) |
| `11k1211` | (1377,1), (1431,2), (1455,2), (1457,1) |
| `1222k21` | (1377,1), (1431,2), (1449,2), (1455,1) |
| `2111k21` | (1377,1), (1455,1) |

Cubing the earlier series gives (1377,1), (1455,2) in this window. Thus even the four successful deletions fail to inherit the full comparison. The first mismatch is independent of which of the four earlier records is used. The earlier leading power after tripling is $1377=17\cdot81$. Once its coefficient is fixed, an invertible substitution over $\mathbb F_3$ has linear term 1 and cannot change that power below 1458. The mismatch persists for the shifted series under this substitution convention, with no additional unit multiplier.

## 3. Why 243 and 405 agree

Write the main tail as $(1i)(21)(1j)(12)(12)(22)$ where $i,j=\pm1$. At both variable pairs the entering second trit is 1 and the updated trit $z$ is zero. Thus changing the second digit leaves **every sparse slot** unchanged. Its only effect in the projection below is a square. At the two variable positions the aligned weights give respectively $+i\,q(V)$ and $-j\,q(V)$, where

$$
V_h=B_h+a x A_h,\qquad q(V)=(V_1^2,-V_1V_2,-V_1V_3,\ldots).
$$

The two indices come from the sum of two first tail degrees, then the sum of the first and second. For example at scale 81 these are $54+54=108$ and $54+72=126$. Subtracting 81 and multiplying by 9 gives 243 and 405. The two cross products have multiplier $2=-1$.

| Cases | First three entries of $q$ at i | First three entries of $q$ at j |
|---|---|---|
| Eight, main sixteen | 110 | 111 |
| Eight, exceptional two | fixed | 110 |
| Nine, `11k1211` | 122 | 120 |
| Nine, `1222k21` or `2111k21` | 120 | 121 |

For the main sixteen at level eight, the first two V slots are $(2,1)$ at i and $(1,2)$ at j. Both squares begin $(1,1)$. The digit-independent part of the three readings is $(1,1,0)$, obtained from the prefix and fixed steps in Section 4. Thus

$$
(C_{243},C_{405},C_{459})=(1+i-j,1+i-j,-j).
$$

For the two exceptional words `12211` followed by $(21)(11)(1j)(12)(12)(22)$, the inherited part is zero in the window. The fixed contribution at these three positions is also zero, giving $(-j,-j,0)$. These words cannot survive. For the main family $i=1,j=2$ is the unique zero of $1+i-j$ among unit choices.

At nine the first two V slots have equal signs. On the 48 main-family candidates, the first two readings are $(1+i-j,\,2(1+i-j))$. They vanish together. Their nonzero values are opposite. For example `1111211112111121222` has $(1,2)$ at 729 and 1215. The eight additional near misses outside this family are retained in the data. No claim about all other suffixes is needed.

## 4. Projection from six pairs earlier

### Coordinates and precision

At any entering scale $m=3^j$, $j\ge2$, strip $t^{2m},t^{4m}$ from the two responses to obtain $A=x+P$, $B=\beta+Q$. Here $x^2=1$ and both tails start at $2m/3$ or later. The slots $A_h,B_h$ for $h\ge1$ are the coefficients at $m-m/3^h$, extended by zero. Write $p=t^{-m}P$, $q=t^{-m}Q$ for the centered Laurent tails, and $T f(t)=f(t^3)$. The prefix letter p used for words can be distinguished by context.

At final scale $M=729n=3D_{\rm ch}$, put $s=\operatorname{lc} B_{\rm original}$ at order $4M$, $\epsilon=sx$. For a tie the comparison in centered coordinates is

$$
C=t^{-M}+\big(-x+sT,\ s+xT\big)\binom{p}{q}.
$$

It agrees with $\epsilon H/t^{15M}$ below offset $M/3$ by [contact13](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact13/README.md), including negative offsets. In particular $C_r=L_r/\epsilon$ for $r\ge0$ in that window. Silence means the negative part vanishes. The post-transfer residual trit is $-C_r$ at the first difference. The displayed analysis uses only $r<54n$, strictly inside that precision.

### One pair and its errors

For digits $a,b$, put $z=\beta-a$, $V=Q+axP$ and $Y=z+V-aP^2$. The [two-unit windows](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/realize/README.md#two-unit-steps) give stripped outputs modulo $t^{6m}$

$$
A'=A^3+t^{2m}(aA^4-bY^2)+t^{4m}A^5,\qquad
B'=Y^3+bt^{4m}Y^4.
$$

Subtract their leading trits $x,z$ and center at $3m$. The resulting column is

$$
\binom{p'}{q'}=
M_{a,b,z}\binom p q+
\binom{(a-bz^2)t^{-m}}0+\binom{E_A}{E_B},\quad
M_{a,b,z}=\begin{pmatrix}T+ax(1+bz)&bz\\axT&T\end{pmatrix}.
$$

The needed errors have different cutoffs,

$$
E_A=t^{-m}(-abzP^2-bV^2)+O(t^{2m/3}),\quad
E_B=-aT(t^{-m}P^2)+bt^m z(z+V)+O(t^{2m}).
$$

Indeed, $A^4$ agrees with $1+xP$ below $2m$ and the discarded triple products in $Y^2$ start at $2m$. In the fourth power of Y only $z(z+V)$ is needed below $m$. In the cube of Y the square correction must be retained. These estimates hold when $z=0$.

Put $\alpha_h=2/3-3^{-h}$ for $h\ge1$. Below $2m/3$ the centered square uses only the slot pairs $(1,h)$ since two slots of index at least two start at $16m/9$ before centering. Its coefficient list is $q(P)$ from Section 3. At $m\alpha_h$ and $3m\alpha_h$ respectively the error lists are

$$
d_A(h)=-abz\,q(P)_h-b\,q(V)_h,\qquad
d_B(h)=-a\,q(P)_h+bz\,V_{h-1},\quad V_0=z.
$$

Use zero outside the defined slots. The last $V_{h-1}$ may still contribute to $d_B$ when $m\alpha_h$ is fractional. Its own offset $3m\alpha_h$ is then integral. This endpoint matters in a full replay.

### Multiplying the six matrices

Assume $\beta=1$ at the prefix and take the main tail. For signs in the reverse orientation, negate both responses and every digit throughout the six updates. The displayed update is equivariant and C is unchanged. This convention makes no assertion that the initial ghosts of two exchanged words coincide after negation.

Multiply the graph row on the right by the six matrices in reverse chronological order. For both choices of i and j the resulting row is $T^4 K$ with

$$
K=(T-xT^2+T^3,\ 1+xT^3).
$$

The six injections, including the graph constant, sum to
$-t^{-729n}+x t^{-243n}-t^{-81n}$.
For the row immediately **after** a pair at scale m, each monomial $T^k$ on the first component has $3^k m\ge81n$, and on the second $3^k m\ge27n$. A strict inequality is at least a factor of three higher. Its error starts outside the window. At equality the first and second errors land at the same final offsets $81n\alpha_h$.

| Pair in chronological order | 1i | 21 | 1j | 12 | 12 | 22 |
|---|---:|---:|---:|---:|---:|---:|
| Weight of $d_A$ | −1 | −1 | 1 | 1 | −1 | 0 |
| Weight of $d_B$ | 1 | −1 | −1 | 1 | 0 | 0 |

These entries follow by applying the row rule $(U,V)\mapsto (U(T+ax(1+bz))+VaxT,\ Ubz+VT)$. Consequently, writing $D_h$ for the weighted sum of the two error lists at slot h,

$$
C=-t^{-729n}+x t^{-243n}-t^{-81n}
+ T^4 K\binom p q+\sum_{h\ge1}D_h t^{81n\alpha_h}
\quad (r<54n).
$$

Only integral powers with nonzero coefficients are kept. The positive and zero part of $T^4 K(p,q)^t$ is I in Section 2. It requires only the stripped prefix coefficients below $n+2n/3$. An inclusive integer-ghost cutoff of $5n+2n/3-1$ suffices, respectively 50, 152 and 458 at levels eight, nine and ten. The code multiplies rows separately for every word, including the exceptional tails. It checks the precision inequalities before using this reduction.

The first three error positions are exactly $27n,45n,51n$. All other possible positions before or between them must come from I. For the record prefixes the complete projected I in this window is given by the three trits in Section 2 with all other entries zero. This is a finite short-ghost check. It explains why no unlisted earlier coefficient breaks the tie.

## 5. A block that preserves contact indefinitely

**Claim under the Chapter 18 pair and graph windows.** Let the prefix be an all-unit word of odd length at least five, scale $n$, leading trits $x,1$. Append S as in Section 2. Suppose this word is sparse-silent. Write $C_0$ for its centered normalized graph and $C_1$ for the graph obtained by inserting `2211` between the prefix and S. Then

$$
C_1(t)-C_0(t^9)=2t^{483n}+O(t^{483n+1}).
$$

In particular the negative part is still zero. A first difference at $51n$ becomes one at $459n$ with unchanged normalized coefficient. This is strict preservation of the record ratio, with a specific failure of exact ninefold scaling farther out. For the exchanged orientation insert `1122` before the exchanged suffix.

### Proof

The block is $(22)(11)$. Its updated second trits are $-1,1$. Both injections vanish because $a=b$ and $z^2=1$. Direct row multiplication gives

$$
K M_{1,1,1} M_{-1,-1,-1}=T^2 K .
$$

Thus the arbitrary, potentially long Laurent tails in the two formulas of Section 4 agree exactly after scaling by nine. The three fixed negative terms agree as well. Only the errors and the change in suffix slots remain. In the block calculation for K the two pairs have aligned weights $(-1,-1),(1,1)$ on $(d_A,d_B)$. Indeed after the block the row K has smallest powers 1 and 0, and after pulling back through the second pair they are 2 and 1. This time the equalities are $3^k m=9n$ and $3^k m=3n$. The unretained terms are excluded for offsets below $6n$ before the outer $T^4$, hence below $486n$ afterwards.

Let $a_h,b_h$ be the prefix **tail** slots, with nonpositive indices and missing positions zero. The coefficient of $K(p,q)^t$ at $-27n/3^h$ is

$$
a_h+x b_h-xa_{h-1}+a_{h-2}+b_{h-3}.
$$

By the three fixed injections and silence it equals $1,-x,1,0,0$ for $h=1,\ldots,5$ respectively. When the position is fractional, each contributing slot is already zero. Thus choose $x=\pm1$ and the first five a values freely. The five b values are uniquely determined. Some choices need not be realized by words, which only enlarges the check.

For clarity, each step of the finite check updates the slots by

$$
A'_1=A_1+a-bz^2,\qquad
A'_h=A_h+axA_{h-1}+bz V_{h-1}\quad(h>1),\qquad B'_h=V_h.
$$

Denote by $D(S,u)$ the five aligned error sums for the suffix starting at these slots u, and by $D(B,u)$ the analogous sums for the block with the weights above. Write $Bu$ for the updated slots. For all $2\cdot 3^5=486$ inputs the directly enumerated identity in `insertion.py` is

$$
D(B,u)+D(S,Bu)-D(S,u)=(0,0,0,0,2).
$$

No later slot can affect an earlier output of this calculation. All possible defects up to this point are at $729n\alpha_h$ and these positions are strictly increasing. The first four are $243n,405n,459n,477n$. The fifth is $483n$. This proves the claim by a finite algebra check, independent of a census.

The block preserves the entering trits and the new word is silent, so induction applies. In particular both `11k21` prefixes and all six named seven-digit prefixes generate arbitrarily long matches. For `11121` the comparison at 459 first becomes 4131 and the first scaling discrepancy occurs at 4347. The four level-eight to level-ten instances were also checked directly against the forward scan. As a further consistency check, I ran two successive insertions for each of the sixteen starting words at eight and nine. All 32 transitions agreed, including the predicted first discrepancy and its coefficient. The twelve selected level-thirteen words have first offset 111537 and first discrepancy 117369. These were projected examples. The [later full census](../README.md#4-complete-all-unit-censuses) finds fourteen level-thirteen matches.

The [cycle 11 transfer](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/contact11/README.md) now gives $J=27D_{\rm ch}+r$ and $d=1134D_{\rm ch}$ at the record offset for either matching sign after the prescribed continuation. Both the offset and $D_{\rm ch}$ multiply by nine, so $J/d=1102/45927$ indefinitely in these families. The result does not classify all maximizers or constrain other entrances.

## 6. Frozen predictions and the independent test

The [first forecast](forecast.md) guessed more than twelve matches and no improvement. The [second forecast](stage2.md) used the six-pair projection on nine-digit prefixes. It identified 48 individual candidates and revised the maximum-count prediction to twelve. The SHA-256 of `predicted.txt` is `4105392f8cb7d58bee7ee0ac8039f73b039a885b818c424c84c97e303d5e6e80`.

| Level | Unit words | Ties | Silent | At least $27n$ | At $51n$ | Above $51n$ |
|---|---:|---:|---:|---:|---:|---:|
| 8 | 131,072 | 87,552 | 268 | 18 | 4 | 0 |
| 9 | 524,288 | 349,184 | 928 | 56 | 12 | 0 |
| 10 | 2,097,152 | 1,398,784 | 3,028 | 52 | 12 | 0 |

**What held.** All twelve predicted maxima were exact, with $L_{4131}=\epsilon$, normalized residual trit 2, $D_{\rm ch}=19683$, $J=535572$ and $d=22320522$. The runner-up offset was 2187. All 48 individual predictions were right through 4131 inclusive. Four additional words outside the forecast family stopped at 2187. All 3,028 four-column rows agree with the [later census](https://github.com/berXpert/witt-carry-atlas/blob/42fbe51b15cd573f9f7675d1b48250d24b95b954/research/chapter18/contact14/expected.txt).

**What failed.** The first count guess was high. The forecast of the entire window through 4373 failed on every one of its 48 rows. The first wrong terms were at 4293 on 36 rows, 4347 on eight and 4365 on four. Among the twelve records the forecast predicted four terms at 4293, all with value 2. The actual count is eight, all with value 1 and on the other eight words. The frozen code retained only the first three square slots. The [corrected code](../predict.py) includes the full list and the final shifted fourth-power term. It matches every wide coefficient of the 18, 56 and 52 rows. No correction was used to rescore the original predictions.

**Independent route in the original experiment.** The scan traverses the sparse support recurrence on the complete binary tree of unit digits. It then propagates dense stripped coefficients forward. It shares the chapter's pair-window hypotheses but does not use the six-pair projection. At ten, 618 distinct 11-digit prefixes use inclusive cutoff 1943 and width 729. For the 448 surviving histories it uses 328 distinct 15-digit prefixes through 15308 and width 4374. At each step width is at most $3m$, keeping both outputs within the known $6m$ window. An explicit numerator computation checks the linear criterion on the wide rows. The small Python integer-ghost implementation independently reconstructs the short prefix data for the projection. The finite findings cover exactly all-unit seeds, with no initial or interior zeros. The repository replay uses the committed census inputs and the [short oracle](../short_ghost.py) to check all 126 wide rows. For the separate raw-summand replay see [cycle 13](../../contact13/README.md#replay).

## 7. Lean proof targets

Use [Response18](https://github.com/berXpert/witt-carry-atlas/blob/baefe26a8def97ba10bf5f6c4cf0e2cf1479dd75/research/chapter18/formal13/README.md) for the existing starting assumptions and row windows. Treat a verification of actual five-unit seeds as a separate obligation. The names below are suggested proof targets. This study leaves Lean unchanged.

1. **Centered pair law.** Represent the shifted coefficient of a tail at an integer offset by reading degree $m+r$ with explicit bounds. Prove the two error congruences from Section 4 with exclusive cutoffs $2m/3$ and $2m$. Avoid Laurent division in polynomial lemmas by multiplying back by a common power.
2. **Square slots.** Prove that below $5m/3$ the tail square has only the pairs $(1,h)$ and the stated coefficients. Include the last $V_{h-1}$ in the fourth-power correction. Make $z=0$ a legal input.
3. **Row products.** Prove the six-pair row, injection and weight table by splitting the two signs and using ring normalization in characteristic three. Prove `blockIdentity` separately. Track the earliest power on each component when discarding errors.
4. **Silence and the five slots.** Extract the five equations from the negative coefficients. Establish `finiteIdentity` by exhaustive reduction of the six trits, or symbolic elimination after substituting `silentFive`. The computational certificate uses only 486 cases.
5. **Induction.** Combine those lemmas to prove `insertionTarget` for the normalized graph indexed from $14M$. Prove the record corollary by induction on the number of blocks, initially conditional on the finite record jets. Finally connect the graph to actual continued words via the transfer theorem. No unbounded maximum search is required for this family statement.

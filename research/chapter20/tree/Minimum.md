# What survives cancellation?

Witt carry research notes • 31 December 2026 • exploratory

Read all words low digit first. The response at total width n is coordinate n+1 of (1,digits,0)+[t] in ternary Witt arithmetic. D and E are the orders at zero and one. Reflection supplies the third place. Normalize each by its starting order, so a successful stop has equal scales. A strict path passes every prefix. A cylinder of n digits has diameter 3⁻ⁿ. The new calculations below are computer-assisted research proofs, not Lean proofs. The graph argument depends on the earlier residual and strict graph lemmas.

## 1. Why a minimum, and where 4/5 comes from

The four shortest common first losses of 5 and 7 are
$$
12221112,\quad12222112,\quad21111221,\quad21112221.
$$
Denote one of them by w. Use w directly for the factors, and 00w for 35. Set σ = +1 for the first two words and −1 for the last two.

At one local place, take the current Witt residual r = (X,J,K,…) before reading w. Give coordinate j the lower weight
$$
1,\ 4.5,\ 9,\ 13.5,\ 27,\ 40.5,\ 81,\ 121.5,\ 243,\ldots
$$
in units d = v(X). A monomial has weight equal to the sum of its variable weights with multiplicity. Write Δ = J+X⁵. Direct polynomial reduction gives the following identity in characteristic three for the first coordinate after w, through weight 146.
$$
F_w=X^{126}\Delta^3+\sigma X^{129}J^3+X^{145}-\sigma X^{141}J+O(>146).
$$

This is an identity in independent variables to the stated precision. In particular every other residual coordinate has disappeared at that precision. The leading term comes from combining X¹²⁶J³ and X¹⁴¹ using the Frobenius cube. The four words have a common initial calculation and two different signs in their correction terms.

If q = v(Δ)/d and l = v(J)/d, the candidate orders in seed units are
$$126+3q,\qquad129+3l,\qquad145,\qquad141+l.$$
When the smallest candidate is unique and below the omitted precision, it is the exact normalized order. If several terms tie, add their leading coefficients. They may cancel. This is the valuation principle behind the minimum. It is also the limitation of using an ordinary minimum alone.

| Starting measurement | d | l | q | Outcome |
|---|---:|---:|---:|---:|
| 5 or 7, D | 4 | 4.5 | 4.5 | 139.5 |
| 7, E | 4 | 6.5 | 5 | 141 |
| 35 after 00, D | 10 | 5 | 5.4 | 142.2 |
| 5, E | 4 | 5 | 6 | 144 or 145 |
| 35 after 00, E | 8 | 5 | 6 | 144 or 145 |

In the last two rows the leading coefficients of X,J,Δ are −1,+1,−1. The coefficients at order 144 are −1 and −σ. They add to a nonzero element for σ = +1 and vanish for σ = −1. In the latter case the next term is X¹⁴⁵. For completeness, the cube terms have no intervening correction through weight 145. For E of 5, after their leading terms X, J and Δ have next offsets 2, 2 and 4 in absolute local orders. For E of 35 these offsets are 4, 4 and 8. Both X powers multiplying the cubes are multiples of three. Hence a correction in the first two terms costs at least 1.5 normalized units. The last term starts at 146.

Now put e = E₇(w), p = E₅(w), g = e−D₇(w). In normalized units the displacement of the D scale of 35 above e/4 is 1.2. The gap of 7 is 1.5. Their ratio is exactly
$$
\frac{3(5.4-5)}{3(5-4.5)}=\frac45 .
$$
In this family we have therefore derived
$$
\frac{D_{35}(00w)}{10}=\min\left(\frac p4,\frac e4+\frac45\frac g4\right),
\qquad \frac{E_{35}(00w)}8=\frac p4.
$$
The second branch is strictly smaller here. This derivation explains the coefficient locally. It does not establish the same two branches for every word, especially where the first branch wins.

### How the polynomial identity was certified

Let y be the pending Witt suffix, and V Verschiebung. The residual is r = y−Vy, so y is the sum of Vⁱr. For ghost index i the input polynomial is
$$
H_i=\sum_{j+k\le i}3^{i-k}r_j^{3^k}.
$$
At step i take the present Hᵢ/3ⁱ modulo three, lifting its coefficients to integers to obtain A. For each later ghost h subtract
$$3^i((A+b)^{3^{h-i}}-b^{3^{h-i}})$$
for digit b. Changing the lift by a multiple of three changes the power by a multiple of 3ʰ⁻ⁱ⁺¹, which preserves the required precision. The final H₈/3⁸ modulo three gives F. Truncation in positive weights is an ideal, so a discarded term cannot affect any retained coefficient. The program poly.cpp uses integer weights twice those displayed above, a packed exponent vector and exact sparse multiplication. The files j followed by each word contain every nonzero monomial, with doubled weight, coefficient and exponents in order. prefix.py also verifies the first seven normalized orders 2,4,6,15,18,36,54 by unique pure powers of X.

delta.cpp independently obtains actual inputs from integral ghosts. It forms the residual ghosts by subtracting three times the previous suffix ghost, then inverts them. At one the polynomial is even in the centered variable, so storage uses its square and printed orders are doubled. A negative position reported for an unobserved high coordinate means that the truncation was identically zero, giving a lower bound. The uniform bounds at positive odd and following even indices are 4.5·3ʰ and 9·3ʰ from the earlier zero-padding lemmas. All nine coordinates used by the polynomial can also be checked in deltalog.

## 2. An infinite extension and a dimension gain

The calculation gives a safe passage precisely where the old graph was undecided. Write (d,u,v) for first order and lower bounds u·3ʰ, v·3ʰ at coordinates 2h+1 and 2h+2. Z means u ≥ 3d and v ≥ 4.5d. All entries below are in the input units.

Start in any Z state. Two zeros preserve the order. The first gives bounds (1,4.5,9), the second at least the same. At coordinate one the exact zero update J′ = K−XJ(X+J) gives the stronger bound 6.5 after the second zero. Thus l>5 and q=5 there. Every w above has exact order 141, and all its proper prefixes agree. This works for arbitrary local inputs satisfying the bounds, including simultaneous application to different seeds and places.

Here are bounds after each successive sign, with m the observed final order.

| Step | First | Odd bound | Following even bound |
|---:|---:|---:|---:|
| 0 | 1 | 4.5 | 9 |
| 1 | 2 | 4 | 6 |
| 2 | 4 | 6 | 12 |
| 3 | 6 | 12 | 18 |
| 4 | 15 | 18 | 36 |
| 5 | 18 | 36 | 54 |
| 6 | 36 | 54 | 108 |
| 7 | 54 | 108 | 162 |
| 8 | m | 162 | 324 |

To reproduce the table, shift the pair (u,v) to (v,3u), take minima with (4d,6d) for a sign, and cap the odd bound by three times min(u,2d) and the even bound by three times the odd. For a zero omit the sign bounds and use min(u,d). This follows from Witt weighted homogeneity and the scalar bounds. The first-order column is supplied separately by the polynomial calculation.

In fact the final J has order exactly 162. The first sign puts its scalar term −b X¹⁶² in coordinate eight, strictly below the shifted input. Follow this term down the diagonal through coordinates 7,6,…,1. At each step 2 through 8 the incoming scalar has order strictly greater than 162. At the immediately preceding lower index the two addition inputs cost at least 108, and the uniform lower bounds at smaller indices give at least the same order per unit of Witt weight. Every carry into the tracked index therefore costs at least 324. At step one the corresponding lower bound at index seven is 108 as well. Thus this diagonal term survives.

For all the measured m from 139.5 to 145, the following exits are valid.

- Two zeros preserve m and give Z. The first gives bounds 324,486 and the second at least min(486,3m),972.
- One sign has order 162 because 162 < 2m. It has bounds 324,486. A zero gives Z.
- Zero, sign, zero has orders m, 2m, 2m. After the sign the bounds are 486,972, so the final zero reaches Z.

Consequently the arithmetic minimum formula just derived survives appending 00 or 0b0 followed by arbitrary concatenations of 0,10,20. All measured orders acquire the same multiplier, so the relation is homogeneous. After b0 instead, the discrepancy is erased at the endpoint and the four normalized scales agree at 162 before further common multipliers. The original failing prefix still rules out strict survival. This distinction matters for dimension.

### Adding the exits to the strict graph

Use the previous 64,247-state strict graph from Agreement. Retain its original state and remember two consecutive zero transitions from Z followed by a proper prefix of any w. When the final digit of w was formerly rejected as undecided, enter the state of order 141 proved above. Permit precisely the three exit types just listed, then resume at plain Z. Other transitions keep their earlier meaning. The code asserts the old final transition was absent.

The new deterministic graph has 64,272 reachable states. Let M count transitions, v = M⁹⁶1. The replay uses exact integer inequalities in all rows to check
$$
Mv\ge 2.9302357207376\,v .
$$
Putting transition probabilities proportional to the weight of each destination bounds cylinder mass by a fixed constant times 2.9302357207376⁻ⁿ by telescoping. Hence the strict set of 35, and even the earlier joint strict set, has
$$
\boxed{\dim_H\ge \log_3(2.9302357207376)>0.97858260065.}
$$
The last decimal comparison uses rational logarithm bounds. This improves the previous certified lower bound, not the known upper bound of one. It proves no positive measure statement by itself.

## 3. The two contact curves

The expansion in Section 1 can be regrouped once more. Put
$$
C_\sigma=X^5+(1+\sigma X)J .
$$
In characteristic three the sign survives cubing. The same calculation is
$$
F_w=X^{126} C_\sigma^3+X^{141}(X^4-\sigma J)+O(>146).
$$
Since l≥4.5, the second summand now has order exactly 145d. This gives the simplest form of the local theorem. Write c = v(Cσ)/d. Then
$$
\frac{v(F_w)}d=\min(126+3c,145)\qquad(c\ne 19/3).
$$
At c = 19/3 only a lower bound of 145 follows without a coefficient check. The next surviving term may be above the computed precision. The earlier tie at 144 is already resolved within Cσ.

Both denominators 1±X are units. Thus c measures the order of contact of J with the curve −X⁵/(1+σX), divided by d. The difference between the two curves is 2X⁶/(1−X²), of normalized order six. Consequently the two measurements agree if one contact is below six. If either exceeds six, the other must equal six. They cannot both exceed six. This gives a geometric reason that sign-dependent behavior starts at scale 126+3·6 = 144. A normalized order of 145 is the upper limit of this minimum away from the unresolved tie, not an unconditional upper bound.

### A neighbor changes the question

Take 34 = 2·17. Compare w = 12221112 and w′ = 21111221. The factors are read without padding. For every prefix, the two words produce identical raw pairs for 2 and identical raw pairs for 17. At the last stop these are (282,282) and (828,972). Yet 34 behaves as follows with the same two opening zeros used for 35.

| Word after 00 | Contact at 0 | Contact at 1 | D | E | Verdict |
|---|---:|---:|---:|---:|---|
| 12221112 | 48/8 | 48/8 | 1152 | 1152 | Pass |
| 21111221 | 50/8 | 52/8 | 1158 | 1160 | Fail |

The shared initial orders are 8 and 8. The second row puts one place just below the switch at 19/3 and the other just above it. Both addresses are strict up to that last check. No function of the complete two histories of orders alone can predict this product's decision. This obstruction is about the order summaries. An observer who also knows the digits can of course distinguish the inputs.

## 4. Multiplication in the four-digit space

The experiment considers unordered proper factorizations ij ≤ 80 with i,j ≥ 2. Exclude seed 40 as a factor or product because it has a zero normalizer. For each of the resulting 104 pairs, compare the raw profiles of i,j at w with the product's profile at 00w. Use every w through length eight, 9,841 stops including the empty word. These are endpoint questions, so even a word below a previous failure is measured.

| Desired answer | Current factor orders suffice | Also need 3 past steps | Also need 4 past steps | Even complete history fails |
|---|---:|---:|---:|---:|
| Does it scale? | 94 | 3 | 6 | 1 |
| Scale or failure | 86 | 6 | 8 | 4 |
| Both orders | 77 | 11 | 7 | 9 |

Each column gives the smallest lookup window on the tested data. At short words the start is marked, and the current root has its own flag. The observer has the fixed factors and the ordered pairs of raw readings at the current and preceding stops. No digits are included. This is an exhaustive fiber comparison, not a predictive machine trained on held-out inputs.

The asymmetric minimum search tested both orientations. With p the first factor's E scale, u the second factor's E scale and g the second factor's E scale minus its D scale, require product scales (min(p,u+rg),p). Among fits where some output is strictly below p and every such stop has g nonzero, four oriented pairs fit through length eight.

| Product | Ordered factors | r | Strictly smaller branch |
|---|---|---:|---:|
| 35 | 5,7 | 4/5 | 4 |
| 36 | 3,12 | 17/27 | 8 |
| 72 | 3,24 | 17/27 | 8 |
| 72 | 6,12 | 17/27 | 8 |

Each of the last three fits makes 74 errors through length ten. At the ninth level some negative gaps already invalidate the rule, even when the product actually scales. The first formula for the E scale stays correct in those experiments.

There is a stronger obstruction. For 36 = 3·12 on 1122212112 and 1221111112, both input factor profiles coincide at the endpoint. In normalized units 3 gives (411,411) and 12 gives (291.6,364.5). The D scale of 36 after 00 is respectively 410.4 and 406.8. No alternative formula using just the current four readings can fix the raw-order prediction. For these extended experiments, looking back eight preceding steps is necessary and sufficient on the tested data for both product orders. Current readings alone still suffice for the success decision and the successful multiplier.

## 5. The tie is real

The two local coordinates after 00 were inspected for each four-digit seed with a positive initial normalizer at both places. For the contact calculation d is specifically the local order **after** those zeros. Of 320 combinations of seed, place and sign, 284 satisfy the tested jet bounds. Among those there are 238 strict cube minima, 35 strict minima at the order-145 term, and 11 ties. At each of the 11 ties, compute the polynomial inside the brackets
$$
X^{126}\left[C_\sigma^3+X^{15}(X^4-\sigma J)\right].
$$
Five give scale 145. Five cancel to 436/3, and one (37 at one, negative sign) cancels to 1309/9. All are at most 146, so the retained polynomial resolves them. The jet calculation reproduces the raw orders independently measured at both words of each sign for every one of the 284 combinations. It covers both signs and both places for 65 seeds. No inference is made about failed bounds. The interactive viewer offers those 65 seeds.

In particular the 35 companion 58 gives scale 436/3 at one on the negative word, while 35 gives 145. The two can agree in rejection while their orders differ.

## 6. The route from the factors to dimension one

Let f(w) be the order obtained from the formal residual [X] over the polynomial ring. This is a separate computation, with ordinary polynomial valuation in X. In the full list of 797,161 words of length zero through twelve we get
$$
D_5(0w)=E_5(0w)=D_7(0w)=E_7(0w)=E_7(w)=4f(w).
$$
This includes extensions below prior failures. It says that the order at one of 7, with no opening zero added, already acts like the padded factors. Equality is about orders. Their complete series can differ.

A sufficient proof of full dimension would consist of two steps.

1. Prove that the two padded factors agree in all four readings for arbitrary w. The identification with f would be stronger than necessary.
2. Prove that whenever the four readings of 5 and 7 agree at u, the pair of 35 at 00u scales. This implication is much weaker than proving both branches of the numerical minimum for every input.

Indeed put u = 0w. The two statements imply that every word after 000 scales. The three preliminary zeros are known to pass, so the cylinder lies in the strict tree. Its ternary measure is 1/27. A positive-measure subset of this metric has Hausdorff dimension one. This proof does not require an exact prediction of the rejected paths.

The first-order contact calculation establishes the needed safe passage for a particular family. It does not bound all later cancellations. A general proof would have to control new ties when passing from a word to its children. The 34 example shows why expecting complete order histories to suffice for all products is too strong.

### The 000 branch at depth fifteen

An independent direct ghost evaluation gives (D₃₅(000w),E₃₅(000w)) = (10f(w),8f(w)) on the same 797,161 stops. All 531,441 words at precisely twelve further digits pass. The smallest possible counterexample to the cylinder statement must therefore use at least sixteen extension digits in total. This is a finite bound, not a proof of positive measure.

### The minimum at every stop after 00

A fresh direct 35 table supplies all 797,161 pairs for 00w, |w| ≤ 12, including all descendants of failures. With e,p,g as in Section 1 there were zero errors in either prediction
$$
D_{35}(00w)=\min(5p/2,5e/2+2g),\qquad E_{35}(00w)=2p.
$$
The inputs to this minimum are equal on 796,859 stops. The smaller first argument wins on 54 and the smaller second argument on 248. These 302 cases are the discriminating comparisons, and the sample overlaps the earlier work. On all 302, g is strictly positive. In 50 cases p=e, in four p<e and in 248 p>e. Whenever p>e the measured difference is at least 2g. Consequently 35 fails exactly when p>e in this census. The general conjectured threshold would be 5(p−e)>4g, so the observed sign test need not extend indefinitely.

Of the 248 failed endpoints, 60 are first losses. Their counts by length of w are 4 at eight, 12 at ten, 4 at eleven and 40 at twelve. No w in this list contains 00. At the last level 530,957 of 531,441 addresses survive every prefix. This is a complete result within the 00 branch, not across other branches of 35.

## Reproducibility

See README.txt in the replay archive. The symbolic reduction and graph bound are research proofs with executable finite calculations. The 797,161-stop identities are finite comparisons. The all-word numerical minimum, the cylinder and Hausdorff dimension one remain open.

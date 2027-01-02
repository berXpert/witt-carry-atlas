# 35 and the cost of a new reading

Exploratory Chapter 20 supplement. No Atlas changes. The graph bound is conditional on the local arithmetic, including the refinements below. The integral replays and the finite graph checks have different scopes. No Lean verification is claimed.

Use the [local conventions](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter20/tree/astra-zero-memory/arithmetic.md) and [coupled expansions](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter20/tree/astra-zero-memory/coupled.md). The [Family 389 notes](https://github.com/berXpert/witt-carry-atlas/tree/main/research/knowledge/family-389) suggested grading by Frobenius, separating the reflection sectors and checking the kernel of the available observations. No external conjecture is assumed.

## 1. Eight histories, two readings

Count digits after the fixed low-first seed 2201000, namely 35 followed by three zeros. Write 2 for −1 in the sign field. The eight length-20 words are exactly

    11111110220 c 0 s (−s) a (−s) 0 (−s) s

with three independent signs. For all 64 distinct prefix stops in the replay, formal order f and raw place orders satisfy D=10f and Eraw=8f. At the last stop, putting d=324, we get

|condition|count|f|D|Eraw|
|---|---:|---:|---:|---:|
|s=a|4|35316|353160|282528|
|s≠a|4|35640|356400|285120|

In ordinary signs f/d=(219−sa)/2. The sign c is invisible to this reading. Flipping s and a together preserves it. Any linear recombination of preceding order readings identical in the two cases cannot recover the split. A single extra test in the sign field, (s−a)², does. The difference is d and twice the smaller minus the larger is 108d, twice the preceding order. Both readings survive.

Here is the local calculation. Seven ones give early T with label 1. The 02 return has g=0 and κ=353/108 in the replay. The next 20 gives fast G(3). The bridge c0s gives L of order 4d with inherited gap 3(κ−3)/4=29/144. The pair (−s,a) takes the order to 12d and the label to −s. Its first correction has gap 1/12 when s=a and 1/6 otherwise, both below the inherited gap. The final four digits read 54d times (2+2η/9) with η the winning gap. The common starting inequality η_in>1/6 suffices for this calculation.

## 2. Where the discrepancy is born

In T let X be the first coordinate, E=J−βX² the discrepancy, and t its order in X units. At L, t=9/4 and E⁴ has leading term uX⁹. Put η=ord_X(E⁴−uX⁹)−9. For signs (a,c) update β to b=β−a. Form the polynomial matrix

    M = I + z (1,b)ᵀ (ℓ,cb),      ℓ = a−cb².

Multiply newest on the left. Write (P,Q) for the bottom row. By coupled §1, cubing the two reference series Y,H each step, the two columns at index i represent Y^r and Y^r(H/Y²)^(1/3^i) in E/Y², with r=(1−3^(−i))/2. Subtracting 1/4 from the orders gives, for i≥1,

    A_i = 1/4 − 1/(2·3^i),     B_i = 1/4 − 1/(4·3^i).

They interlace strictly. The first nonzero coefficient, P before Q at equal index, competes with the inherited gap. The smaller wins whenever unequal. Indeed the reference error cubes without changing relative order, the ninth power correction costs at least 3, and the fourth power exposes the first correction with nonzero derivative at a unit. This argument uses only terms below order 1/2, so also works for smaller positive inherited gaps where the same pair expansion holds. Equality requires a coefficient test.

For any nonempty product ending with b≠0 the bottom row differs from (0,1). Otherwise the upper left entry is the determinant ∏(1+az), of full degree. Its top-degree column lies in the last line (1,b)ᵀ, a contradiction. Thus every direct entry with η≥1/4 exits after such pairs at a spectral gap. On the tied sign, zero, sign h, the local exit has label h+u and t'=2+2η/9. The added offset is below 1/18 with denominator supported on 2 and 3. The inherited ST exceptions in this interval have offsets 1/40, 1/22, 1/20. This proves the direct ST shortcut.

Only nine possibilities for (x,y)=(P₁,Q₁) are needed for the first two tests. Add (bℓ,cb²) each pair. If x≠0 the spectral gap is 1/12. If x=0 and y≠0 it is 1/6. This explains the sign product in §1.

### Sufficient guards used by final.py

These add parallel paths to the earlier sufficient language. An unrecognized case can still survive.

* At G(3) the direct bridge gives η=3(κ−3)/4. Taking two signs instead gives t=1+κ/3. A near T with offset h=t−2 preserves h on pairs and a nontied sign, zero, sign gives η=9h/4. Hence both routes use the same comparison. Fast guarantees η>1/6, raised guarantees η>1/12, low guarantees 0<η<1/6. For low with x=0 the inherited gap wins. For raised with x≠0 or fast with either test nonzero the spectral gap wins.
* For regular C with β=0 and 0aa0, use the first nonzero discrepancy column index i. In coupled §3 equation (4), the term X⁴E has order 4+t, the term involving K−X³ costs at least 2+9/2 and the last discrepancy costs at least min(3t,15/2). Thus κ=(4+t)/2 for i=1,2 with t=2+r_i. For i≥3 or absent the lower bound κ≥3+13/54 suffices. This gives 1/8, 1/6, or at least 13/72 respectively. At 1/6 use only x≠0. For nonzero β and i=1 the opposite sign branch gives κ=19/6. The matched branch has g=−1,e=19/6 and two further signs give label zero and t=2e/3=19/9.
* A gap 1/8 misses the whole spectrum and exits with h=1/54 or 1/36. Both are tiny, meaning 0<h<1/27. Tiny gives η<1/12 and returns h/2. At the edge h=1/27 require x=0, giving h'=1/54. A quarter gap is direct. These comparisons explain the retained flags and the deliberate omissions at ties.

## 3. When two corrections tie

For a fresh L reached from a nontied sign and zero on the T branches listed in final.py, write s=−u for its entering sign. The word starting with that sign is

    s u u u 0 h a 0 (−v) v (−v) v 0 v

with γ=h+u−a nonzero. Probe with −v. Normalize the first L order to 8. The predicted final reading is 11664 plus the excess below.

|condition|excess|base count|formal base reading|formal holdout reading|
|---|---:|---:|---:|---:|
|γ≠vhu|108|12|11772|35316|
|γ=vhu and h≠a|112|4|11776|35328|
|γ=vhu and h=a|162|8|11826|35478|

All 24 base and 24 distinct held-out formal cases passed. The held-out prefixes replace initial 12 or 21 by 1112 or 1211 and triple the scale. These are formal controls. The following local extension, especially its truncation estimates, is a research argument for review.

Use absolute orders in the indicated scale. Fresh L has X of order 8, E of order 18 and initial excess 4. The stronger fresh spread bounds matter here. The preceding zero has odd spread at least 7 in incoming T units from cubing spread at least 5/2 and the order-7 carry. After s the positive even spread is at least 7/4 and odd spread at least 3 in L units. Substituting in the pair equations (2) and (3) through weight 60 gives

    Y = X³ + O(34),    R = E³ + uX⁵E − X³E² + o(60).

Here O(k) allows order k and o(k) requires higher order. On the tie u and zero, H=R+O(72), I has leading term R³, and the shifted even term is Y⁹+O(288). The sign h gives Z=−hH²+I of order 108. In J−hZ² the terms H⁵ and H²I cancel at 270, leaving Y⁹+o(270). Consequently

    V = (J−(h+u)Z²)/(γZ²)
      = −(u/γ)(uX⁵/E² − X³/E) + o(6).

The next a0(−v) gives A=vZ⁴(1+V)²+O(540), B=Z⁹(1+O(216)). In B⁴/(vA⁹)−1 the first contribution is V⁹. After the pair (v,−v) the normalized error through order 162 is

    V²⁷ − v Z(1+V)¹⁴.

Indeed the first pair correction is −A⁷/B³ and the next spectral gap costs 216. At order 108 the two terms cancel precisely for γ=vhu, using E⁴∼uX⁹. If h≠a the relative order-4 correction in Z(1+V)¹⁴ relative to −hE⁶ is u(u/γ−1)X⁵/E², nonzero. If h=a then γ=u and 1+V=(J−hZ²)/(uZ²). Thus Z(1+V)¹⁴ agrees with Y¹²⁶Z^(−27) through relative order 54. Corrections from Y cost at least 90, from Z at least 108, and the reference fourth-power error raised to 27 costs 108. The second term in V is two orders later and appears at 2·27=54. This gives the third excess. The exit v0v has label −v and offset excess/5832, tiny and outside the ST exceptions.

## 4. Subtract the inherited cube

For the 228 formal histories in spread.log and high.log, let r_j denote the reduced coordinates computed by spread.cpp and d the order of r₀. Measure D_j=ord(r_j−r_(j−2)³)/d. All 228 give

    j       4     5     6
    D_j    31    61   115

The coefficients relative to the stored first sign are +,−,+. The two absolute sign patterns occur 114 times each. For 110012220210 with d=270, next.cpp continues to 205 and 367 with alternating signs. This suggests

    D_(j+2) + 11 = 3(D_j + 11).

Only one word was taken to j=8. In particular 205 and 367 were used to formulate the conjecture. Freeze 637 and 1123 as the next predictions. A proof must control later carry terms in each parity, including possible cancellation of the predicted coefficient.

## 5. Entropy of the first new coefficient

Fix any starting label and direct L entry. Choose n≥1 independent uniform sign pairs. Condition on nonzero final label. Let J be the first positive degree at which (P,Q) changes from (0,1), and C indicate A or B, giving A priority. Then

    H₂(J,C) < 27.19 bits, uniformly in n.

This is a bound on the information in the answer. Computing that answer online could require much more storage.

**Proof.** Work modulo z^(k+1) for 1≤k≤n. For either fixed nonzero final label start a backwards walk at (b,(0,1)). Each reversed pair acts by a permutation T_ac sending (b,R) to (b+a,R M_b(a,c)). The matrices are invertible since their determinants have constant 1. Ignore the prescribed initial label until the end. Each permutation preserves the constant row (0,1).

Let p_i be the distribution after i backwards steps. The squared Euclidean norm drops at each step by 1/16 times the sum of the six squared distances between the four permuted distributions. Some i<k has drop at most 1/k. For g equal to T_11 followed by the inverse of T_(−1,−1), this implies

    ||p_i − p_i g||₂ ≤ 4/√k.

The permutation g³ returns the label and right multiplies by W. For each label, entropy.py verifies in the polynomial ring

    det((1−z)³(W−I)) = z⁵−z².

Thus W−I is divisible by z and has determinant of order 2. Write m=3^v q with q prime to 3. Then W^m−I is (W−I)^(3^v) times a matrix invertible at zero, by cubing and the geometric sum for q. Its determinant has order 2·3^v≤2m. A row with a unit coordinate cannot be fixed modulo z^(k+1) when 2m≤k, by multiplying by the adjugate. These determinant calculations are in the untruncated series ring before reduction.

Take L=floor(k^(1/3)). The first L successive points under g from any point are distinct. Any repeat would require a multiple of three steps and violate the preceding bound. Somewhere on this segment the mass is at most 1/L. Summing successive differences and applying Cauchy–Schwarz gives

    max p_i ≤ 1/L + 4√(L/k) ≤ 9 k^(−1/3).

Later averaging cannot increase the maximum. For a fixed desired row and prescribed start label sum the two backwards probabilities. Conditioning costs at most another factor two since the last first-sign choice gives a nonzero label with probability at least half. Consequently any fixed row modulo z^(k+1) has conditional probability at most 36 k^(−1/3). The unchanged row is the event J>k. For k≥n the latter event is empty by the determinant argument in §2.

Let B=floor(log₂ J). The tail sum bounds its mean by the sum over j≥0 of min(1,36·2^(−j/3)), at most 20.32824. The geometric distribution maximizes entropy at fixed nonnegative integer mean μ, giving H₂(B)≤log₂(e(1+μ)). Within the bin B, at most B bits specify J and one more specifies C. This proves the claim.

**What this does for dimension.** On one long sign block the information per pair in this observable tends to zero. A typical uniform ternary sequence starts a sign run with frequency 2/9. A constant per run can therefore still give a linear total. Moreover a new measurement can be necessary for predicting the exact order while all choices survive. To prove dimension one it would suffice to produce a probability law on strictly surviving sequences with cumulative expected conditional entropy deficit o(n) and suitable almost-sure control. For example, an online policy with sublinear edits almost surely on uniform inputs suffices. Indeed for each ε>0 restrict the input law to a positive-mass set with ≤εn edits for all n≥N. Each length-n output has at most the ternary Hamming ball volume of preimages at that length, giving a dimension lower bound 1−(H₂(ε)+ε)/log₂3 for small ε. Let ε tend to zero. This argument needs an infinite consistent output, not separate finite corrections.

## Graph and reproduction

The deterministic graph has 9,718 live states. All can reach an omission. The inherited sufficient graph and the guards above give 3,202 unresolved length-18 words, down from 3,778. All 576 in the selected G,L family are covered. After six ones following the seed, no continuations are missing at length 14 and 88 are missing at length 15. From the seed all words through length 17 are covered. None of these omissions is by itself an arithmetic failure.

The integer path-count vector at iteration 200 gives a componentwise growth bracket [2.99990774456618, 2.99990774456619). The lower inequality gives a measure by choosing each allowed digit proportionally to the child weight. Cylinder masses telescope to at most a fixed constant times the inverse growth to the depth. The rational logarithm check gives conditional strict dimension >0.99997200806. This depends on every inherited and new arithmetic transition being sound.

For uniform proposals minimize the next potential plus one if changing the digit. The componentwise differences of the averaged minimum and the current potential telescope to lower and upper bounds for optimal limiting expected online edit cost. The integer potential in edits.py gives [10527457223,10527457228]/300000000000000. This concerns this graph only. A four-digit return to a language containing the starting language is weaker than exact reset, which can take five digits.

Unzip in a scratch folder. Use Python 3 with NumPy and SymPy, and for recomputation a C++17 compiler with GMP and GMPXX. Run the following commands separately as needed.

    bash verify.sh
    REBUILD=1 bash verify.sh
    GHOST=1 bash verify.sh

The default checks stored readings, symbolic identities and graph statistics. REBUILD reconstructs the graph from prior transition data and compares arrays. GHOST recompiles the selective series replays and compares text outputs. The latter can be expensive. The package includes prior graph and census inputs. It does not regenerate the entire historical Atlas or independently establish the local hypotheses. The graph rebuild and default checks ran from an extracted copy. The series computations were run individually during the investigation.

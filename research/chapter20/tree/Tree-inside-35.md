# The tree inside 35

Exploratory research. These proofs use earlier local lemmas and exact finite computations. See [Lean scope](lean/README.md) for the verified fragments. Words are read in extension order, so the first digit goes into the lowest available place. Digit 2 acts as the negative sign. D and E are the orders at zero and one. The strict comparison for four-digit 35 requires D/10=E/8 at every prefix.

## 1. A full arithmetic tree in the observable histories of one seed

Start at 35 after 000 and append 1. At the odd sign boundary the state is β=1. Use the four-sign loops B=2112 and C=2211 of Witt-tensor §1. Each returns to state 1 with uniform intermediate readings and multiplies the first order by nine. The matrices on the polynomial column over F₃[z] are

    B = [ 1  z ]      C = [ 1  −z−z² ]
        [ z  1 ]          [ 0   1−z² ]

C fixes the initial column (1,0) and preserves the first nonzero index in the second component of any column. The slope after a copies of B is R_a=v_a/u_a where

    u_a = ((1+z)^a + (1−z)^a)/2,
    v_a = ((1+z)^a − (1−z)^a)/2.

The denominator is a unit. For distinct a and b,

    ord_z(R_a−R_b) = 3^v₃(a−b).

Indeed for a>b the numerator after cross multiplication is (1−z²)^b v_(a−b). Writing a−b=3^r h with 3 not dividing h gives v_(a−b)(z)=v_h(z^(3^r)) with first coefficient h modulo 3. Interchanging a,b reverses the sign. With q the order of separation, distance 1/q on these slopes is exactly the original 3-adic distance. At precision modulo z^(3^m), two slope series coincide precisely when the exponents are congruent modulo 3^m. Reduction between these precisions therefore gives the whole rooted ternary tree. The maps are compatible, so completion embeds the 3-adic integers into the slope series. The group operation on slopes is (R+S)/(1+RS) by matrix multiplication. Under that operation B adds one, including the ternary carry when reduced at any finite level.

For example 8,35,62 form the fiber of 8 modulo 27 inside width four. Each pair first differs at z^27. The differences R_35−R_8 and R_62−R_8 have respective coefficients 1 and 2 there. For 35 and 8 the residue 8 here is an address in the history set. The construction does not identify the raw Witt residual of seed 8 with the raw residual of seed 35. It gives a distance-preserving copy of the arithmetic tree in the reachable polynomial memory of 35.

### Reading the tree by actual continuations

For N=3^m and addresses 0≤a,b<N, use the history and probe

    history(a) = 1 C^(N−a) B^a
    probe(b)   = B^(N−b) C^b 1.

Both sides have length 4N+1 independent of the choice. The full observation after the opening zeros has 2N loops. Its second polynomial has first nonzero index q=3^v₃(N+a−b). This is well defined since 1≤N+a−b<2N. The tied final sign in Witt-tensor gives the common multiplier

    S(a,b) = 9^(2N) (5 − 3^(−q)).

Every tested pair passes every prefix. The last observation is informative even though all verdicts are the same. For a=b, q=N. Otherwise q=3^v₃(a−b). Thus the final-order equality test q=N has the identity matrix of size N, of rank N over every field. The final *survival* matrix is all ones and has rank one. This rank statement uses the indicated nonlinear predicate on the final order, not a claim that all raw coefficient tensors have rank N.

Knowing the first j low digits of a, try a probe b extending them by a tentative next digit. The condition q>3^j tests that digit. Two failures determine the third possibility. At most 2m probes suffice. Without adaptivity N−N/3 probes are necessary and sufficient when m≥1. At least two leaves of each deepest sibling triple must be probed since every external probe is identical on the triple. Conversely choose two per triple. A selected leaf is identified by q=N. Two omitted leaves lie in different triples and a probe in one of those triples distinguishes them. At N=81 this gives 54. It is a count of probes, distinct from the conserved excess 54.

treecheck.py verifies the binomial index, every pair and adaptive recovery through N=243. The interactive page evaluates the theorem directly. The addresses are encoded in the repetition counts and the probes have lengths exponential in m. No claim of efficient compression or of a full-dimensional subshift follows.

## 2. Every Frobenius depth using ordinary digits

Start with 1 C² from the high-contact entry of 35 after 000. In units of the starting order, the first order d is 162 and T=B₀−A² has order 407, with A,B₀ the first two slots. This base is checked in Conservation-54. Write β for the sign state and use T=B₀−βA² generally. Put δ=ord T−5d/2. The initial δ is 2. Two four-digit instructions at β=1 act as follows.

| Block | New d | New δ | Final β |
|---|---:|---:|---:|
| 2211 | 9d | δ | 1 |
| 1122 | 9d | 3δ | 1 |

Use 0<δ<d/6, preserved by both instructions. The first row is the earlier preservation lemma. For the second, apply the pair recurrence in Conservation-54. The initial pair 11 has b=0. Its new second slot is B₀³−A⁶+O(8d)=T³+O(8d), of exact order 7.5d+3δ<8d. Its first order is 3d. At the intermediate β=0 state call the first two slots X,Y, and write e=3d, η=3δ. The pair 22 gives, up to errors of order 5e and 8e respectively,

    X' = X³ − X²Y,         Y' = Y³ + X⁶.

The omitted Y² has order above 5e. In Y'−(X')² the cross term has order 7.5e+η, strictly below both 7.5e+3η and 8e. This proves the second row. The spread estimates used by the pair recurrence persist along the whole run. Intermediate tied signs expose T directly, and nontied readings and pair endpoints have the known common factors.

After L blocks containing r copies of 1122 in any order, append the tied sign 1. The observed order in starting units is exactly

    405·9^L + 2·3^r.

Every r≥0 is attainable and the main order can be held fixed across all r≤L. For L=2 the distinct totals are 32807, 32811, 32823. The two mixed words agree at the end despite distinct intermediate readings. There are binomial(L,r) schedules for the same terminal order. This construction captures the powers of three in ordinary observations. The earlier two-zero readout had a different derivation via (T⁹−A²⁰T)^27.

## 3. Zeros and the cost of strict survival

Here is a result for arbitrary prescribed locations of zeros. For any finite zero pattern after 35's opening 000, let s be the number of nonzero positions and R the number of maximal nonempty runs of them. There are at least

    2^s p^R       strictly surviving assignments,    p=(1−ρ)/(12·4096),

where ρ=1−39(3−2√2)/256 as in Invisible-histories. For the runs of length one the loss can be omitted. This estimate is deliberately conservative. As usual the count is an integer. In particular each pattern has a surviving realization, and if R=o(s) the number of bits per free sign tends to one.

### Getting out of the zero slope without a tied opening

An enhanced entry has odd and following even bounds 3Q and 6Q in first-order units, Q=3^h. The interior slope rule applies. Let H consist of the three states at slope zero. By the earlier exponential estimate and last-visit argument, some state in H has probability at least 1/M of no further visit, with M=12/(1−ρ). If that state has β=±1, choose the appropriate first sign. The escape forbids a tied first pair since that would keep the slope zero. Thereafter a nonzero slope makes ties decidable.

If the best start has β=0, its escaping paths must first move to β=b=±1 with slope z/(1+bz). This follows by inserting a=−b,c=b into the matrix. The other choice c=a keeps zero slope. At least one of the two new states has escape probability ≥1/M. There is an alternate safe entrance to each state. The word 12111111112 reaches b=1, and 21222222221 reaches b=−1. The first pair is nontied and every subsequent odd boundary has nonzero slope, as checked by treecheck.py. The resulting rational slopes are exactly the required ones. The chance of the prescribed eleven signs is 2^−11. From an enhanced entry a fraction at least 1/(2048M) of infinite sign streams is therefore certified, and the same holds for every finite prefix length. This avoids using the stronger high-contact hypothesis at each restart.

### What one interrupting zero does

Use current first-order units. After an odd sign run the lower odd and following even bounds are 2Q,3Q with the positive even orders exactly 3Q by the leading rooted-slot relation. One zero preserves the first order and gives an enhanced entry. For an even run choose a safe odd prefix, then reserve its final sign to be nontied. At least half the choices work. Before renormalizing, the new first order is 2, the odd orders exactly 3Q by the shifted even leading powers and the positive even bounds 6Q. A zero then preserves 2 and gives odd bounds 6Q and exact positive even orders 9Q. These assertions follow by shift dominance, since positive even carries after that zero cost at least 18Q and the scalar is [X].

After normalization this second entry has odd bounds 3Q and exact positive even orders 4.5Q. It is also safe. As in the exceptional one-place argument in Conservation, its first sign gives A spread at least 3/2 and a tied error of exact relative order 9/4 at every rooted slot. Under a pair the error cubes at order 27/4 while other corrections start at 7, and the spread persists. Thus all signs are available until another zero, with the same relative orders at both places. The odd-boundary and nontied-even exit calculations above apply again. Extra consecutive zeros take either kind of entry to enhanced bounds. This proves the count by multiplying uniform lower bounds, independently of the past choices of retained branches.

### Limitation

For fair ternary digits a new sign run begins at asymptotic rate 2/9 per digit. The term R log p is then linear and the bound does not prove full dimension. The result is a uniform estimate by number of interruptions, not a sublinear-loss proof for typical ternary addresses. The previous stronger numerical lower bound 0.9807502030924 remains in force.

## 4. The entire residual, one coordinate at a time

Write r_i for coordinate i after padding, with v(r₀)=1 in local units. Let m=k for 35 after k zeros, and m=k−3 for the word of 8 padded to width k. For m≥3 set a=v(r₁). By Conservation-54, a is 2m+1 for 35, and 2m+8/5 or 2m+3 at zero or one respectively for the padded 8. Then

    v(r_i) = a + 3^i − 3     for 1≤i≤m−1,
    v(r_i) ≥ (4/5)·3^((i+m)/2)     for i≥m.

The formula covers each fixed positive coordinate eventually. It leaves a tail at each finite m. The gaps between adjacent settled positive coordinates are 2·3^i. In particular 35 after six zeros begins with 1,13,19,37,91,253 at both places. The last entry follows by the theorem even when truncated direct series are too short.

Proof. At m=3 the first two positive orders are the earlier base. Just before that stage each input has the bounds 4.5Q,9Q for odd and following even coordinates, as shown in Beyond-35 and Conservation-54. For a zero, r becomes [r₀]+Sr. At indices i≥3 the shifted inputs have orders at least (4/5)·3^((i+3)/2), by the bounds just given. The lower inputs also suffice for carries. In detail at slot j of the shift the lower bound divided by 3^j is 4.5/3^h for j=2h or 3/3^h for j=2h+1, decreasing with j. The scalar input has cost one per unit of weight. The target per unit at i≥3 is at most one. Homogeneity gives the tail estimate.

For the induction a zero advances m by one and a by two. In output slot i≤m the incoming shift r_(i+1) has order strictly above 3^i+a−1. This follows from the exact formula if i+1<m and otherwise from the tail bound. At the tightest index i=m use (4/5)√3·3^m>3^m+2m+2 for m≥3. For every j<i the shifted variable of weight 3^j costs at least 3^j+a−1, with equality possible only at j=0. Indeed in the tail case j=m−1 the bound is (4/5)3^m. Hence the unique lowest term comes from the carry linear in r₁, equal to −r₀^(3^i−1)r₁ by differentiating the integral ghost equations. Other carries have an extra shifted factor or a more expensive one. This gives the new formula.

For output i≥m+1, divide the desired order by 3^i. This ratio is at most one. At every lower or equal input index j the shifted variable in the settled range costs at least one per weight. In the tail it costs at least (4/5)·3^((m+1−j)/2), which suffices. Homogeneity proves the induction.

## 5. Exposing 737 through two polynomial readings

For n=3^k+8 with k≥6 use the native width k+1. Let Y be its response polynomial and let Y₀ be the response after appending a single zero. Define I=Y₀−Y. Over the ternary field form

    L = (I − Y² + Y⁴)² + Y⁵(1+Y)².

Then the actual two local orders of L are 10k+13 and 8k+16. At 737 they are 73 and 64. Dividing by the orders of Y gives 7.3 and 8. Their gap 7/10 is half the initial normalized gap 7/5 because the top sign doubles the first order.

To prove this, use X,J,K just before the top 1 and normalize by v(X). Put a=v(J), so v(K)=a+6. The digit rule gives exactly

    Y=J−X²,
    I=K+X⁴+X⁵−X⁷−X⁸+X²J(J−X²).

The scalar part follows by expanding the first two integral ghost equations. When J=K=0, I−Y²+Y⁴=X⁵(1−X²), so L vanishes. The first perturbation of that bracket is −X²J at order a+2. The perturbation of Y⁵(1+Y)² starts at order at least a+8. Squaring the bracket gives the unique leading term −2X⁷J at order a+7. This proves the formulas using the pre-sign profiles of Conservation-54. detector.cpp verifies both raw orders through k=12 by independently forming the two response series and combining them.

A fresh exhaustive traversal of 737 at depth 12 found no ordinary failure among the 797161 stops including the empty word. Thus an ordinary first failure, if one exists, has length at least 13. The polynomial combination is a different test. The census does not decide the old length-fifteen prediction.

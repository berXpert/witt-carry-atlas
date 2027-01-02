# What the orders forgot about 28 and 30

Chapter 20 research note. Read words low digit first. The numerical experiments use integral ghost tables. The graph bound is conditional on the inherited arithmetic proofs in the accompanying notes and on the new computer-assisted checks. No Lean verification or proof of dimension one is claimed.

## 1. An invisible difference

Write X,J,K for the first residual coordinates. The first readings after 0,1,2 are X+J, J−X², J+X². For 28 and 30 the order and discrepancy-order sequences coincide separately at both places, including the tails by the ordinary recurrence in Deficits-35 §1. Even the leading coefficients of X and J are 2 and 1 for both numbers at both places. The first unequal X coefficients occur at raw degrees 6 and 16 respectively, with values (0,1) at zero and (0,2) at one. At one the stored variable has order two.

Let E=J−X². At zero the coefficients of J and X² at degree 10 are (0,1) for 28 and (2,2) for 30. At one the degree-36 pairs are (1,1) and (0,1). This swaps the direction of the cancellation. The raw orders of E are (10,38) for 28 and (12,36) for 30, compared to (4,12) initially. Only 30 preserves equality of the two ratios.

One step earlier let A,B,C be the first three coordinates. The last 1 gives X=B−A². The second-coordinate Witt sum gives

    E = C − A²(B−A³) − B² − A⁷ − A⁸ + A² B X.

At one, the first three terms for 28 all have coefficient 2 at degree 36, summing to zero. Degree 38 survives. For 30 their respective orders are 78,42,36. The third term wins alone. pair.py checks the identity through the stored precision.

### The finite price of recovering the next readings

Take as baseline both lists of R₀ through R₁₀ and D₂ through D₁₀, unnormalized. Remove 40, whose order at one is zero. The 80 remaining seeds form 59 classes. The six normalized readings over all children take 1,2,4,6 different values per class in 50,7,1,1 classes respectively. Hence a fixed-length supplementary ternary code needs at least two trits. Two actual coefficients suffice. At zero use X at degree ord X+4 and J at degree ord J+5. For the three survival flags alone use X at ord X and ord X+2. This latter pair need not be minimal. raw.py compares every child with the separate five-slot table and enumerates distinguishing pairs. Neither decoder is asserted to work at larger widths.

## 2. Several deficits are accessible from the same start

The following are ordinary normalized deficits (R_j+R_(j+1)−D_j)/R₀ after sufficiently many preparatory zeros from a tall entry, then the specified word.

|Word|Deficit|
|---|---:|
|1, 12, 121, 122|9|
|10|12|
|100|42|
|1000|138|
|10000|450|
|100000|1410|
|11|81/5|
|111, 112|27/2|

Here is a conservative transfer argument. In initial first-order units each positive slot j starts at least 2j+4. The four zero bounds of Hierarchy-35 §4 increase this linear minorant by two at every step, by substitution for every j≥1. After 3000 zeros all positive slots vanish through order 4470. Compare with the Teichmüller vector of the updated first series. Integral coordinate polynomials preserve this precision under further digits. The needed formal leading orders in geo are at most 4470 and substitution preserves them. This gives strict passage at both places.

For the infinite tail, W denotes lower bounds on orders of (1−3V)r as in Eleven-35. Initially W_j≥3^floor(j/2) by the tall bounds and carry closure. After n zeros use W₀=1 and W_j≥3^min(j−1,floor((j+n)/2)) for positive j by shift, the zero scalar and closure. universal.py uses n=16 as a weaker floor and advances through the word. It checks the ordinary winning inequalities of Deficits-35 with the listed start k through 40. The tail comparisons extend because W grows at least threefold every two indices beyond 26. Indeed this holds initially beyond 18 and for the scalar bounds beyond 17. Closure adds at most one to the threshold by comparison two indices earlier, and shift reduces it by one. The stronger comparisons remove the constant before scaling, with early sources checked separately at 40 as in Deficits-35. These are sufficient paddings and examples, not a classification.

## 3. Ties

Screen for R_(j+1) equal to R_j or 3R_j at j=4,6,8 with positive initial order. Each screen agrees. At width four the zero-place words are 1022 and 2011. At one they are 1110,1112,2220,2221,2222. At width five the counts are 8 and 16. The two overlaps are 114=3×38 and 219=3×73. Prefixing a low zero to the two old zero-place ties produces both overlaps. Each old zero-place tie also retains all three high extensions. At one only the appended zero retains each old tie.

five.py checks the 24 local cases against the tie recurrence and contact guards through the finite tail test. For using the earlier argument with e≤x, the lag-three lower bound 26x/3 exceeds 6x+3e/2 even at e=x. Contact transport uses 3e≤3x below the next error orders. The digit classification itself is finite. No arbitrary-width rule is assumed.

## 4. What enters at excess 162

Use the eight words and baseline 54B of Deficits-35 §4 (the section on 72). At 111111200 set all coordinates after the first k to zero. Compare the resulting terminal series to the full jet through 250 normalized units above its actual leading order. In all eight cases at all three inputs (formal and two actual places), k=2 first misses coefficient +1 at baseline plus 162. For k=3,4,5 every retained coefficient agrees. Thus K repairs this window among consecutive coordinate truncations. The data make no assertion about deeper coefficients or the minimum possible encoded information.

## 5. Removing padding by symbolic arithmetic

Use the tall entry of Hierarchy-35 and the 228 stems in special. Replace its coordinates by independent variables T₀,…,T₁₄. In sixths of the starting order use lower weights 6,36 and, from j=2 on, 18·3^floor(j/2) for even j and 27·3^floor(j/2) for odd j. This relaxation includes the entry with ord J≥19/3. A monomial identity through a weight cutoff remains valid upon substitution of series satisfying these bounds.

For d the formal terminal first order, g=5d+δ from F, the symbolic checks give the following.

* At each prefix the first coordinate through its predicted order h is a single nonzero multiple of T₀^h.
* At the penultimate prefix the second coordinate through 5d/3 is a nonzero multiple of T₀^(5d/3).
* At the endpoint J through 3d+δ is c T₀^(3d), where c is the leading coefficient of X. The combination K+X⁵ through g is b T₀^g with b nonzero.

Here X is the terminal first coordinate, known through d+δ. Thus ord(J−X³)>3d+δ. This is exactly the accuracy needed by Hierarchy-35 §3. The spread recurrence there depends only on prefix orders and the original tall bounds. Its conclusions, the six probes and the eight five-digit graph transitions in §5 therefore apply without extra zeros to all 228 stems.

### How to audit the precision

jets12.py and before.py adapt the reverse calculation in jets88.py. At each output k demand accuracy through weight B_k. A change to a lower input at j<k in a homogeneous carry is multiplied by remaining weight 3^k−3^j at the cheapest lower rate. Subtract that cost from B_k. Propagate the maximum demand to shifted slots and invert the two scalar difference bounds in Hierarchy-35 §4 for slot zero. Always include the predicted first reading. These bounds control replacement of input polynomials by truncations, even when there is cancellation.

symbol.py evaluates that truncated input by integral ghost inversion. For slot j take v to be the smaller of raw and carry-closed bounds and retain through the maximum of B_k−(3^(k−j)−1)v over k≥j. This covers the powered raw and recovered terms because every other factor costs at least v. Cubing lifted representatives modulo 3^(k−j+1) suffices before the final division. Monomials pack exponents into 16-bit fields with weight above them. The smallest weight is 6 and the retained degrees fit these fields. The input scalar tables are computed by sca.cpp.

### Graph and entropy

Starting at state zero in edges.txt, build.py adds the eight destinations at each unpadded stem, deleting longer duplicates only because a zero loop exists. Determinization gives 617097 live subsets. Every subset admits a path of at most four digits to a subset containing the original entry. Minimization gives 9580 live states. Of 3202 old omissions at length 18, 2386 remain. The 816 additions equal 136 times six. Old coverage through 17 is preserved by inclusion.

For the digit adjacency matrix M use the positive integer vector M^200 1. The row ratios enclose growth in [2.99990802441405,2.99990802441406). Assign edge probabilities proportional to the destination vector. Telescoping bounds cylinder masses by a constant times the lower growth estimate to the negative depth. The conditional Hausdorff bound is therefore above 0.99997209297.

For the separate deficit-11 claim, guard.py starts with the weaker W floor above. Four preparatory zeros suffice for the six penultimate bounds and all endpoint tail tests of Eleven-35 §I. The two-step growth argument applies beyond 38. With the penultimate calculation this gives the deficit-11 recurrence. Thus one can repair in four digits, pad four, insert a chosen stem of twelve and restore tall in four. Cycling the stems with fixed free block length n and taking the supremum as n grows gives the same lower bound for visiting every family infinitely often, with overhead 24 per block.

With independent zeros of probability 1/3 use the separate five-zero regeneration and integer inequalities of Eleven-35. The expected log retained fraction lies between −0.000095099787 and −0.000092285575. The mean block length is 363 with 242 signs. The resulting bounds are above 0.99993140000 bits per sign and dimension 0.99997114548 for the constructed measure. The old and new enclosures overlap.

Dimension one would follow from arbitrarily long lengths n with 3^(n−o(n)) certified words from tall and sublinear uniform repair cost. The new calculation removes a fixed collection of losses. It does not establish that asymptotic condition.

## Replay

Run bash check.sh with Python 3 and NumPy, assertions enabled. GRAPH=1 repeats the graph and entropy computations. GHOST=1 additionally recompiles selected local controls using C++17 and GMP. The earlier reports are supplied for proofs and conventions. Earlier graph edges, ghost tables, full jets and previous gaps are inherited inputs. This is a replay of the new work, not a full rebuild of all prior research.

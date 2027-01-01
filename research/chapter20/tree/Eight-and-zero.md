# Eight, zero and the geometry of 35

Exploratory research. The finite results use integral Witt ghosts. The arguments below build on the prior local lemmas in the replay, particularly Beyond-35, Witt-tensor, Minimum and Zero-and-89. No new Lean verification.

Read ternary digits low first, with 2 representing the negative sign in the residual calculation. D and E are orders at zero and one of the next carry. A stop passes when D and E have scaled by the same factor from their starting orders. Strict survival requires this at every prefix. The address metric assigns diameter 3⁻ⁿ to an n-digit cylinder. The formal order f(w) uses the single Teichmüller input [X], measured in X.

## 1. The experiment that rules out a shortcut

For k≥2, 3^k+8 has word 22 followed by k−2 zeros and a 1. The case 11 has a carry and word 201. At native width the first failures are as follows.

| Seed | Word | First failing depth | One witness |
|---|---|---:|---|
| 11 | 201 | 1 | 1 |
| 17 | 221 | 1 | 1 |
| 35 | 2201 | 1 | 1 |
| 89 | 22001 | 7 | 1111111 |
| 251 | 220001 | 11 | 22212121111 |
| 737 | 2200001 | >11 | all pass through 11 |
| 2195 | 22000001 | >9 | all pass through 9 |

At 251 precisely two of 177147 length-eleven words fail strictly. The other is 22222121111. Both give (6192,4968) instead of (6210,4968). All other stops through eleven give (5,4) times f(1w). The two corresponding words from 737 give the predicted value, as do all its other stops through eleven. This is a finite comparison. A four-digit increase in failure depth at each step is unproved.

Here is why 251 matters to 35. In the notation of Beyond-35, the triple (d,u,v) bounds slots 2h+1 and 2h+2 by uQ,vQ for Q=3^h, with d the order of slot zero. At 2200 we have (5,18,36) and (4,18,36) from Zero-and-89. One zero gives positive even bound 9d and first positive order at least min(36,18+2d) by J'=K−XJ(X+J). The higher odd inputs after shifting have bounds 36Q, and carries into higher odd slots clear 4.5dQ by the lower-slot bounds and Witt homogeneity. Thus both places satisfy the high-contact conditions u≥4.5d, v≥9d, ord J>5d. These are also the conditions used at 35 after 000. Yet from 22000 the word 122212121111 splits the two scales. Consequently those inequalities cannot prove a universal all-word identity. This does not disprove the identity at the particular seed 35 after 000, or a dimension-one result for it.

### Eventual agreement for every fixed horizon

At 2200 the positive coordinates r_i satisfy ord r_i ≥ (2i+1/2)d for all i≥1 by the triple above. After m further zeros replace the right hand side by (2i+1/2+2m)d. Indeed the operation is [X]+Sr. Its first order stays d. At coordinate i≥1 the shifted summand r_(i+1) has the desired new bound. Every carry monomial involves at least one shifted variable r_(j+1) with j<i. Its remaining weight is 3^i−3^j and each variable costs at least d. Since 3^i−3^j ≥ 2(i−j), the same bound follows. This induction is uniform in i.

Each fixed word acts by an integral polynomial reduced modulo 3. Removing every positive input slot changes its output by terms of order at least (2.5+2m)d. Thus for all w through depth n with finite formal orders, the identity (D,E)=(5,4)f(1w) holds simultaneously if

    2.5 + 2(k−4) > max_{|w|≤n} f(1w),    k≥4.

Here the leading 1 belongs to the seed. This bound is deliberately loose. The proof also gives a general padding rule whenever positive slots satisfy the displayed starting inequality. The quantifiers matter. A fixed horizon can be made safe by more padding. This argument gives no single padding valid for every horizon.

## 2. The family of 11

The primes 23,67,199 are 1+22·3^j for j=0,1,2. The map n↦3n−2 shifts n−1. In contrast, 89=1+22·4 also belongs to the family in section 1. The product 23·89=2047 is a separate arithmetic identity.

Strict survivors out of 6561 at extension depth eight follow. Each increment of seed width inserts a zero before the observations.

| Seed | Width 5 | Width 6 | Width 7 |
|---|---:|---:|---:|
| 11 | 6561 | 6561 | 6561 |
| 23 | 6557 | 6561 | 6561 |
| 67 | 4365 | 6557 | 6561 |
| 89 | 6549 | 6561 | 6561 |
| 199 | 1467 | 4365 | 6557 |

Compare (23,5),(67,6),(199,7), with width shown second. Their endpoint decisions agree at all 9841 stops. Adjacent normalized profiles disagree on exactly four stops. The other diagonal (67,5),(199,6) has equal decisions despite 1084 different normalized readings. An all-depth equivalence remains open.

## 3. What two zeros can read

Use the odd sign-run column P=(P₁,P₂) and sign state β of Witt-tensor. For a pair a,c set b=β−a and l=a−cb². Left multiply by I+z(1,b)ᵀ(l,cb), then set β=b. For a block of pairs write the product as rows (A,B),(C,D). The old two-zero test at matching orientation σ=−β_final reads

    (C+zA)P₁ + (D+zB)P₂.

Thus its target is P₂/P₁=−(C+zA)/(D+zB). The denominator has constant term one. At β=1 the loop 2112 gives target −2z/(1+z²), genuinely rational. This covers all intervening sign pairs. Blocks with additional internal zeros require their own transitions.

At precision m the loops of Witt-tensor §3 can prescribe every target in z F₃[z]/(z^(m+1)). Apply the same successive lower-left corrections to the row (z,1), whose second entry remains a unit. The vanishing test therefore contains an identity matrix of size 3^m between slope choices and tests, and factors through just those choices. Its rank is 3^m over any field. This concerns the truncated contact predicate. Realizing a full strict path also requires all intermediate checks.

### A test which vanishes identically

Take the nine signs H=121111211 from a high-contact entry. They end at β=−1 with P₁=1−z+z² and P₂=−zP₁. Exhaustion of all shorter positive odd sign lengths gives no exact hit with β nonzero. Append 00 and either W=12221112 or 12222112. The interior polynomial vanishes to every precision.

The endpoint coefficients c_h,d_h of Witt-tensor §5 start at c=(0,0,−1), d=(1,1,0) for sign 1 and j=0. The third slot represents the constant tail. The four pair updates in end.py give c=(−1,−1,−1), d=(0,0,0). Here is why this matters. Write the final leading reference as Y=ζT² with ζ=−1. Write the actual first coordinate as X, and E=J−βX² in this paragraph only. All even rooted slots coincide through relative order 1/2, so K−X³ has order strictly above 4.5 in X units. Also L−βX⁶ has order at least 7. The expansion in odd.py through 6.5 gives, at the matching orientation, contact X⁴E with error strictly above 6.5. Applying Minimum §1 and the two-zero expansion gives the final response

    X^138 (E³ + X⁷) + terms strictly above order 145.5.

Indeed the first coordinate after 00 differs from X at order ≥2, the second starts at ≥5, and the contact error is cubed. In (E³+X⁷)/Y⁶ the interior terms cancel by P₂+zP₁=0. The coefficient of T³ is d₀+ζc₀=1. To see it, expand E/Y² and X/Y as in Witt-tensor. Cubing the former triples each exponent. In Y(X/Y)⁷ only the linear corrections matter through T³, since the smallest positive relative correction has T-order 2/3 and the quadratic term is already too high. Thus the last multiplier from the odd state is exactly 145.5. From the original entry the order factor is 162·145.5=23571. Both direct formal ghost runs agree. Sign reflection supplies two other words.

An instructive variation inserts n copies of 2211 immediately after the first sign in H. This loop fixes the entire column (1,0) and returns β to 1. After one loop the endpoint vectors are constant −1,−1 respectively, after two they are constant −1,0, and this last state is fixed. Applying the remaining 21111211 gives c=d=0 for every n≥1. The same polynomial column now gives order strictly above 145.5 in final odd-state units. This comparison is local at the last stop. The exact next order and the intervening strict language are open.

## 4. A small rigorous gain for 35

The earlier graph from Zero-and-89 is used as a research input. Increase slope precision to seven and keep the four exact completions above from the marked entry. The proper prefixes are accepted by the earlier graph. At the last stop the same bounds 162,324 from the W calculation suffice since 145.5<162. The first recovery digit may be arbitrary and the three following zeros return to the entry as before. The deterministic graph in hit.py has 189236 reachable states. With M its live adjacency and v=M^160 1, integer ratios give

    Mv ≥ 2.93722196625611 v.

Choosing digit probabilities proportional to target weights bounds cylinder masses by a constant times 2.93722196625611^(−n). Rational log bounds therefore give dim_H S₃₅ > 0.9807502030691 after the safe opening 000. The gain over 0.9807502030602 is small. This is a computer-assisted lower bound conditional on the earlier graph lemmas. No convergence to one is implied. The next proof needs quantitative control of unresolved histories among surviving prefixes, or a stronger invariant for the actual 35 orbit.

At width five the first four primes agree with f after normalization through depth eleven, and 3,5,7 through twelve. Their initial pairs are (2,2),(2,6),(4,4),(4,4). These are finite statements. The check for 2 uses the 0 branch of the earlier width-four run.

## 5. Where the nine comes from

At width four apply 22012020 to 17 and 23. Write X,J,K,L,M for residual coordinates and d=ord X. Put U=J−X³−X⁴, V=K+X⁶. Direct integral ghost extraction in tw.cpp gives the following.

| Input and place | d | ord U | ord V | ord(L−X⁹) | ord M |
|---|---:|---:|---:|---:|---:|
| 17 at zero | 216 | 1095 | 1989 | 2916 | 3888 |
| 23 at zero | 216 | 1086 | 1962 | 2916 | 3888 |
| Both at one | 304 | 1256 | 1944 | 4104 | 5472 |

For 2111 the independent polynomial through weight 17.5 with weights (1,3,6,9,18) is printed by ref.cpp. Substitution gives leading term −X¹²U in all four cases. In detail the weight-15 group becomes −X¹⁶−X¹²U+X¹⁸+X⁶U³+X⁶(L−X⁹). The weight-16 group becomes X¹⁶+X¹⁰((X⁴+U)²+V). The weight-17 group cancels upon inserting J=X³ and K=−X⁶, and its corrections are higher than the claimed leading term by the table. Hence the answer is 12d+ord U. This gives 3687 versus 3678 at zero and 4904 at one. The entire difference of nine is present four digits earlier in the contact with J=X³+X⁴. Both had failed at 22. This explains an endpoint split and leaves strict equivalence open.

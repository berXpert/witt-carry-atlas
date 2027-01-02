# An infinite hierarchy inside 35

Research note, 1 January 2027. All addresses extend the low-first digits 2201000. The first four digits encode 35. Orders at zero and one are divided by 10 and 8 respectively. The formal control starts from [x] with unit order. A strict path keeps the normalized orders equal at each prefix. We use [the local arithmetic of PR 53](https://github.com/berXpert/witt-carry-atlas/blob/e11205190e3b1454f0d5f5bb19f906445ddb5986/research/chapter20/tree/astra-zero-memory/arithmetic.md), its transverse, refinement and later tests, and the subsequent 5,589-state graph of Collective-memory-35. The new results are research proofs with finite computations, subject to the inherited arithmetic and to review. They have not been verified in Lean.

## 1. All the even coordinates

Take any of the 228 length-12 histories h in special. Its six exceptional suffixes are 111221, 112221, 221112, 222112 (type A) and 122011, 211022 (type B). Let r=(X,J,K,L,M,N,O,...) be the residual at h, d=ord X, and δ=ord(K+X⁵)−5d. For each actual place and the formal input, for every integer m≥0, the following holds.

    ord(r_{2m+2} + X^(5·3^m)) = (5d+δ)·3^m.

In fact the leading term is the 3^m-th power of the leading term of K+X⁵. We do not identify the complete series. The result applies to the 228 histories and to new inputs satisfying the stated guards below. There is no assertion that every address has this form.

### Finite input to the proof

residual.cpp performs integral ghost replay with an explicit 2201000 seed for the actual inputs. After the 12th digit, subtract three times the preceding cumulative ghost and divide by the current power of three. Invert three ordinary Witt ghosts, reducing each recovered coordinate modulo 3. At one the calculation uses the even variable, so the stored orders are multiplied by 2 before dividing by 8. The formal input uses the same suffix calculation. Files F,D,E agree on all 1,009 distinct prefix readings and on both discrepancy orders at all 228 leaves. The actual inputs were checked through K, not by direct replay through every higher slot. In all three tables

    ord(J−X³) ≥ 11d/3,    0 < δ ≤ d/6.

The nine pairs (d,δ) and multiplicities are (270,27)×8, (324,12)×72, (324,18)×16, (324,36)×8, (324,54)×8, (486,18)×12, (486,54)×60, (486,60)×40 and (486,72)×4.

### Infinite step

Work in a perfect closure and write U_i=r_{2i}^(1/3^i), V_i=r_{2i+1}^(1/3^i). Keep u and v as lower bounds for all V_i and all 3 ord U_{i+1}, respectively, with u understood as a valuation bound. Write P,Q for lower bounds on ord(U_i−U_j), ord(V_i−V_j) for i,j≥1. Indices zero are deliberately omitted in the spreads. Start at (u,v,P,Q)=(9/2,9,9,9/2). The input class is tall with ord J≥19/3. At a digit let D denote the current first order and f=min(u,D) for zero or min(u,2D) for a sign. Use

    u' = min(v,3f,4D)
    v' = min(3u,3u',6D)
    P' = min(Q,3D,u')
    Q' = min(3P,6D,3u',3f).

Omit 4D,6D and the standalone 3D for a zero. The paired input from the shift is (V_i,U_{i+1}³). Sign scalars agree through orders strictly below 3D in even roots and 6D in odd roots. The positive even carry has lower bound u' from the preceding odd slot and all earlier slots. For an odd carry at positive index the preceding even inputs cost at least 3f after rooting, and earlier inputs cost at least min(3u',3f). These estimates follow from Witt homogeneity, giving each slot j weight 3^j. Cubing multiplies valuations by three, even when leading coefficients cancel. For the zero scalar all positive slots vanish. This proves the recurrence without assuming finite support.

certify.py applies this calculation in doubled integer units. Just before the final zero every history gives

    (u,v,P,Q)/d = (5/3,3,3/2,5/2).

Immediately after that zero P≥5d/2. Hence for i≥1

    ord(U_i−U_1) ≥ 5d/2 > (5d+δ)/3.

Adding X^(5/3) and raising to the 3^i power proves both the order formula and its leading-coefficient version. The entire infinite conclusion needs only the first discrepancy plus the spread. Two direct formal slot-eight checks are included as independent controls.

## 2. The hidden bit is a cancellation

For the ten stems in stems write the residual at length eight as (X,J,K,L,M,N,O,...), now in the starting units. The first five orders are 90,162,270,486,810. Append signs a,b,c and a zero. Use signs 1 and −1 for digits 1 and 2. Denote the new residual by starred coordinates. Through order 2490 the formal identity is

    K* + (X*)⁵ = M³ + L⁵ + (a+c)L⁴X⁶ + terms of order >2490.

Here is a derivation. In units of 18 the incoming coordinate weights are at least 5,9,15,27,45,81,135. The common first reading after the three signs through weight 31 is L−aX⁶−cK². short.cpp checks this for all eight words by weighted ghost inversion. The zero adds a slot of order at least 810. Since K−X³ has order 432, K² can be replaced by X⁶. In the fifth power only the linear correction can contribute through order 2490, and −5=1 in characteristic three.

The shift to K* starts at slot six. The initial positive even spread is at least 135 from the recurrence above, so O−M³ has order at least 3645. The three signs contribute to the successive slots 5,4,3 at costs at least 3240,2916,3240. The lower-slot carry bounds at those steps exceed 2490 by homogeneity using the indicated weights and the next first orders 162,270. At the last zero the entering first order is 486, the next two slots cost at least 810 and 1458. The carry in slot two therefore costs at least min(9·486,3·1458). This proves the identity. The argument is about the formal stems. The resulting δ agrees with the two actual-place tables.

For 11111202 the coefficient of M³+L⁵ at 2484 is −1 and the coefficient of L⁴X⁶ there is 1. Lower coefficients vanish. Thus the test is −1+a+c. Its only zero is a=c=−1. The degree-2490 coefficient then survives. The middle sign b cannot enter at this precision. origin.cpp uses only the stem, and bit.py predicts both coefficient and order at all 80 length-12 endpoints. For six stems the background coefficient at 2484 is zero, producing the condition a≠c. Two stems give the rule above and two its reflection.

## 3. Conservation of 72 and a fixed return

The weighted terminal polynomials of the preceding six-probe calculation are included in the replay. Normalize J through O by X to powers 3,5,9,15,27,45 and denote the quotients by j,k,l,m,n,o. After dividing by X^45 or X^39 respectively the jets are

    A-series = 1−j³−j⁹+l³+m−n+o       modulo order 2d
    B-series = 1−j+j³+k+l+l³+m−n     modulo order d.

The spread argument also handles the odd-coordinate assumptions. Before the final zero J has order ≥5d/3. After that zero the new first odd carry costs at least 11d/3. Higher odd carries cost at least 5d in root units, since the preceding even shift costs ≥5d/3 and slot zero contributes at least 9d there. Cubing the preceding positive even spread gives 9d/2. Consequently every odd root differs from the new J by order at least 11d/3. It suffices that ord(J−X³)>3d+δ. Then j−1, l−1, n−1 have orders respectively >δ, >3δ, >9δ. Constant terms cancel in both jets. The winning corrections are m+1 and k+1. Thus the orders satisfy

    A=45d+3δ,   B=39d+δ,   3B−A=72d.

All intermediate readings are also accounted for. At the first sign a, the state T of arithmetic §2 has label a, order 2d and discrepancy order 5d. In the first odd formula K cancels X⁵ while the cross term from squaring J−aX² contributes −X²J. For A the next sign ties, then the first pair ends at order 6d with label zero, the next sign is untied and the second pair ends at order 18d. For B the first pair is untied and ends at 6d with opposite label. Zero preserves this order, and the next sign gives 12d. This proves strict passage through the full probes.

All six probes admit the fixed repair 0000. For A the order of the first zero is A, since the tied sign leaves J of order 54d. For B it is 36d since the tied sign leaves J of that order below B. The basic tail bounds (u,v) at these two endpoints are at least (54,108)d and (36,72)d respectively. Thus at the first zero with reading e one has u≥e,v≥2e. The new bounds in e units are at least (2,3), then (3,6), then (9/2,9) with J of order at least 5, then (9/2,9) with J of order at least 7. Use the Z zero estimate and J'=K−XJ(X+J) for the last two steps. This reaches tall. No choice bit is needed on this family.

## 4. Making the calculation repeatable

A result at the actual root cannot by itself justify inserting repeating edges. Compare an arbitrary tall input to the formal input with its variable replaced by the actual first series X. This substitution multiplies formal valuations by ord X. Work in these units and let A_i bound input slot orders from below on both paths, B_i bound the order of their difference. Initially B_0 is infinite. Set A_0=1, A_1=6 and use the tall parity bounds for later slots, taking B_i=A_i for i>0. Only 15 slots are needed to end with three after 12 letters.

At each step with formal first order D require B_0>D. For a slot k put q=3^floor(k/2). At a sign the scalar lower bound v is 2qD for even k or 4qD for odd k. Its difference costs at least the minimum of

    v+q(B_0−D),    c q D+B_0−D,

where c is 10/3 for even and 6 for odd. Omit the second bound for k=0. The low scalar terms before this cutoff are powers of q-th powers by arithmetic §1. For a zero use the exact [X] scalar. Let t_k and b_k be the minima of the shifted and scalar order and difference bounds respectively. The output order bound in slot k is the minimum of t_k and 3^(k−j)t_j over j<k. An output difference bound is the minimum of b_k and

    b_j + (3^k−3^j)t_l/3^l,    j,l<k.

Indeed telescope each carry monomial, choosing one differing variable at j and charging the remaining weight at the cheapest lower rate. This is a lower bound even for monomials with repeated variables. certify.py rounds down in doubled units. At the end require the first, J and K errors strictly above d+δ, 3d+δ and 5d+δ. These inequalities transfer all the needed discrepancies. The certified length-12 inputs include all 80 histories in the hidden-bit table.

For extra zero padding the comparison restarts with the actual, updated first series and a fresh formal variable. The positive-slot bounds p_k improve under a zero to at least the minimum of

    p_{k+1},   3^k+p_1−1,
    3^(k−j)p_{j+1},   3^k−3^j+p_{j+1} for 1≤j<k.

For a carry using only slot zero, the shifted slot zero must occur at least once. Otherwise consider the cheapest positive-slot rate. If it is ≤1, use the third bound. If all positive rates exceed 1, charge the baseline 3^k and the excess of one positive occurrence, giving the fourth bound. The four bounds include mixtures of positive slots and slot zero. Including the mixed term explicitly gives the same list of passing inputs. All pads start from tall and preserve at least its original bounds. The first passing lengths for this particular comparison are as follows. These need not be minimal arithmetic lengths.

| Additional zeros | Histories |
|---:|---:|
| 0 | 92 |
| 2 | 20 |
| 3 | 8 |
| 8 | 52 |
| 9 | 8 |
| 16 | 8 |
| 22 | 32 |
| 26 | 8 |

Thus every tested stem can be used repeatedly with the indicated padding. The padding cost limits the entropy gain from the longer cases.

## 5. Incorporating both kinds of probe

The construction starts at the original tall block state, before trie expansion, determinization or minimization. No edge is added directly to a merged state. Here are the two destination checks in the notation of the pinned arithmetic.md.

* For A, register the first five digits of the probe as T with label its final (sixth) digit and the early flag. Its next tied order is 5/2+δ/(6d) in (5/2,27/10). To see the stronger spread requirement, after the first sign all odd roots have spread ≥6d, since the positive even roots before the sign have spread ≥5d/2, the odd scalar agrees below 6d and the carry costs ≥6d. Even roots at indices ≥2 agree through orders below 10d/3. The pre-sign positive odd roots agree through 11d/3, the even scalar has the common cubic there, and the even carry costs at least 4d. In the new units these give 3 and 5/3 respectively. The general T bounds also hold including index zero, by the sign formulas in §1 of arithmetic.md. Applying its equation (2) twice brings the stronger even spread to every index and preserves the odd spread. This justifies the early label.
* For B, after the first three probe signs the T label β is opposite the first sign. Append 0 and either sign a. Equation (4) of arithmetic.md gives the same leading discrepancy after removing (1+aβ) times the cube of the new first series. Indeed the remaining expression is independent of a modulo order 7 in the old units. The sign opposite β is measured by B and gives κ=13/4+δ/(12d), strictly between 16/5 and 10/3. Twice κ is less than 7, so the other sign gives the same κ. These are precisely the two raised return flags with g=0 and g=−1. The latter certifies the next tied sign and zero, including the 16 previously missing continuations under 11111.

The final graph has 5,824 live states and 3,778 omissions at length 18. All 552 newly covered length-18 words come from the 92 stems without padding. Using 200 integer iterations for the positive vector, the minimum and maximum component ratios enclose growth in [2.99988479616456,2.99988479616457). The certified logarithm comparison yields the conditional research bound

    dim_H S_35 > 0.99996504497.

The upper endpoint is for the graph only. The edit potential test of Return-and-entropy-35 gives a cost between 13171126177 and 13171126181 divided by 300000000000000 per digit for this graph. At a state with potential x, take the mean over independent uniform proposals of the smaller of the next potential and one plus the least allowed next potential. The reported integers enclose this operator minus x at every state after scaling. Telescoping proves the optimal average cost bounds. A positive edit cost for this certificate cannot rule out dimension one for the actual tree.

### What returning means

An exact return from every state to graph state zero takes five digits in the worst case. Only 5,708 of the states can do that within four. Yet either 0000 or 1000 reaches a state whose continuation language contains the entire entry language from every state. reset.py checks containment by exhausting pairs of states, following all allowed entry edges and failing on any absent partner. The 27 successful destination states among these choices include zero. Consequently a repeatable construction can always recover all entry options after four digits even if the graph retains extra options. The all-history assertion outside the graph remains open.

Under 00011111 the graph now covers every ternary continuation through 14 more digits. At length 15 it omits 472. Of these 464 next choose 2 immediately after 11111 and eight choose 1. All states can reach an omission. This graph supplies no absolutely safe cylinder.

## 6. What would close the dimension gap?

The hierarchy shows that the cost of monitoring the leading errors at arbitrarily many even coordinates need not grow at all once the spread guard holds. It does not bound how frequently a new guard is needed. A sufficient next theorem is a family of graphs with the four-digit language return and length-L admitted counts 3^(L−o(L)) at unbounded L. Choose among the admitted words, append a repair, and repeat. The same repair can be selected by following the path simulated from the entry, since the actual language includes that entire language. This gives the lower bound log₃(count)/(L+4). Another route is the earlier causal correction criterion with edit densities approaching zero. The present finite graph achieves neither limit.

Promising tests are to follow the eight omissions under 111111 first, transport the spread guard through arbitrary interruptions, determine which higher corrections break agreement after the leading term, replace the 26-zero worst padding estimate by an exact local calculation, and bound the accumulated cost of losing the spread guard.

## Reproduction

Use Python with numpy, a C++17 compiler, GMP and Bash. Run bash verify.sh for the included tables, weighted polynomial checks, graph bound, return and edit checks. GHOST=1 bash verify.sh additionally regenerates the seed and slot-eight controls. REBUILD=1 bash verify.sh regenerates the underlying block system and final digit graph, comparing the full array. The rebuild uses a locally generated intermediate pickle. The base folder includes the inherited graph sources and historical input tables. The checks here rely on the earlier local arithmetic arguments. They do not constitute an independent Lean verification or a direct two-place census of all 4,330 old omissions. The unfinished full formal replay mentioned in the previous note yielded no completed table and is not used.

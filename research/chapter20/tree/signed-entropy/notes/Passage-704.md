# The 704 histories and the cost of an online correction

Exploratory Chapter 20 research. The graph, order tables and integer comparisons are computer-assisted. The application to strict survival assumes the earlier local arithmetic, sign symmetry, tall entrance, rooted pair expansion and early-return arguments. This report contains neither a Lean proof nor a direct two-place replay of all 704 histories. Dimension one remains open.

## 1. Two sets of endings

Use the old universal omissions at length 20 and retain the words with their last zero at position six. Orient the seventh digit to 1 by simultaneous sign reversal. The 36 six-digit starts split into three groups. Twenty-four allow the old eight oriented endings, four allow a second disjoint set of eight, and eight allow both. Thus the total is 2(24·8+4·8+8·16)=704. The oriented incidence matrix has exactly two independent rows because the third row type is the sum of the first two. The complete lists come from group704.py.

### How the local test was extended

In the previous notation B denotes the current first series just after the double zero, X,J the first two after the next digit 1. Write b=ord B. Use z⁶=−X with z³ leading like B, assigning B weight three and z weight one. Put E=J−X². At the oriented start the second coordinate has form z¹²+z¹⁵+kz²⁴+M. Here M is allowed to start earlier than weight 24 when k=0. The marker M is either an error with a lower bound or a series with a known nonzero leading term. The latter can certify a power even without naming its coefficient.

The earlier scalar table coeff6 and the argument of Beyond-48 §1 give the rooted deep inputs. floors7.py propagates slot bounds through the first six digits. The two zeros are essential. In the strong case the second slot before the sign has order at least 4.5b, the positive even roots at least 3b and the positive odd roots at least 4.5b. In the weaker cases with first four-digit reading 14 or 15 the respective bounds are 3.6b, 2.4b and 3.6b. For either case the odd carry into the next even root is above the required truncation by Witt homogeneity. The shift contributes the previous positive odd roots, and replacing −B² by X costs at least the second-slot bound. Thus in the weak case the even root is −z⁶+[i≥2]z⁹+z¹⁰ with error at weight 54/5, and the odd root is J with error at 18. In the strong case use the more precise inputs of Beyond-48. Indeed 4.5b is weight 13.5, above the first even precision 13. The extra first-pair correction for signs 22 is used only in the former double-zero calculation's high-contact range, cases 4–7 below.

|Case|Four-digit start or criterion|k|Marker weight|Words|
|---|---|---:|---:|---:|
|0|Reading 8 or 12 in hl|0|39/2|256|
|1|1101,1102,2201,2202|0|111/5|64|
|2|1212,2121|0|123/7|32|
|3|1222,2111|0|84/5|32|
|4|ck7 with k=0, contact 99/4|0|99/4|64|
|5|ck7 with k=2, contact 99/4|2|99/4|64|
|6|Remaining ck7 with k=0|0|at least 51/2|96|
|7|Remaining ck7 with k=2|2|at least 51/2|96|

For cases 0, 2, 3 use head4.py. In first-reading units let d be the order after four digits and l the order of slot three at the same stop. Here l/d is 9/2, 54/14 or 54/15. Both zeros preserve the first order. Slot three moves to slot one with its leading term intact. In the first zero the slot-two carry costs at least the minimum of 9d and three times the smaller of the old slot-two order and the first carry order, above l. At the second zero the slot-one carry costs at least 5d since the previous slot one costs at least 3d. For the sign change, put Y equal to this pre-sign slot one. Then X=Y−B². The first correction to E−z¹⁵ is 2B²Y. Terms of order 7d or higher and the change from B⁵ to z¹⁵ lie strictly above it. The resulting weight is 6+3l/d. Inputs are independent variables with the tall lower bounds. hl prints the unique monomial for the leading order of slot three. For case 1 and cases 4–7 use checks7.py with prefix7.py. The test is the order of (E−kX⁴)²+X⁵ less the weight 15 of the noncancelling factor. A question mark in ck7 means no term through weight 41, sufficient for the indicated lower bound. At the truncation of 27, omitted second-coordinate errors enter the square at weight at least 42.

verify704.py propagates six sign pairs. fast.py uses a distinguished error name for an exact marker. Only a single winning monomial involving that name alone or the reference alone is accepted. Products compressed to fresh error names cannot pass. Cases 6 and 7 instead use the general remainder test in trials.py and require a reference-only winner. join704.py checks the stored outputs, sign label and 0<5g<4374. All budgets are exclusive and at most 875. The 17 different excesses include 216 on 224 words, 72 on 112, and 729/5 on 24. In the last case 81 copies of the same leading marker contribute. The first four digits there are 1222 or 2111 in the chosen orientation, with d=15 and l=54. The excess is 81(6+3·54/15−15)=729/5.

### Graph

seven04.py adds the early destinations for the selected words at the tall entrance before determinization. There are 634480 reachable subsets. Each has a path of length at most four to a subset containing the entrance. Minimization leaves 11410 states. allproof.py directly walks all 704. after.py checks all entrance omissions against every state.

|Length|Missing at entrance|Missing everywhere|
|---|---:|---:|
|18|736|0|
|19|7632|0|
|20|70940|1232|

The positive-vector interval is [2.99991140097491,2.99991140097492). The conditional lower bound is 0.99997311750. The shortest universally omitted length stays 20. The fixed-graph worst-case obstruction survives.

## 2. Four companions

Among the 80 positive minimal addresses with three extra zeros, allp0 has first reading ten precisely for low-first a a 0 c with a,c in {1,2}. These are 4a+27c. The orders at zero after the first four digits are (10,18,30,54,90,162,270,486). Under three zeros the reading 486 shifts from slot seven to slot four. See ray0. At the entrance R₆=3R₄=1458, so the leading parameter R₆/R₀ is 729/5. All four have the second-place parameter 162. The all-depth continuation uses the previous zero-ray argument. The finite digit criterion is restricted to this census. The 24 new appearances of 729/5 use a different order ratio. Both calculations involve a slot-three order 54 but neither implies a general identification of the observables.

## 3. Multiplication

Use the passing two-parameter zero-ray classes at each place separately. Among products at most 80 with both factors at least two, all three addresses pass for 48 unordered pairs at zero and 31 at one. The product matches a factor in 40 and 22 respectively. At zero the four products 25, 35, 49 and 75 have factor parameters 243/2 on both sides. Their product parameters are 162, 729/5, 243/2 and 162. This rules out a rule based only on the two deficit sequences.

For a sharper test add each factor's residue modulo 3^k and count unordered input classes containing conflicting product parameters. The counts for k=0,1,2,3,4 are 3,5,4,0,0 at zero and 2,2,4,2,0 at one. Counts can increase when a conflicting class splits. At zero, 20 and 29 agree modulo nine and have the same deficit sequence but multiplying by 2 gives 40 and 58 with different parameters. At one, 8 and 35 agree modulo 27 and have identical deficit sequences. Doubling produces 16 and 70 with parameters 162 and 243/2. Thus the minimum low-digit lengths for this particular supplement on these samples are three and four. Four reveals every factor here. This is not a minimal arbitrary encoding claim.

## 4. Comparing repair costs

Take independent uniform ternary input. Reveal blocks of k digits and choose the entire accepted output block before seeing the next input. For terminal cost v, the Bellman operator averages the minimum of Hamming cost plus the terminal value over the 3^k inputs. means.py builds that minimum by backwards induction. The minimum and maximum components of T(v)−v bound average cost per block in the long run by monotonicity and translation invariance. The printed integer bounds use denominator k·3^k·10^13. Rounding is only used to propose v. The arithmetic fits signed 64-bit integers for k≤4. Divide the numerators by the denominator before multiplying by one million.

|Snapshot|One digit|Four digits|
|---|---:|---:|
|column|33.844918|30.553520|
|new|33.826618|30.537084|
|fresh|33.716815|30.438465|
|up|33.695052|30.418919|
|raised|33.689117|30.413588|
|beyond|33.687139|30.411811|
|seven04|33.677466|30.403124|

All successive intervals are disjoint for each block size. These are costs per million for separate fixed block games. They are upper bounds on offline cost, not direct arithmetic failure rates. Snapshot improvements alone do not imply convergence to zero.

## 5. From a carry process to entropy

Here is a stronger criterion requiring only a causal policy. For a length-n prefix tree of certified outputs let c be the smallest expected fraction of edits made online, seeing one iid uniform digit at a time. Let h=ln 3−ln(number of certified words)/n. Then

    h/(2 ln 2) ≤ c ≤ sqrt(h/2).

For the lower bound choose a deterministic optimal policy, which exists by finite backwards induction. Condition on the entire earlier input. The next output is a function on three symbols. A permutation has zero entropy deficit. A two-valued function loses (2/3)ln 2 and changes at least one of three inputs. A constant loses ln 3 and changes two of three. In every case the deficit is at most 2 ln 2 times the edit probability. Conditioning on output history alone can only increase entropy. Sum and use the support bound. For the upper bound use the sequential maximal coupling from Beyond-48. This coupling is causal because it only needs the previously generated output and the new input. Randomization cannot improve the finite minimum.

Consequently a sequence of causal policies with vanishing mean edit rate would suffice, with the common entrance and sublinear returns, to prove dimension one. An equivalent sufficient test is vanishing expected density of visits to nodes where the policy merges two or more symbols, provided it passes through unchanged elsewhere. An optimal policy may fix every digit in its image by choosing a minimum-cost continuation and preferring unchanged digits on ties. Thus the relevant arithmetic event is loss of distinct continuations, not merely a request for additional precision.

For the current graph tb7.py checks the weighted inequality at s=5/2 with ratio 3022854684661/3022672762674. As in Beyond-48 this bounds the base-three counting exponent for histories requiring at least one offline edit per 10000 digits by less than 0.9999714. The fixed graph still has positive edit density. No uniform estimate for the arithmetic loss events across growing certificates has been established.

## Reproduction

Run bash replay704.sh in the extracted directory with Python and NumPy. The default checks stored local tables, the graph, products and new cost intervals. DEEP=1 recomputes symbolic tables, the graph and the seven cost comparisons. LOCAL=1 regenerates the formal prefix and actual ray measurements with C++17 and GMP. Earlier source data and reports are included for context.

# How much of a factor survives multiplication?

[Chapter 20](../README.md) · [Current checks and coverage](../CHECKS.md) · Historical research note

Witt Carry Atlas · Four ternary digits · Research note

## The experiment

For x from 0 to 80, use its four ordinary ternary digits, low first, keeping zeros. For ordinary products keep all higher digits beyond four. For the modular experiment take the residue modulo 81 at width four. A separate control uses shortest representations (zero has one digit). For a word w of length n take the Witt coordinate $A_w=((1,w,0)+[t])_{n+1}$. The local orders at $0,-1,1$ are $(d,d,e)$ by reflection. A stop with orders $(D,D,E)$ passes if $De=dE$, with label $D/d$. This also covers the case e=0. Append letters to the right in reading order. The future order compares labels at each stop independently. Strict paths in the last section require simultaneous success at every prefix.

## 1. A product needs all four trits

Define $B(a,b)$ to be one when the product passes on appending the single digit 1, zero otherwise. Suppose a summary of a is sent before b is known. For ordinary multiplication at minimum width four, all 81 rows restricted to partners 2 through 80 are different. The same holds for multiplication modulo 81. If two summaries coincided, the decoder would have to give the same answer in both rows for every partner. Hence the minimum number of states is **81**, or exactly four ternary digits. Sending the factor attains this minimum for any future query, with unrestricted computation and the width convention known.

This lower bound concerns a separate summary of each factor with arbitrary partners. It does not apply to the cost of answering one already specified pair, or to unbounded input lengths. Once a partner has been fixed, the yes/no answer requires just a bit. A supplied future class with c members needs c distinct supplementary states within that class.

### Fixed and adaptive measurements

Ask the same yes/no question for several partners. The following fixed lists are optimal over partners 2 through 80.

| Products | Partners in order | Fixed questions | Adaptive worst case |
|---|---|---:|---:|
| Ordinary, minimum four digits | 3, 15, 17, 25, 41, 46, 55, 56 | 8 | 7 |
| Modulo 81 | 2, 3, 4, 5, 19, 25, 32, 43 | 8 | 7 |

For the ordinary list, 4 gives 11001100, 16 gives 01101101, 5 gives 10000010, 7 gives 10100000, 35 gives 01110001, and 58 gives 01001011. Thus the first ordinary test alone separates 4 from 16, and the third separates 5 from 7.

The C++ search enumerates increasing lists of seven partners. After each question it discards singleton cells. With k questions left, any cell of size greater than $2^k$ proves infeasibility. No seven-partner list succeeds. The two supplied decision trees adapt the next partner to the preceding answers and identify all 81 inputs in at most seven questions. Six permit only 64 outcomes. For example, in the ordinary tree 35 follows partners 13, 3, 7, 11, 2, 4, 5 with answers 0010010.

If the observable includes both pass and multiplier for all three possible next digits, just four fixed partners suffice for ordinary products (2, 3, 34, 79), five for modular products (2, 3, 4, 7, 23). These minima follow by direct subset search using collision masks. A different optimum of four partners (2, 34, 40, 52) works with shortest representations. In that last convention a single digit 1 yields only 79 distinct rows across partners 2 through 80. Taking all three pass bits restores 81.

### Arithmetic Tensor Geometry

Over the ternary field the 81 by 81 scalar matrix B has rank 80 for ordinary products and 57 for modular products. The ordinary zero row and column vanish, so the entire positive-factor submatrix is invertible. The rank for digit 2 is 80 and 59 respectively. For the one-hot answer tensor encoding both pass and fail on digit 1, the ranks across factor versus (partner, answer) are 81 and 58. The constant vector is added to the span. These are linear cut ranks, different from counts of distinguishable inputs. In both experiments the nonlinear factor summary needs exactly four trits.

### A structural explanation modulo 81

It even suffices to use partners prime to 3. For each nonzero a, write $a=3^k u$ with u a unit modulo $q=3^{4-k}$. Multiplication by a unit rotates the list of passing residues in that layer. The counts of passes over the 54 units modulo 81 are 26, 33, 18 and 27 for k from 0 through 3, and zero for the zero factor. Thus the pass count alone determines k. Within a layer, two rows could agree only if their ratio preserved the passing set.

Every nontrivial subgroup of the units contains an element of order two or three since the group has size $2·3^{3-k}$. The element of order two is −1. The order-three elements, when present, are $1±q/3$ by expanding the cube of a unit congruent to 1 modulo 3. It suffices to test the first generator. The table gives one pair of unit parts with opposite pass bits for each symmetry.

| q | Negation | Multiplication by 1+q/3 |
|---:|---|---|
| 81 | 1, 80 | 1, 28 |
| 27 | 1, 26 | 5, 23 |
| 9 | 1, 8 | 1, 4 |
| 3 | 1, 2 | — |

These witnesses rule out every nontrivial symmetry. The 54-unit row signature identifies the factor, and even deleting partner 1 leaves all signatures distinct by direct check. Only the small pass table is specific to Witt carries in this argument.

## 2. The square

Through twelve additional digits, 4 passes 715,043 of the 797,161 stops including the empty word. All 715,043 are matched by 16 at the same multiplier. Seed 16 passes 747,179 stops in total, giving 32,136 additional futures. At lengths exactly eleven and twelve the separate pass counts are (160,585, 166,871) and (475,241, 497,403) for (4,16). The depth-ten overlap was checked against the earlier square table. This extends the conjecture by two levels. Unrestricted inclusion remains open.

The first extra future of 16 is 1212. The two independent orders for 4 change from (5,12) to (70,162), giving ratios 14 and 13.5. For 16 the change from (6,8) to (84,112) gives 14 at both places. There is no inheritance of the order under arbitrary further multiplication. For example the partner 3 gives a pass on digit 1 for 12 and a failure for 48.

### A shared infinite family

The reason these words agree on many extensions can be made precise. Use the residual and weight bounds in Witt-memory.md, Witt-gold.md and section 7 of Witt-tensor.md. Write $q=3^h$. At positive odd and positive even indices $2h+1,2h+2$ the entries below are lower bounds in units of q, at the stated seed before any new digits.

| Word | Place | First order | Odd | Even |
|---|---|---:|---:|---:|
| 1100 (4) | 0 | 5 | 15 | 36 |
| 1100 | 1 | 12 | 36 | 54 |
| 1210 (16) | 0 | 6 | 18 | 36 |
| 1210 | 1 | 8 | 18 | 36 |

At zero, 11 and 12 have positive bounds (6,12) and first orders 5 and 4. Shift twice with 00 or with 10. The intermediate orders are 5 and 6. At one the variable residual after 110 has bounds (18,36) and order 12 by the earlier constant-carry calculation. After 12 the bounds are (6,12) with order 4, then 121 has order 8. These first orders can also be read from the small exact tables. At each step shift the odd/even pair (u,v) to (v,3u). For a sign take minima with (4d,6d), and include the carry bounds from three times the preceding input order, starting at min(u,2d) for signs or min(u,d) for zero. This gives the table. Reflection supplies the third place.

All four rows have $u>2d$ and $v≥4.5d$. An additional zero preserves the first order and gives Z, whose bounds are $(3d,4.5d)$. A further zero gives plus. So both seeds admit the same continuation graph after 00. In particular, starting after that reset, concatenate arbitrary choices of 0, 100 and 200. Each sign followed by two zeros returns to plus and doubles the orders, and a single zero keeps them fixed. This proves simultaneous scaling at every prefix of an infinite branching family. It does not assert equality on arbitrary words. The initial zeros also explain why the shortest representations need separate treatment.

### Is this a special property of squaring?

It is specific to the domain of the original search. Of 108 unordered products with both factors at least two and product at most 80, only 4 × 4 inherits both through depth ten. Eight inherit exactly one and 99 neither. Yet among all 79 ordinary squares of 2 through 80, allowing products above 80, 29 inherit through depth six. Only 4 survives among bases 2 through 27 at that horizon. Finite survival includes cases with few or no nonempty requirements.

Even within the depth-ten class {4,10,17,23}, the other three ordinary squares 100, 289 and 529 already lose their factor's doubling on digit 1. Multiplying 4 by its classmate 10 gives 40, which loses their shared extension 0. Multiplying 16 by 4 gives 64, which loses the common doubling on 1. This rules out an explanation based only on being a square, on the future class alone, or on closure under powers of 4.

For all 3,160 unordered pairs 2 through 80, the depth-six inheritance counts (both, one, neither) are (879,1236,1045) for shortest words, (437,1185,1538) for minimum width four, and (266,1131,1763) for reduction modulo 81. These horizons are shorter because large products consume more digits in the table.

## 3. The finite order

The tenth round evaluated 88,573 stops per seed, 7,174,413 profiles. The entire nine-digit table matches byte for byte. The class count rises from 52 to 54, the direct links from 59 to 64. There are 565 comparable and 866 incomparable pairs of distinct classes. Height remains 13 and width 19. Thirteen previously surviving ordered inclusions disappear. Two classes split.

* {1,5,7} becomes {5,7} below {1}. On 1221111112 the seed 1 scales by 411 while the others fail.
* {13,26} becomes {13} below {26}. On 1220102011 the seed 26 scales by 183 while 13 fails.

The new diagram shows an intermediate class between 4 and 16. It is 22. The witness for 22 above 4 is 1212 at factor 14. The witness for 16 above 22 is 110111 at factor 36. The class of 5 and 7 also sits immediately above 22. The class {35,58} remains immediately below {31,62}, with 52,561 versus 52,649 successful stops. At depth ten there are 88 additional labelled stops in the upper class. The largest class still contains seven elements, so providing the class in advance reduces the worst-case supplementary memory to two trits.


In a universe of 81 fixed seeds, the inclusion relation must eventually stabilize. Each of the 6,480 off-diagonal comparisons can be lost only once, and every loss has a finite shortest witness. Taking the maximum over the finitely many losses gives a stabilization depth, without computing it. The open question is its value and an effective test for the surviving comparisons. Equality of the class count in two successive rounds cannot certify it. Depths four and five both had 37 classes, followed by 40 at six.

The product test settles an associated infinite question now. Any equivalence respecting multiplication and preserving all future observations must be the identity on these 81 inputs for the modular experiment. Indeed one-step pass observations after multiplication already separate every pair. For ordinary products the same argument gives separation by external partners, although products can leave the 81-element set.

## 4. The gold cells and the limit of the old rules

The earlier return proof puts a copy of the plus continuation graph in every one of the 42,083 depth-eleven gold cells. Here are improved Hausdorff dimension bounds in the ternary address metric. A checkpoint path may skip one check between successful stops. Use the same opening and seeds as in Witt-gold.md.

| Family | Previous lower bound | Upper bound on old graph method at arbitrary precision | New lower bound |
|---|---:|---:|---:|
| Strict | 0.97601152 | 0.97605649 | 0.97676810 |
| Checkpoint | 0.99335920 | 0.99337844 | 0.99342328 |

The middle column is **not** an upper bound on the true dimension. It quantifies how much of the true tree the previous transition rules can certify. The new lower bounds exceed those ceilings. In particular every strict gold cell has Hausdorff dimension at least 0.97676810 and Assouad dimension exactly one by the earlier padding argument applied after returning to Z. Equality of their Hausdorff dimensions and the question of full Hausdorff dimension remain open.

### Why increasing the old precision cannot suffice

Use the graph in boundary.py. In R, M and N keep only the first five coefficient pairs of p. Prior to hitting that length, follow the old graph exactly. Once the truncated list has length five, keep this length even when trailing entries are zero. Subsequent updates are triangular, so no discarded entry can affect these five pairs. If the lower component has a visible nonzero term, its first index still determines the transition. When it is entirely zero and the cap has been reached, **always** allow the 'new' branch and give it the placeholder factor 5/2. The secondary test on u is then unnecessary.

To check the domination, the true hidden first index, if any, is at least five. Its resulting Gnew label cannot be 14/3, the only special numerical comparison later in Inew. The secondary test gives 5/2, which also has no such exception. An unresolved checkpoint N can be followed by a sign, still allowed in the optimistic graph. A zero after an unresolved N was already excluded. The special return cases occur on entry with a fresh one-pair list. Thus every path allowed at any larger precision projects to a path here, ignoring multiplier values. Smaller caps can only discard evidence in the same comparison. This construction also bounds the untruncated old rules. It does not include the new memory below.

### A missing distinction between two ways of reaching plus

Remember specifically when a zero has just been taken from Z. Use its new first coordinate X and measure orders in units of its order. The next four coordinates have orders at least 4.5, 9, 13.5 and 27 by shifting the Z tail and bounding carries. If the next sign is a, the following stops have exact factors relative to X, with b the opposite sign.

| Word | a | a0 | a0b | a0bb | a0bb0 | a0aa | a0aa0 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Factor | 2 | 2 | 4 | 13 | 12 | 12 | 13 |

Thus 1022 and 2011 expose a factor 13 before dropping to 12. The paths 10110 and 20220 expose 13 one step later. These statements require the indicated history. The earlier test of 01022 from the original seeds fails.

Here is the error estimate that permits reuse at arbitrary depths. Compare the actual state with the formal vector [X]. After the sign the first four coordinate differences have orders at least 4.5, 8.5, 13.5, 18. For index one use the carry $-uv(u+v)$ with orders at least 4.5 and 2. For index two, each lower carry containing a shifted variable costs at least 13.5 by weights 1 and 3, using the bounds 4.5 and 9 on shifted inputs and 2 and 4 on scalar inputs. At index three the lowest possible cost per weight is 6/9. After the following zero the state (Y,J,K,...) differs from the corresponding formal state in orders at least 4.5, 10.5, 18. Indeed the correction to J is a product of the first two entries and their sum, and the carry to K costs at least 18.

Now $v(Y)=2$ and $J=Y^3+O(8)$ by the return lemma of Witt-gold.md, with O denoting local order at least its argument. For either repeated sign c, the earlier tied-pair formula sharpened by integral weights gives

$$W_0=K+Y^2(Y^3-J)-cJ^2+O(14).$$

The omitted scalar powers start at degree seven in Y and the carry into the intermediate first positive entry costs at least 6+4+4. The displayed terms agree with their formal counterparts through order 13. In particular cubing in characteristic three gives an error of at least 13.5 in the cube, and the error in the squared prefactor multiplies a term of order at least eight. The next coordinate $W_1=-cY^6+O(16)$ follows from the odd-coordinate expansion in Witt-gold.md, and has the same agreement. Therefore both the stop and its zero child agree through order 13 with the formal calculation. The short formal orders are supplied in the replay. Negating the formal input and all signs negates the residual and preserves orders.

For the late case the next zero returns to the old G-late state at order 12. For the fragile case the zero gives first order 13 with odd and positive even bounds at least 24q and 36q by the same shift and carry estimates as in the earlier G proof. The next two zeros preserve 13 and yield successive bounds (36,72) and (39,108), sufficient for plain Z. The improved graph conservatively requires those two zeros on this route. The checkpoint variant keeps the existing late rule.

### Numerical certificate

For adjacency M use $v=M^{96}\mathbf1$ and compute all ratios $(Mv)_i/v_i$ as fractions. The upper graph uses the maximum and the lower graph the minimum. Convert growth to dimension by taking logarithms to base three. The lower inequality holds from every state by assigning transition probabilities proportional to the destination weights, giving the same cylinder mass bound in each returned copy. The graph state counts at cap five are 64,634 and 64,912 for the optimistic strict and checkpoint variants, and 64,244 and 64,925 for their improved counterparts. The exact integer recursions and the independent ghost-table comparisons are included.

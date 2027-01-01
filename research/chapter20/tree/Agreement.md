# What two numbers make 35?

Independent field notes • the agreement experiment

Start with 35. Write it in ternary, most significant digit first, as 1022. Now try a different experiment. Append 002 on the **right**, making 1022002, or 947. Put that number beside 1000001, or 730. Ask the same question of each. If their answers are scales, keep the answer only when both give exactly the same scale.

For every extension through ten digits, what survives is precisely the future of 35.

## The experiment

The original four-digit seed is retained as a four-digit seed. Each parent has seven digits. Atlas words in the rest of this note run low first. Extensions are identical words added at the high end, preserving zeros. For a length-n word w the response is Witt coordinate n+1 of ((1,w,0)+[t]). Write D and E for its orders at zero and one. Reflection supplies the order at −1. With initial orders d,e, an extension succeeds when De = Ed. Its multiplier is D/d. This criterion also handles e = 0 in shorter seeds. Lₓ(h) consists of all successful (extension, multiplier) pairs of length at most h, including the empty word. The parent relation here is inclusion in these sets. Proper parents must both strictly contain the target. Intersections ignore shared failures. An isolated failure does not veto a later success.

## A finite result with a width threshold

For h = 10 and consequently at every shorter horizon,

| Four-digit x | Seven-digit parent 1 | Seven-digit parent 2 | Agreements | Disagreements |
|---:|---:|---:|---:|---:|
| 31 | 730 | 839 | 52,649 | 35,924 |
| 35 | 730 | 947 | 52,561 | 36,012 |
| 58 | 730 | 1,568 | 52,561 | 36,012 |
| 62 | 730 | 1,676 | 52,649 | 35,924 |

The parents are 3⁶+1 and 27x+2. They succeed individually on **every** one of the 88,573 words. Their two profiles have the forms (4r,12r) and (20s,20s). Throughout the table, s = Dₓ/10 exactly. Thus the second parent takes just one local order of the original seed and expresses its scale at both places. The first parent functions as a common comparison. It is not generally Eₓ/e. For 35 on the word 1 it gives 5/2 while the scale at one is 15/4.

Here are selected comparisons for 35.

| Word | 730 | 947 | Scale at 0 for 35 | Scale at 1 for 35 |
|---|---:|---:|---:|---:|
| 1 | 5/2 | 9/5 | 9/5 | 15/4 |
| 11 | 3 | 3 | 3 | 3 |
| 01212 | 14 | 14 | 14 | 14 |
| 101212 | 27 | 126/5 | 126/5 | 27 |
| 10111221 | 81 | 414/5 | 414/5 | 81 |

The last row is where 31 and 35 part company. The parent of 31 gives 81. The parent of 58 gives 408/5. The parent of 62 gives 81. So 35 and 58 can have the same agreement set while disagreeing in how far they miss.

### Why leave the 81 numbers?

At depths 1–5 the pair 27 and 39 works. At depth six, all proper supersets among the four-digit seeds include the label (101212,27), which 35 lacks. No proper intersection works there. At depth eight a different obstruction applies even when mixing widths.

| Width | Number of proper supersets of L₃₅(8) |
|---:|---:|
| 1 | 0 |
| 2 | 2 |
| 3 | 4 |
| 4 | 24 |
| 5 | 56 |
| 6 | 245 |

Every one of these 331 parents contains (10111221,81). So even intersecting **all** of them leaves an unwanted answer. Seven is the minimum maximum width at depth eight. The certificate concerns strict containment at that horizon. A seed equal at eight could split later. Within four digits no proper intersection works at any depth from six through twelve. For depths 11 and 12 this follows because the only possible equal alternative at ten, 58, still agrees with 35 through twelve. All other possible proper supersets already share the forbidden answer at eight. An all-depth version would have to include 58 if it ever becomes a proper superset.

### How the formula surfaced

The wider search used descendants of the four-digit order table. For a j-digit extension prefix, use its orders as the new starting orders, and renormalize on the remaining 10−j digits. At width seven there were 105 pairs of distinct strict parent profiles producing 35 at depth seven. The first pair tested, 730 and 839, followed 31 through depths eight and nine instead. Among the seven-digit seeds, the four whose entire multiplier functions reproduced the scale at zero of 35 through depth seven were 839, 947, 1568 and 1676. Removing the low-first prefix 200 gives exactly the four familiar seeds. The depth-ten calculation then checked all four lifts directly. At depth seven the same recipe works for 33 of the 81 seeds. It is selective.

Eight targeted words of length eleven also passed the four identities and the local-order test. These were the four failures of the shifted-factor construction below and their sign reversals. This is a targeted check only. The unrestricted identity is a conjecture. The next proof question is whether prefix 200 copies the local residual at zero up to a doubling of order, or whether it preserves only a finite initial segment.

## Agreement inside the 81

At depth ten there are 54 future classes. Among 866 incomparable pairs, 162 have their literal intersection represented by a class and 287 have a greatest lower bound. Only 10 have a least upper bound, with no literal unions among those 10. There are 851 pairs without any upper bound. Thus this finite order is not a lattice.

There is an exact dual form of agreement. Define U(x) as all seeds whose futures contain Lₓ. Through the horizons 2–10, U(45) ∩ U(63) = U(35). Equivalently, [35] is the join of [45] and [63]. At ten it is the only incomparable class pair with join [35]. Each contains 41,085 labels, with 31,405 shared. Their union contains 50,765. The smallest available common future has 52,561. One of the 1,796 extra labels is (01212,14).

The numbers are 9·5 and 9·7. We tried all 667 triples with 2 ≤ a < b, ab ≤ 80, k ≥ 1 and kb ≤ 80. We required the classes of ka and kb to be incomparable with join [ab]. Only (5,7,9) worked. This search was exploratory and used ordinary products.

**At depth eleven the join ceases to exist.** The four witnesses are 11010220112, 11010220122, 11010220211 and 11010220221. On the first, 45 moves from (4,18) to (972,4374), a scale of 243. Seed 35 moves from (10,8) to (2286,1872), a failure. Of the 26 numerical upper bounds still possible at ten, 16 give 234 and 10 fail. No one gives 243. An upper bound at any later depth would have to be among those 26, a contradiction. This is a permanent exclusion inside the four-digit universe. The seven-digit parents on this same word give 234 and 1143/5, correctly disagreeing.

## Why 13, 28 and 77?

In this separate experiment, a probe p means multiply by p, keep overflow with at least four ternary digits, append 1, and report only success or failure. The future class at depth ten is known. Each probe separates certain pairs still confused by that class. Of 79,079 triples from partners 2…80, exactly one covers all 55 pairs.

| Keep | Unresolved pairs | Only possible third probe |
|---|---:|---:|
| 28 and 77 | 10 | 13 |
| 13 and 77 | 6 | 28 |
| 13 and 28 | 9 | 77 |

Searching all subsets of the 16 nonsingleton classes gives a **unique smallest collection of whole classes** already forcing that triple. Their representatives are 4, 5, 9, 44, 45 and 59. The five classes other than 4 in this list are individually indispensable even with every other class present. The class of 4 finishes the job when combined with those five. The classes represented by 44 and 45 are exactly the two sides of the shifted-factor join. The class of 35 itself is dispensable. This gives a combinatorial explanation of uniqueness. A closed digit explanation remains open.

## Are a number's own factors good observers?

Among 31 composite seeds in nonsingleton classes, probe with all proper divisors greater than one, holding that list fixed when testing each rival. Pass bits identify 22. Retaining the multiplier, with a common failure symbol, identifies 24. For comparison, choosing the same number of distinct random partners for each seed gives expected counts 20.2524 and 26.7208 by inclusion-exclusion over rival collision sets. These are descriptive comparisons, with no general advantage proved.

The factors of 35 distinguish it from 58. The factors of 58, namely 2 and 29, fail on both candidates. Even the extra multiplier information cannot help those two probes. The observer experiment supplies the candidate's own probe list in advance. It is not a blind identification protocol.

## How memory changes the gold regions

The joint tree for 31,35,58,62 requires the four labels to coincide. Strict paths pass at every prefix. Checkpoint paths can skip a single check between successes. Diameter at depth n is 3⁻ⁿ. The new rule remembers the history after a zero from Z and then a0aa0, for a sign a. In particular it admits both signs immediately after this pattern. The old graph forced a zero.

| Tree | Previous rule family optimistic upper | New lower | New states |
|---|---:|---:|---:|
| Strict | 0.97836015 | 0.97857456 | 64,247 |
| Checkpoint | 0.99351521 | 0.99384105 | 64,928 |

The comparisons are strict. The upper bounds concern the previous rules with optimistic truncation, **not** the full trees. At depth through twelve the numbers of predicted, checked noninitial labels rise from 169,679 to 170,359 and from 230,035 to 230,787. No predicted multiplier failed. The integer graph inequalities are verified. The following extension of the residual argument is a research proof, without Lean verification.

### Why both signs are available

Use the notation of the bundled background review and Witt-gold.md. A triple (d,u,v) gives the first order and bounds uq,vq on indices 2h+1,2h+2, q=3ʰ. In units of the first order immediately after the reset, let Y be the first coordinate after a0 and U,W the two subsequent sign states. The degree-13 calculation gives W₀ of order 12, W₁ of order 12, and G₀ = W₀+W₁ of order 13 after the zero. Positive evens of W exceed 24q and odds start at 12q.

We need one stronger inequality, v(W₂)>26. At Y the first order is 2, coordinate 1 has order at least 6, and coordinate 4 at least 27 by the reset and shift bounds. Thus U₀ = −aY² + O(6). The scalar expansion gives U₃ = aY¹² + O(27). Indeed D₃(Y) has no degree 13 term, and the lower input orders 4,8,12 with weights 1,3,9 make carries of weight 27 cost at least 36. In W₂ the shifted U₃ meets D₂(U₀) = −aU₀⁶ + O(40). Cubing in characteristic three gives U₀⁶ = Y¹² + O(30). The weight-nine lower carries cost at least 36 from input bounds 8,12. The two leading terms therefore cancel. Only this first positive even index needs the improvement.

Now G₁ exceeds 26 and G₂ starts at 36 by the shift of W₃, while the uniform bounds are (13,24,36). A sign gives (26,36,72) with first odd order exactly 36. A second sign gives (36,72,108) and zero returns to Z. If the first sign is followed by a zero the triple is (26,72,108). If instead one starts from G with zero, the triple is (13,36,72). Both latter triples have u > 8d/3 and v > 4d. A sign therefore reaches the ordinary strengthened T state by strict dominance of the scalar terms in the even and odd expansions. A zero gives Z. These are the added transitions in richer.py and fuller.py.

The graph audit uses M⁹⁶ applied to the all-ones vector and exact componentwise comparisons, then rational logarithm bounds. The earlier optimistic truncation argument and the mass distribution proof are in the background review. More history has again beaten a ceiling. Convergence of such finite rule families to the full dimension is open.

A complementary exact characterization is available without assuming convergence of the graphs. For each s, compute the minimum cost of covering all surviving paths to depth N. Give a depth-N live vertex cost 1 in its own units, a dead one 0, and propagate min(1, 3⁻ˢ times the sum of child costs). The decreasing limit at the root is cylinder Hausdorff content by compactness and finite branching. A positive limit gives a dimension lower bound s, a zero limit an upper bound s. Finite values alone cannot certify positivity. One can freeze the first m levels against early covers and then send m to infinity for Hausdorff measure. This supplies an independent target against which future finite descriptions can be judged.

## Replay

Run `bash replay.sh` inside the unpacked directory with Python 3 and NumPy. Node, when present, checks the 40 explorer states with a simulated document. The default replay uses included order tables, verifies the finite comparisons, and recomputes the integer graph inequalities. The optional `full` argument recompiles the main new tables and targeted witnesses with GNU C++, OpenMP and GMP on 64-bit Linux. Earlier tables d10, w1–w3, r12, the binary product matrices and preliminary parent tables are inputs. The new table ten lists words followed by order pairs in the order 730,947,839,1568,1676. A dash denotes the empty word. The background notes record earlier results and refer to other historical files.

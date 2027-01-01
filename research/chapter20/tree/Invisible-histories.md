# What remains after the polynomial vanishes?

Research notes. The arguments use the local lemmas in the enclosed earlier notes. The finite verifications are integral ghost calculations and exact finite graph checks. None of the new results is Lean-verified.

## 1. An experiment that separates three layers

Use extension order, reading low digits first. The formal input is [X]. For n≥0 take

    H_n = 1 (2211)^n 21111211

and follow it by 00 and either W=12221112 or 12222112. At the end of H_n write d for the order of the first residual coordinate X, J for the second coordinate, and T=J+X². Here β=−1. The polynomial pair is always (1−z+z²,−z(1−z+z²)). After n≥1 the full endpoint vectors c and d of Witt-tensor §5 both vanish. See Eight-and-zero for the fixed loop and the endpoint recurrence. Define

    m = ord(T³ + X⁷),        δ = m − 15d/2.

| n | d | m | δ | Output order after 00W |
|---:|---:|---:|---:|---:|
| 0 | 162 | 1215 | 0 | 23571 |
| 1 | 1458 | 10989 | 54 | 212193 |
| 2 | 13122 | 98469 | 54 | 1909305 |

The last entry is calculated by 138d+m from the measured residual, subject to the arithmetic check in the replay. The first two were also evaluated by direct full ghosts. Thus the normalized order changes even between n=1 and n=2 where the endpoint data are identical. The constant absolute excess 54 for all n≥1 is a conjecture based on two observations.

### Why the residual suffices

The two-zero expansion in Zero-and-89, odd.py, uses the integer lower weights 1,2,3,6,9 on X,J,K,L,M. Terms omitted above 6.5 have weight at least 7. For the formal input and for the high-contact entry the rooted spread lemma in Conservation gives ord(K−X³)≥5d after at least five signs. Its proof uses shifted odd orders above 10/3 and positive even orders at least 6, satisfied here. Also L=βX⁶+O(7) in X units by the interior expansion. At matched orientation the contact after 00 is X⁴T+O(7). The new first coordinate differs from X at order at least 2 and the second begins at 5. By the W identity in Minimum, when ord T≥7d/3 the result is

    X^138(T³+X⁷) + O(146).

Indeed the contact error is cubed, the replacement in the 145th power costs at least one, and the other omitted term has order at least 141+5. For all rows m<8d and the leading order is exact. This also applies to the two nine-sign histories 121121112 and 121121212. Their column is (1,−z), both endpoint vectors vanish, d=162 and m=1216. Both W tests give 23572, just one beyond the boundary. These are observations of a terminal test. Strict survival is a separate question.

## 2. Entropy of exact invisible histories

Here is an exponential estimate, as opposed to taking the limit at one fixed polynomial precision at a time. Use any initial sign state and rational slope. Choose n independent uniform sign pairs. For any fixed rational target R over F₃(z), the probability of landing exactly at R is at most

    3 ρ^floor(n/4),      ρ = 1 − 39(3−2√2)/256 < 0.974.

One can choose a different target for each final sign state. In particular the estimate covers P₂+zP₁=0 and the smaller event where the boundary correction also vanishes. It implies a limsup counting entropy below 0.995224 bits per sign, versus 1 for unrestricted signs. It does not cover a growing list of targets without the corresponding union cost.

### A proof using three matrices at a time

For a pair a,c of signs, put b=β−a, l=a−cb² and multiply the column by I+z(1,b)ᵀ(l,cb), setting β to b. Each determinant is 1+az. On the rational projective line every such matrix induces a permutation. Take three equal-length words from a common state to a common state. Suppose their matrices T_i at some common z₀ have rank one, three distinct image lines and three distinct kernel lines. For example at initial state 1 and z₀=2, the words 112121,211122,221221 all end at 2. The specialized matrices in row order are (0,0,0,2), (2,1,0,0), (1,0,2,0).

The sum of their three permutation operators on square-summable functions has norm at most 2√2. Here are details of the group and graph arguments.

Join each input point to its three output points on a separate copy of the line, retaining parallel edges. A reduced walk alternates matrices and their inverses, never repeating a label on adjacent steps. Replace inverses by adjugates. At z₀ each adjacent product stays rank one, since the relevant image lines or kernel lines differ. The entire product stays nonzero of rank one by factoring into columns and rows. Thus a nonempty reduced closed label word cannot act as the identity projective matrix, which would specialize to a scalar or zero.

In particular the fundamental group of each component injects, up to reversal of multiplication, into the stabilizer of its base point. The stabilizer is conjugate to upper triangular matrices and is solvable. A graph with two independent cycles would contain a free subgroup of rank two by contracting a spanning tree. This contradicts solvability, since the free group on two generators surjects onto the nonsolvable alternating group on five letters. Thus each component is a tree or has just one cycle. Orient edges away from the cycle, orienting the cycle consistently, or away from a chosen end of a tree. Each vertex has one incoming edge and two outgoing. Summing 2|uv| ≤ |u|²/√2 + √2 |v|² along directed edges gives the bound 2√2 for adjacency and hence for the bipartite operator.

### Finite packing and iteration

Let q be the maximum of the three statewise ℓ² norms of the current joint probability masses. For any specified output state, each of the 256 length-eight sign words has exactly one input state, since state changes are translations. The finite enumeration bound.py partitions part of this list into disjoint qualifying triples. For output states 0,1,2 it obtains 48,39,43 respectively. It tests both specializations, checks nonzero rank one, and takes the first available triple of distinct images and kernels repeatedly. A triple costs at most 2√2 q, a singleton at most q. Divide by 256. Thus four pairs contract the maximum by ρ. Remaining single pairs cannot increase it. Bound an individual mass by its ℓ² norm and sum over the three terminal states. This proves the claim.

In the census for first sign 1, ending β nonzero, the counts for exact target −z and for that target with vanishing endpoint correction are as follows. Denominators include all choices after the initial sign.

| Sign length | Choices | Exact | Also invisible at boundary |
|---:|---:|---:|---:|
| 9 | 256 | 4 | 2 |
| 11 | 1024 | 4 | 0 |
| 13 | 4096 | 56 | 40 |
| 15 | 16384 | 120 | 104 |
| 17 | 65536 | 472 | 426 |

The distinction matters. An event can be exponentially rare unconditionally and still dominate among paths selected for exceptional contact.

## 3. What transfers to 35

For a high-contact entry compare with the formal residual having the very same first coordinate. The lower bounds on the odd and following even slots are 4.5Q and 9Q, Q=3^h, in initial units. The first positive slot is above 5. The following precision argument transfers the two new nine-sign tests.

At an odd sign length, use current first order d, and say the two residuals differ by at least (1+e)Qd and (2+e)Qd at slots 2h,2h+1. After one sign we can take e=1.1. The shifted inputs are at least 4.5Q and 9Q in old units. Carries into even slots have order at least 4.2Q and into odd slots at least 6.2Q. To check this last refinement use homogeneity. For even output 2h the closest lower slot costs at least 4Q/3 per third of the weight, and all earlier ones cost at least 6Q per full weight. If any earlier variable occurs it consumes at least a third in aggregate by divisibility. Otherwise one closest variable must be shifted, costing at least 3Q. For odd output 2h+1 the corresponding cheapest full cost is 6Q, the earlier costs at least 12Q and a shifted closest variable costs at least 4.5Q. The first order doubles.

Each pair of signs then permits the update

    e' = min(3e,1+e)/3.

Here are details for the range 0.5<e≤1.1. In old units, suppress the Q factors. After one sign of the pair, even and odd lower orders are 2 and 3. Their differences have bounds 2+e and 3+t where t=min(3e,1+e). The scalar even leading power 2Q gains eQ by Frobenius. The next possible power 3Q gains the same, then the scalar gap to 10Q/3 suffices. For the odd scalar use 4Q,5Q and the gap to 6Q as in Conservation. The shifts give 2+e and 3+3e. Odd carries begin at 6. Even carries begin at 3, which suffices unless e>1. In that case a monomial entirely in the closest lower slot gains at least one third of t by differencing, and any earlier input forces at least one third of the weight at full cost ≥6 instead of 3. After the second sign, shifts give 3+t and 6+3e. Scalar bounds give 4+e and 8+e by the same leading-power argument, and carries begin at 6 and 9. The first order triples. This proves the update.

After four pairs e=1/2+0.6/81 > 1/2+1/162. Thus T³ differs by at least (6+3e)d and X⁷ by at least (7+e)d. Both exceed the required order (7.5+1/162)d. Hence 23572 is universal at these entries, as is 23571 for the other two nine-sign histories.

Using the previous graph, hit2.py now recognizes 16 completions, including reflections. The former four are included. All proper prefixes are available, and the same 162,324 tail bounds and return apply since 23572/162<162. There are 189328 states. With v=M^160 1 the minimum integer ratio gives Mv≥2.93722196633110v. The earlier cylinder argument and rational logarithm bounds give

    dim_H S₃₅ > 0.9807502030924.

This is a computer-assisted research bound using the earlier graph as an input. The sign entropy estimate alone cannot prove dimension one. Independent ternary digits typically interrupt the sign run with short gaps. A fixed positive loss per short run can still cost exponential growth. A useful next target is a sublinear total log loss under a measure on surviving histories.

## 4. Separating 35 from the 251 obstruction

At 35 after 000 the actual orders of X,J,K are (10,70,130) and (8,56,104). At 8 written 22000, just before 251's final 1, they are (5,28,54) and (4,28,52). Thus 35 has the same normalized J,K orders (7,13) on both sides. At the other entry the zero side has (5.6,10.8). The words 122212121111 and 122222121111 give (12420,9936) from the 35 entry, preserving agreement. They give (6192,4968) at the other entry.

For a controlled experiment set X=t⁵, J=t^j, all higher coordinates zero. The first word gives min(5940+9j,6210) at j=26,27,28,29,30,31,32,35,38. Thus j=28 reproduces 6192 with no additional higher input. The data point to a threshold at normalized order 6. This is a finite experiment, not a classification of all residuals.

The two length-fifteen continuations of 737 obtained by removing the leading 1 from 1222121212111111 and 1222121212211111 pass at all prefixes and end at (55080,44064). The prior exhaustive result through eleven stands. The full depth-fifteen question is unresolved.

## 5. The transport of 11

For n_j=1+22·3^j at width 5+j the first three members agree in every endpoint verdict through depth nine. Each has 19671 strict survivors at depth nine. Then 595 passes all 19683, changing the verdict at eight endpoints through nine including four at depth eight. At 12221112, 199 gives (1728,5022) and 595 gives (1728,5184), both starting from (12,36). The proposed universal transport fails. Across 595,1783,5347,16039,48115 the entire raw tables coincide through eight, 9841 stops each. There is no infinite claim from that observation.

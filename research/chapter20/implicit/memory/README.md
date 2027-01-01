# Which information survives a query?

Base `4139cae1322ade352f797564576cad01268fa247`. These are finite computations and research arguments using the [four-trit tables](../../data) and [Chapter 20 conventions](../../notes/Witt-product-memory.md). They assume the tables agree with the Witt readings. No new Lean proof. Run with Python 3 and NumPy from the assignment root.

~~~sh
python3 -B research/chapter20/implicit/memory/powers.py
python3 -B research/chapter20/implicit/memory/policy.py
~~~

## 1. A 27-trit continuation state for long walks

Let $M[a,b]=f(ab\bmod81)$ over $\mathbb F_3$, where $f$ is row 1 of the modular digit-1 pass table. Think of $M^t x$ as weighted walk counts modulo three on the pass graph. For **any** 81-trit input $x$, [powers.py](powers.py) stores just 27 field elements to answer **every** query $M^t x$ with $t\ge14$. This is the minimum fixed-length ternary message for arbitrary input and full output. It excludes the fixed operator and algorithm workspace. The code uses ordinary NumPy integers to hold trits.

~~~python
from powers import PassOperator
op = PassOperator()
state = op.state(list(range(81)))
answer = op.resume(state, 10**12)
~~~

The operator reads only the headerless table's first two rows to obtain $f$. It uses cyclic filters of length at most 27. Only the reference check loads the full matrix. The short-time path in `apply` uses all the sign layers. The long-time path discards the difference between positive and negative addresses right at input.

| Powers | Exact new identifications among addresses | Distinct rows |
|---|---|---:|
| 1 | None | 81 |
| 2–4 | $a\sim-a$ for multiples of 9 | 77 |
| 5–13 | Also for multiples of 3 | 68 |
| 14 onward | Also for all units | 41 |

All signs are taken modulo 81. Thus selecting one row at time 14 requires 41 possible labels, while the **whole output** for arbitrary input has dimension 27. These measure different tasks.

### How to reproduce the reduction

Every nonzero residue is uniquely $\pm3^i4^p$ with $i=0,1,2,3$ and $p$ modulo $n_i=27,9,3,1$ respectively, by direct enumeration. The zero row and column vanish. Store even and odd input profiles separately, with entries $x(3^i4^p)\pm x(-3^i4^p)$. Recover values by adding and subtracting, then dividing by two. Both profiles use polynomials $\sum_p x_pY^p$ modulo $Y^{n_i}-1=(Y-1)^{n_i}$. Write $u=Y-1$ and $X^*(Y)=X(Y^{-1})$.

In each sign sector take the corresponding profiles $h_i$ of $f$. From source shell $i$ to target $j$ there is no contribution when $i+j\ge4$. Otherwise the entry with target index $r$ and source index $p$ uses $h_{i+j}[r+p]$ with indices taken cyclically. This gives the following one-step rule.

1. Fold the input modulo $u^{n_{i+j}}$ by summing repeated positions.
2. Apply the star and multiply by $h_{i+j}$ using cyclic convolution.
3. Repeat to length $n_j$ and sum the contributions. Repetition multiplies by $u^{n_j-n_{i+j}}$ because its geometric sum is $(Y^{n_j}-1)/(Y^{n_{i+j}}-1)$.

The odd filters have first nonzero $u$-degrees $(2,2,1,0)$. Iterate this rule on the four odd unit impulses, one per shell. They first vanish at times $(14,5,2,2)$. The replay checks every step exactly. Shifting any source impulse within its shell shifts the profiles in the opposite direction at each step. This proves the sign losses for every address and shows that the 27-trit state alone cannot determine $M^{13}x$.

### Why 27 is sharp, and why the period is 54

Let $B=M^2$ and $c_i$ denote the even profiles of $B\delta_1$. All four $c_i(1)$ are nonzero, and $A=c_0$ has $A(1)=1$. Thus $A$ is a unit with $A^{27}=1$ by cubing three times. The unit-shell part of the even response to a unit impulse $4^p$ is $Y^p A$, since $B[a,c]=B[1,c/a]$ for unit $a$ by permuting partners. These 27 polynomials span the unit shell. Every other even output profile from these impulses is determined by the unit output $y$ via

$$
y_j=c_j A^{-1}y\bmod u^{n_j}.
$$

For a nonunit impulse in shell $i>0$, all nonunit outputs of $B$ are zero. When both endpoints are divisible by three, summands in the dot product repeat in triples. Its unit output is $Y^p u^{27-n_i}c_i^*$ by the same ratio identity and repetition. This vanishes on reduction to every smaller shell, so the displayed recovery formula still holds. It also gives the direct encoder in `state`. Distinct shells have distinct orders $27-n_i$, and within each shell the shifts remain distinct since each $c_i$ is a unit at its own precision. This proves there are no other row mergers at step two.

This 27-dimensional even image of $M^2$ is invariant under $M$. On its unit coordinate one step has form $y\mapsto E y^*$ by shift reversal. Applying the rule to the reconstructed profiles of $y=1$ gives $E$. Two steps multiply by $D=EE^*$. The replay finds $\operatorname{ord}_u(D-1)=2$. Hence $D^9\ne1$ but $D^{27}=1$. The one-step map has period exactly 54, since an odd power reverses shifts and cannot act as the identity on the entire length-27 space. It is invertible there, so distinct even responses stay distinct forever. The odd sector dies at exactly 14, proving the transient, the period and rank 27 for all later powers. Any continuation code must distinguish $3^{27}$ outputs already at step 14. Exponents may be reduced modulo 27 **after** counting two-step updates starting at step two.

The independent dense replay checks all 81 basis vectors at times 0 through 15 and 27, 28, 67, 68, every row partition through 68, and 16 seeded vectors at a trillion steps. These numerical cutoffs and the argument concern this specific modular table.

## 2. Select memory for the next operation

A different task starts with a single unknown four-trit factor $x$. Both endpoints know its future class through horizon $h$ before the partner is known. Use the [directed witness lengths](../../data/pairs.csv) to recover these cells. For each allowed set of partners, the [policy](policy.py) assigns IDs to the distinct restricted answer rows **inside each cell**. The maximum local count is necessary by distinguishability, and sufficient by local decoding. Round its base-three logarithm up for trits. This counts supplementary states only. The cost of obtaining the class and storing the decoder is separate.

| Known class | Any partner | Multiple of 3 | Multiple of 9 | Multiple of 27 | 8, 35 or 62 |
|---|---:|---:|---:|---:|---:|
| None | 81 / 81 | 27 / 79 | 9 / 51 | 3 / 4 | 8 / 8 |
| Depth 2 | 8 / 8 | 7 / 8 | 7 / 8 | 3 / 4 | 6 / 6 |
| Depth 10 | 7 / 7 | 7 / 7 | 5 / 6 | 3 / 4 | 6 / 5 |

Each entry gives **modular / ordinary** counts on the listed subset of partners 2 through 80. The modular product keeps four trits. Ordinary multiplication keeps all higher trits and at least four total. Both return the single pass bit on appending digit 1. For instance, restricting the partner to 27 or 54 needs one supplementary trit in the modular model and two in the ordinary model, even at depth ten.

### When the sensor can only ask yes/no questions

A menu is a list of triples of fixed partner tests. Let the known class select one triple before seeing test results. The following menu sizes are optimal. Each query uses exactly three binary tests, the minimum worst case because some cell contains seven or eight inputs.

| Depth | Modular triples needed | Ordinary triples needed |
|---|---:|---:|
| 2 | 3 | 3 |
| 3–7 | 2 | 2 |
| 8 | 2 | 1 |
| 9–10 | 1 | 1 |

For example at depth two the modular triples are $(13,39,76),(16,61,71),(10,22,78)$. At depth nine just $(27,33,38)$ works. The replay computes each triple's set of fully separated cells, discards dominated sets, and tests whether one, two or three cover all cells. The threshold checks suffice by refinement. With **one globally fixed list** at depth two the needed lengths rise to four modular and five ordinary, verified by exhaustive exclusion of triples and ordinary quadruples. A menu assumes the class is available at the sensor. If only the receiver has it, the choice must be communicated or avoided.

### When the sensor has access to digits

Write $x=a+3b+9c+27d$ in trits. The following two-trit tags work across all classes without class-dependent encoding. Decode using the class.

* Depth two uses $(b-d+(a+c)(a+c+d),-a+c-d+c^2)$.
* Depths three through ten use $(a-c+d,b-d+(c-d)(a+c+d))$. This tag also works at greater depths by refinement. It leaves four excess inputs in collisions at depth two.

Depth one has a 29-member class, ruling out two trits. At depths two through ten at least seven members remain in some class, ruling out one trit. The replay excludes all affine pairs at depth ten and thus every smaller horizon. At depth two it also excludes any single multiplication. After an invertible output recombination a one-product pair has form $(\ell,r+pq)$ for linear forms, absorbing constants into affine terms and dropping output constants. Normalize each nonzero $\ell,p,q$ to first coefficient one, rescaling the second output as needed. Only two of 40 choices of $\ell$ leave at most three inputs per cell and first trit. For each, the replay tests 820 unordered pairs $p,q$ and all 81 choices of $r$ against the 47 remaining pairs. Hence the two formulas attain the minimum number of products in this affine-plus-multiplication model.

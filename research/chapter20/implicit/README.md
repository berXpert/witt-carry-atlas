# Multiplying matrices too large to write down

[Chapter 20](../README.md) · [Operator experiments](operators/README.md) · [Rank collapse](operators/collapse.md) · [Benchmarks](matrices/README.md) · [Signals](signal/README.md) · [Memory](memory/README.md)

**Which part of the number does the next operation need?** A single cancellation test needs the key of each word. A matrix-vector product needs the sum of the input weights per key. A square needs the relationship between the two keys of the *same* middle word. That last distinction leads to an especially short calculation.

At precision nine, let a row and a column each describe 243 of Chapter 20's four-digit blocks. Record a one when the concatenation cancels through degree nine. The matrix has $4^{243}$ rows and rank 19,683 over $\mathbb F_3$. **Its square has rank one.** From the second application onward, the answer is constant on the words that cancel on their own and zero elsewhere. The single value is the sum of the input on those words modulo three. Increasing the word length to 250 brings the square's rank back to 6,492.

The [argument](operators/collapse.md) works at every precision, gives sufficient lengths and lifts to counts modulo powers of three. The integer counts themselves are much larger. The result depends on using all four letters at every middle position with equal weight.

## Results to try

| Operation | What the replay actually computes |
|---|---|
| [Arbitrary signed vector](operators/check.py) | Reads all 1,048,576 weights and writes all 1,048,576 answers. About 3.6 ms for the threshold after compiling keys on a local run. |
| [Dense weighted product](operators/large.py) | A tree of 29,524 integer sums answers any entry of a $2^{128}$ by $2^{128}$ product. Here both factors and the middle weights have compact formulas. |
| [Full-rank linear system](operators/README.md#a-full-rank-system-of-the-same-size) | A tree solve at this same dimension. The exact residual check on rounded outputs covers every equation. |
| [Actual modular partner tables](matrices/README.md) | At 729 addresses, 735 scores reconstruct 531,441 similarities. Packed intersections win at 81 and 243. Converting to the Pascal basis saved summands but lost time. |
| [Repeated circular filtering](signal/README.md) | A dense, factored length-$3^{100}$ example after $3^{100}-64$ steps becomes 17 steps at length 81. The answer repeats with period 81. Shortening can lose badly at early times. |
| [Exact memory for repeated pass queries](memory/README.md) | For the 81-address modular pass table, exactly 27 trits of an arbitrary input suffice for every power from step 14. A separate menu of partner tests adapts to the known future class. |

## Reproduce and query

Run from this assignment's repository root. The full replay uses Python 3, NumPy, a C++17 compiler and GMP. Leave assertions on. The standalone query needs only Python and NumPy. Two optional arguments select zero-based **word indices** from 0 through $2^{128}-1$ in lexicographic order, or 64-letter words over ABCD. These indices differ from slope addresses. Without arguments the words are $C^{29}B^{35}$ and $(ABCD)^{16}$. See the [product formula](operators/README.md) for the weights.

~~~sh
bash research/chapter20/implicit/run.sh
python3 -B research/chapter20/implicit/operators/query.py
python3 -B research/chapter20/implicit/operators/query.py 35 58 --depth 9
~~~

For an arbitrary input array of $4^{10}$ integers, run Python in the [operators directory](operators/) with the array in `v`.

~~~python
from atlas import Plan, group, profile

plan = Plan(9)
rows = plan.keys(10)
columns = plan.keys(10, suffix=True)
sums = group(columns, v, plan.size)
threshold_answers = sums[rows]
graded_answers = profile(sums, [1] * 10)[rows]
~~~

## Evidence and boundaries

Base main `4139cae1322ade352f797564576cad01268fa247`, knowledge index `fe071ee0c4623ac8ec1f61808e45667ed991bb07`. This cycle independently starts from the integrated chapter. It uses no code from the unmerged proposal `28dc82d8`. The notes distinguish algebraic arguments, finite replays, synthetic inputs and local timings. No Lean changes or claims of priority. None of these results changes the exponent of general dense matrix multiplication.

**What remains open.** The period bound for the middle table need not be sharp. Finding its least period could extend the rank shortcut to shorter words. At larger precision, the $3^m$ state count eventually dominates. With correlated weights, the next experiment is to give the weight generator a small state of its own and measure the cost of pairing it with each slope. Arbitrary unstructured inputs and explicitly requested full outputs retain their read and write costs.

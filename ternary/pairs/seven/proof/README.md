# Ternary Witt response orders through 243

Research calculation, 19 December 2026. The results concern the least positive degree in the formal perturbation defined in run-law.md. No independent peer review or Lean verification has been performed.

## Results

All 120 gaps in orders.csv are excluded at every vector length by a finite calculation. The other 123 orders have explicit examples. Six of these examples required more than twelve coordinates. The rows below use only the interior digits, in increasing coordinate order, with initial digit 1 and final digit 0. The reported minimum lengths come from breadth-first traversal.

| Order | Minimum length | Interior |
|---:|---:|---|
| 169 | 13 | 10110001022 |
| 208 | 13 | 10110012012 |
| 224 | 13 | 10120101022 |
| 232 | 14 | 101011001012 |
| 240 | 13 | 11001111012 |
| 242 | 13 | 12010201022 |

In orders.csv read ternary and interior as text. The blank interior of a present order means the word of length zero. Order 1 is present, so the powers conjecture is for positive exponents only. The cutoff here is 243. The entry 244 in the machine means *above the cutoff*, with no conclusion about the precise order.

## Quick checks

Python 3.10 or later is sufficient, with no external packages. Run from the extracted directory with assertions enabled.

```sh
python3 browse.py 10110001022
python3 check-witnesses.py
```

The first script reads the compact graph and checks the table, examples and predictions of the run law. Its counts(length) function gives full active populations, including both possible nonzero first digits and all three last digits. The second script recomputes all 123 examples from scratch using the ordinary ghost recurrence modulo $3^n$ for length $n$. It packs coefficients into disjoint integer lanes with enough space for each convolution. Verifying examples checks presence. Absence requires the complete construction below.

## Rebuild on Linux with GNU C++17

```sh
ulimit -s 131072
g++ -O3 -march=native -std=c++17 -DEX=5 explore.cpp -o explore
./explore
g++ -O3 -std=c++17 minimize.cpp -o minimize
./minimize
cmp small.txt automaton.txt
```

The first pass took about six minutes on the test host. Allow several GB of RAM and 200 MB of free disk. Keep assertions enabled. The large intermediate graph is generated locally. The compressed graph has 1,368 states. Its first line gives the starting index. Subsequent lines are indexed from 0 and give the capped order followed by child indices for 0, 1 and 2. The compression repeatedly groups rows by output and the three child labels until stable. It is used for convenient browsing. Absence is checked before compression.

## Why the exploration covers every length

**State.** Take $K=S=243$, $M=3S$, $L=11$. Let $n$ count the processed digits, starting with $X_0=1$ and $U_0=t$. Other nonzero initial digits reduce to this one by scaling by the Teichmüller representative of a nonzero field element and rescaling $t$. Use the notation of run-law.md. Retain through degree $K$ the following polynomials modulo $M$ for $j\ge0$.

$$
R_j=S\left(\frac{t^{3^{n+j}}}{3^{n+j}}-\sum_{i<n}F_{n+j-i}(X_i,U_i)\right).
$$

The first row divided by $S$ gives $u_n$ modulo 3. The denominators in each surviving term are cleared because the normalized binomial coefficients equal $\binom{3^r-1}{k-1}/k$ and $v_3(k)\le5$. For $r\ge11$ every factor $1-3^r/j$ in the product formula of run-law.md is 1 modulo $3^6$ for $j\le243$. The sign from $b=\pm1$ is constant across levels. The pure powers are beyond the cutoff. Consequently $R_{L-1}=R_L=\cdots$ since the youngest term in the sum then has $r\ge L$.

The stored array is $a_0=R_0$ and $a_j=R_j-R_{j-1}$ for $1\le j<L$. Set $a_L=0$. Write $U$ for the coefficientwise lift of $a_0/S$ modulo 3. The digit $b\in\{0,1,-1\}$ updates each row to

$$
a'_j=a_{j+1}-f_{b,j}(U),\quad
f_{b,0}(z)=S(F_1(b,z)-z),\quad
f_{b,j}(z)=S(F_{j+1}(b,z)-F_j(b,z))\ (j\ge1).
$$

This follows by shifting the residuals and subtracting the new contribution. Starting rows are the coefficient arrays of $f_{0,j}-f_{1,j}$. The implementation uses digit 2 for the lift $-1$.

**Reducing precision safely.** Full row arrays distinguish many states whose future orders coincide. For each visited state the search determines a vector of required degrees $q_j$. Agreement through these degrees is sufficient for the same capped orders along every continuation. Degree $d$ is the order of $U$, with $K+1$ for a zero truncation. Initially $q_0=\min(d,K)$. Every digit branch is explored. If a child needs degrees $h_j$, the parent needs $q_{j+1}\ge h_j$ wherever that row exists. It must also preserve $f_{b,j}(U)$ through degree $h_j$.

Write $c_k$ for a coefficient of $z^k$ in this last polynomial. Changing $U$ by $V$ starting above $q_0$ introduces terms
$$
c_k\binom{k}{i}U^{k-i}V^i,\qquad i\ge1.
$$
Terms with zero coefficient modulo $M$ can be ignored. For each $i$ only the smallest remaining $k$ is needed for a lower degree bound. The code raises $q_0$ until $(k-i)d+i(q_0+1)>h_j$. This is the function require. For a literal self-loop the bounds are iterated to a fixed point. When reusing a cached result, keys specify the exact retained coefficients, grouped by the required degree vector and the order. Hash collisions are checked by full key equality.

**Substitution optimization.** For $3\nmid d$ two series with the same leading term agreeing through $d+e$ can be matched through the full cutoff by a change $t\mapsto t+O(t^{e+1})$ over the field. Solve successively for the next coefficient of the change. Its multiplier is the leading coefficient times $d$, a unit. Such a change preserves all orders. Lift the change coefficientwise to an integer series. The residual transition commutes with substitution modulo $M$ since lift changes by multiples of 3 make no difference in $S F_r$ modulo $M$.

Before shortening $q_0$, the code chooses $e$ so every other row stays unchanged in its required range. A term $c t^i$ changes at binomial index $k\ge1$ only in degrees at least $i+ke$. The coefficient is zero modulo $M$ if $M\,3^{v_3(k)}$ divides $ci$, by the identity $k\binom ik=i\binom{i-1}{k-1}$. For every other term the code ensures $i+ke>q_j$. Thus it suffices to retain the first row through $\min(q_0,d+e)$. This step is omitted for orders divisible by 3. The order of a zero truncation is always tracked separately.

**Closure.** Each node preserves its order and directs every one-digit extension into a matching child region, possibly after order-preserving substitution. Induction on the number of remaining digits proves agreement for all finite continuations, including paths using self-loops. A currently zero first row does not stop the search. Later responses can return below the cutoff. There are 5,469,941 nodes before minimizing, and 16,409,823 digit transitions including self-loops. The resulting list agrees with the earlier independent uncompressed enumeration through 81 and with all 59,049 normalized interiors at length 12. The latter finite comparison by itself does not certify absence.

## What remains open

The argument in run-law.md restricts possible counterexamples to the powers conjecture at every exponent. It does not close the remaining cancellation cases. In particular 729 is a prediction, not an output of this computation. The finite graph covers every length at its chosen cutoff only.

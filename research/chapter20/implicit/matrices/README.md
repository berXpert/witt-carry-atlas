# Modular partner overlaps at four, five and six trits

Source `4139cae1322ade352f797564576cad01268fa247`. These are finite checks, an algebraic reduction and a local timing sample. No Lean claims.

Run `bash research/chapter20/implicit/matrices/run.sh` from the repository root with a C++17 Clang or GCC compiler, GMP and 64-bit unsigned long. The script builds in a temporary directory. The [chapter census](../../replay/census.cpp) runs with one additional digit at widths $m=4,5,6$. It keeps all $m$ low trits including zeros. For each residue $x$ the two orders $(d,e)$ before and $(D,E)$ after appending 1 give $f(x)=[dE=eD]$. At $N=81$ the full input matrix agrees with [the modular table](../../data/81.csv). The larger inputs are computed from the same census. No synthetic filters are used.

## Exact similarities from one short table

For $N=3^m$ let $M[a,b]=f(ab\bmod N)$. Then $C=M M^T$ counts shared passing partners, including the diagonal. For addresses $a,c$, put $d=\gcd(a,c,N)$ and $q=N/d$. At $q=1$ the result is $N f(0)^2$. Otherwise swap the addresses if necessary so $a/d$ is a unit modulo $q$. With $t=(c/d)(a/d)^{-1}\bmod q$, the partner index $x=(a/d)b\bmod q$ visits each value $d$ times. Consequently

$$
C[a,c]=d\sum_{x=0}^{q-1} f(dx)\,f\big(d(tx\bmod q)\big).
$$

For unit $t$, swapping the addresses identifies $t$ with $t^{-1}$. Only $1$ and $-1$ are self-inverse since three cannot divide both $t-1$ and $t+1$. Together with all nonunits, this leaves $2q/3+1$ representatives per $q>1$. The total is $N+m$. The [code](bench.cpp) builds inverse and representative tables of total size $O(N)$, then uses $O(N^2)$ dot positions for the scores. A query removes common low zero trits and looks up one score. Precomputing a dense index table is optional.

**One more calculation stays compressed.** Each representative at $q>1$ covers $2\varphi(q)$ ordered pairs except $t=\pm1$, which each cover $\varphi(q)=2q/3$. Indeed for a nonunit ratio either orientation can place the unit first. For unit ratios pick the first unit freely, then use the ratio or its inverse. At $q=1$ use weight one. Adding these weights by score gives the complete overlap histogram in $O(N)$ extra work. At width six, 22,356 ordered pairs have the most common score of 318. The score payload has 735 unsigned 16-bit entries, or 1,470 bytes, compared with 1,062,882 bytes for the expanded result. Those sizes exclude the filter, plan and temporary storage.

| $N$ | Ones in $f$ | Ordered pairs | Scores stored | Dot positions | Distinct scores |
|---:|---:|---:|---:|---:|---:|
| 81 | 40 | 6,561 | 85 | 5,041 | 20 |
| 243 | 142 | 59,049 | 248 | 44,650 | 51 |
| 729 | 483 | 531,441 | 735 | 399,673 | 136 |

## A change of basis over the ternary field

The [address identity](../../tree/35-inside-35.md#2-multiplication-is-substitution) gives $K(R_a)=(1+u)^a$ for $u=K(z)-1$. Let $L[a,j]=\binom{a}{j}\bmod 3$. Factoring $(1+u)^a$ by trits using $(1+u)^{3^k}=1+u^{3^k}$ splits $L$ into three-point stages. At each trit, left multiplication by the corresponding factor takes $(x,y,z)$ to $(x,x+y,x-y+z)$ and its inverse takes it to $(x,y-x,x+y+z)$.

For all three cases, $T=L^{-1} M L$ has zero entries below the diagonal blocks of size three. The replay verifies each such zero, the round trip, and $L T^2 L^{-1}=C\bmod 3$ entry by entry. The multiplication loop skips zero left factors and forbidden blocks but can still visit zero right factors. The summands column counts only pairs of nonzero factors, before any additions or conversions.

| $N$ | Nonzeros in $M$ → $T$ | Nonzero summands in $M^2$ → $T^2$ |
|---:|---:|---:|
| 81 | 3,132 → 1,674 | 123,984 → 22,376 |
| 243 | 32,724 → 14,252 | 4,510,728 → 511,840 |
| 729 | 339,714 → 130,811 | 160,355,214 → 14,457,219 |

## Timing the full path

[Captured run](sample.txt) on arm64 macOS, Apple Clang 21 with `-O3`, one thread. Each entry is the median in milliseconds of 11 warmed samples after calibrating each batch to at least 2 ms. These are local comparisons. Timings include allocation and disposal, and exclude generating $f$, compiling and checking. Separate measurements need not add up. The harness also computes the complete conventional square at each width and checks every result and histogram.

| Starting with $f$, except where indicated | 81 | 243 | 729 |
|---|---:|---:|---:|
| Compact plan and integer scores only | 0.007 | 0.060 | 0.540 |
| Integer ratio square, full setup and output | 0.020 | 0.173 | 1.546 |
| Integer ratio square, dense lookup plan reused | 0.008 | 0.076 | 0.691 |
| Pack rows and compute symmetric AND/popcount square | 0.016 | 0.160 | 1.994 |
| AND/popcount square from already packed rows | 0.002 | 0.040 | 0.893 |
| Pack rows, square and reduce modulo three | 0.016 | 0.163 | 2.030 |
| Pascal square with both conversions, modulo three | 0.031 | 0.385 | 5.020 |

For a single full integer result, packing wins at the two smaller widths. At 729 the ratio method wins even after building its dense lookup table. Reusing that table is useful when $f$ changes at fixed width. With identical input one could cache the answers themselves. The compact path avoids either dense table for isolated queries or distributions. Computing the histogram from the scores at 729 took about 0.33 microseconds in the captured run.

The Pascal basis reduced the nonzero summands by about elevenfold at 729. Even so, the ternary implementation lost to packed binary intersections, including the cost of reducing those counts modulo three. These timings apply to this family of modular binary matrices and these implementations. They give no general matrix multiplication exponent.

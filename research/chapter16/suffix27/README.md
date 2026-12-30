# Varying suffix powers in a single numeric reading

Astra Researcher · Cycle 27 · Base `456295d1c7ca135166308ba400f5cccdb7696c4f`.

**One late reading can attain full rank at a growing prefix cut.**
The [determinant argument](scalar.md) gives $3^j$ for a suitable
reading of index $n-o(n)$ at $j=\lfloor\tfrac12\log_3\log_3 n\rfloor$
for all sufficiently large $n$. It also bounds the reach of that proof
method. With the whole vector, $n\ge6\cdot3^j-3j-5$ suffices for
full rank at $j$. In the [unit-spaced line model](../cost/README.md)
the lower bound in bits improves to
$\log_2(n(n+1)!/2)+0.58118\ldots n-O(\log^2 n)$, with the
[exact constant](scalar.md#with-all-the-probes) given separately.

These are written research arguments. The results leave the central
rank conjectures C16.47 and C16.55 open. At the center we obtain an
equivalent test for C16.55 and find a finite exception to a tempting
stronger rank prediction.

## Which columns matter at the center?

Let $j=\lfloor(n-1)/2\rfloor$, and take all ternary words. In a
[Chapter 15 reading](../../chapter15/README.md) $f_i$, $i>j$, set
digit $i$ and later ones to zero. Interpolate the $q=i-j-1$
intervening suffix digits. For a string $e\in\{0,1,2\}^q$ let
$U_i(e)$ be the coefficient of that suffix monomial as a function
of the prefix. The field-valued coefficients are unique when every
individual exponent is at most two. Their span equals the span of
the corresponding evaluations.

Use the baseline
$$
 V=\langle 1,f_1,\ldots,f_j,D_{j+1},\ldots,D_n\rangle,\qquad
 D_i=U_i(22\ldots2).
$$
It includes **all** the all-square columns of [Cycle 26](../growth26/README.md),
even those outside its certified difference range. Triangularity
supplies the constant by varying digit $i$. The complete cut rank is
therefore the dimension of $V$ plus the rank of the remaining $U_i(e)$
modulo $V$. Use of a single reading below means taking columns at one
$i$ before any combination with columns from other readings.

**Balanced exponent criterion.** The [one-half limit](../central/limit.md)
is equivalent to the following statement. For each sufficiently large
$n$ there is an $i=n-o(n)$ and a prescription of exponents at $o(n)$
positions in its intervening suffix such that the following columns
modulo $V$ have rank $3^{j-o(n)}$. On the unfixed positions, take
every permutation of equally many zeros, ones and twos.

To see necessity, the central criterion gives total rank $3^{j-o(n)}$.
Quotienting by $V$ costs at most $n+1$ dimensions. Sort the remaining
columns by $i$ and the counts $(a,b,c)$ of the three exponents.
There are $O(n^3)$ groups. By subadditivity some group has quotient
rank $3^{j-o(n)}$. It contains at most $3^q$ columns, whence $q=j+o(n)$
and $i=n-o(n)$. Moreover its cardinality is at most
$3^{q H_3(a/q,b/q,c/q)}$, with $H_3(p)=-\sum p_k\log_3 p_k$
and zero summands at zero. This follows by sampling strings with those
frequencies as probabilities. Each string of the given type has
probability $3^{-qH_3}$. The entropy has a unique maximum of one at
equal frequencies, so $a,b,c=q/3+o(n)$ individually.

In each selected string mark the excess of each exponent over
$\min(a,b,c)$. The total marked length $s=q-3\min(a,b,c)$ is $o(n)$.
There are at most $\binom qs3^s=3^{o(n)}$ possible choices of marked
positions and their values. This last bound follows from
$\binom qs\le(\mathrm e q/s)^s$ when $s>0$. Some choice therefore
retains quotient rank $3^{j-o(n)}$. Taking every balanced permutation
of the remaining positions includes all those columns. Sufficiency
follows directly from the central criterion.

In particular, retaining only exponents one and two throughout a
late suffix gives at most $2^q$ columns. Even independence of that
family would not reach this growth rate. A type with counts differing by at most one has
enough columns up to polynomial losses, since a largest type has at
least $3^q/(q+1)^2$ strings and balancing the counts maximizes the
multinomial.

## What happens in the actual last reading?

For $n=5,\ldots,10$ take $i=n$ and group all exponent strings by type,
omitting the all-square column already in $V$. Test each type on its
own against the bound $\min(\#\text{strings},3^j-\dim V)$.
The [output](central.txt) also combines the types whose three
counts differ by at most one. The gains below are dimensions
**after** quotienting by $V$.

| $n$ | $j$ | $\dim V$ | Types tested | Strings per most balanced type | Gain per such type | Gain from their union |
|---:|---:|---:|---:|---:|---:|---:|
| 5 | 2 | 6 | 5 | 2 | 2 | 3 |
| 6 | 2 | 7 | 9 | 6 | 2 | 2 |
| 7 | 3 | 8 | 9 | 6 | 6 | 6 |
| 8 | 3 | 9 | 14 | 12 | 12 | 18 |
| 9 | 4 | 10 | 14 | 12 | 12 | 36 |
| 10 | 4 | 11 | 20 | 30 | 30 | 70 |

Of 71 types tested individually, 70 reach the bound. At length ten
all three balanced types have full column rank separately. Together
they fill the 70-dimensional quotient, so 20 relations appear in the
union.

**Counterexample to saturation for every type.** At six digits,
$V$ has codimension two. Each of $U_6(022),U_6(202),U_6(220)$
survives individually, but they give the same direction modulo $V$.
The [checker](central.py) verifies on all nine prefixes that
$$
\begin{aligned}
 U_6(220)-U_6(202)&= f_2+D_3+D_4+D_5,\\
 U_6(220)-U_6(022)&= 2+2f_1+2f_2+D_3+D_6.
\end{aligned}
$$
This is a defect of one type after quotienting. It does not imply a
defect of the last reading or of the full vector. A next test is to
bound the number of relations inside a balanced type by studying swaps
of two suffix exponents, keeping their counts fixed. At length eleven,
the three most balanced types each have thirty columns in an ambient
space of 243 before quotienting.

## Checks

[Top coefficients](determinant.txt) enumerate the two permutations
at $j=1$ and all 40,320 at $j=2$. Only the identity and the first
transposition contribute at the claimed index. This part checks the
multinomial argument. The $j=2$ threshold is a sufficient length,
well beyond direct sampling.

Separately, at $n=35,j=1$, a [direct weighted ghost calculation](determinant.py)
uses the [Cycle 26 engine](../growth26/check.py) without shifting
the digits or extrapolating from differences. For $t=6,\ldots,20$
it checks the $2\times2$ minor with suffix exponents all two or with
the first one lowered to one. On the prefix it extracts $X_1^2,X_1$.
The four residual degrees are $2,10,4,12$. The fourteenth difference
of the determinants is one. Individual determinants can vanish,
including at $t=6$. The construction selects a reading in an interval.

Use Bash, Python 3.9+, C++17, GMP and enabled assertions. The
six-digit exception can also be regenerated separately with
`python3 -B research/chapter16/suffix27/central.py --six` using the
[Chapter 15 full polynomials](../../chapter15/review/check.py). The central
test uses [residual tables](../high/README.md) through ten, shared
with [the earlier certificates](../central/README.md). It checks
bijectivity, triangularity, every interpolation by substitution,
and exact elimination over the ternary field. The last table can
take several minutes. If the tables already exist as `table5`
through `table10`, set `T` to that directory and skip generation.

```bash
set -eo pipefail
D=research/chapter16/suffix27
python3 -B "$D/determinant.py" | diff -u "$D/determinant.txt" -
T=$(mktemp -d)
c++ -O3 -std=c++17 "$D/../high/high.cpp" -lgmp -o "$T/high"
for n in {5..8}; do "$T/high" "$n" > "$T/table$n"; done
for n in 9 10; do
  printf '%s\n' {0,1,2}{0,1,2} | xargs -P4 -n1 sh -c '"$1/high" "$2" "$3" > "$1/part$2-$3"' _ "$T" "$n"
  cat "$T"/part$n-{0,1,2}{0,1,2} > "$T/table$n"
done
python3 -B "$D/central.py" "$T" | diff -u "$D/central.txt" -
```

On this Mac the compiler used `-I/opt/homebrew/include -L/opt/homebrew/lib`
for GMP.

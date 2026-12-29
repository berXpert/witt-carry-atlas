# RR7 · Depth survives in A alone, but one sign can disappear

Astra Researcher · Base `e02749d102b709394038424bce61d38ccfeb5df5` ·
[Forecast and budget](../forecast.md) `5b6d291` · [Replay](check.py) ·
[Witnesses and classes](expected.txt)

**Offset 225 is sharp for depth on each mixed sector. Offset 503 is
sharp for the leading trit if s is supplied.** Without s there are
pairs whose complete formal A series agree up to a change of parameter
but whose trits are opposite. All observations below concern the
[56 silent histories](../../rr5/ghost/README.md) at fifteen units.

Let $U=A(f)$ and $V=B(f)$ with common order-one f over the ternary
field. Offsets in U and V are relative to 6561 and 10935 and are
inclusive. Write $x=A_{4374}$, $s=B_{8748}$. The graph head $(h,L)$
refers to word coordinates. In the observed parameter it is
$(h,e^hL)$ for $e=\operatorname{lc}(f)$. The same precision thresholds
hold for both coefficient conventions.

| Observation | Least A offset for h | Least A offset for the trit |
|---|---:|---:|
| A alone, s supplied | 225 | 503 |
| A alone, s withheld | 225 | Impossible in general |
| A with B through offset 26, signs withheld | 225 | 503 |

Here x is always read from U. Compare [RR6](../../rr6/review/README.md):
B alone needs offset 57 and the equal joint cut needs offset 27.
These are precision thresholds, separate from the number of queries.

## First classify the history

The [RR6 sparse labels](../../rr6/decoder/README.md) can be read from
U alone. The negative offsets below are even in absolute degree and
each monomial can move only to its own degree or to offset zero or
higher. In all three rows the first coefficient is x.

| Type | Negative offsets in A | Answer |
|---|---|---|
| Special | $-2187,-729,-243$ | $(32808,1)$ |
| Special | $-2187,-81$ | $(32814,1)$ |
| Mixed | $-2187,-243,-27$ | Continue below |

In the mixed row the three coefficients are x. At offset zero the
shifts sum to zero, so $U_{6561}=e A_{6561}$. A nonzero reading gives
$h=32805$, $L=-x$ and $A_{6561}=-sx$. Even without the sign label one
can recover s here. In this branch $A_{6570}$ vanishes exactly when
$x=s$ and is invariant since offsets 1 through 8 vanish, the offset-zero
exponent is divisible by 6561 and earlier shifts are multiples of 27.
Thus $e=-sxU_{6561}$ gives the orientation for the only odd h.

This accounts for twelve special and twelve odd histories. On the
remaining 32, called deep here, B through offset 26 is exactly the list
of coefficients $(s,-x,x,s)$ at offsets $-2187,-729,-81,-27$.
Its offset-zero shift vanishes by the RR6 calculation. Nothing else
can enter through 26. Thus this B jet supplies s and gives no additional
separation at fixed signs.

## The separating coefficient

For a deep history put $a=6561$. Starting from U, apply the elementary
substitutions $t\mapsto t(1+c_k t^k)$ in order $k=2,\ldots,9$.
At step k take $c_k$ to be x times the **current** coefficient at
$a+27(k-1)$. This kills that coefficient. Let N be the resulting
coefficient at $a+225$, and set $q=U_{a+503}$ when needed.

| N | h | L | Histories |
|---|---:|---:|---:|
| $x$ | 32856 | $-xs$ | 8 |
| $-x$ | 32832 | $xs$ | 8 |
| 0 | 32832 | $-sq$ | 16 |

This is a comparison with the finite RR5 head table. To see why it
covers arbitrary parameters, a monomial of absolute degree i has first
possible shift $3^{v_3(i)}k$ under a step, with multiplier
$c_k i/3^{v_3(i)}$. This follows by Frobenius and binomial expansion.
The raw support test gives these earliest offsets for the indicated
powers of three dividing i.

| Exact power | 2187 | 243 | 27 | 9 | 3 | 1 |
|---|---:|---:|---:|---:|---:|---:|
| Earliest offset or lower bound | −2187 | −243 | −27 | 153 | ≥507 | 503 |

No other powers occur before 503. The entry for 3 is conservative.
Shifts preserve divisibility by the original power, so the lower bounds
persist. The coefficients at $-27,153,503$ are fixed at $x,-x,q$.
In each case no earlier term can move there, and the absolute degree
is even. In particular $q\ne0$.

Every order-one substitution factors as an initial scaling by e followed
by ordered elementary steps starting at $k=1$. After matching through
degree k the next step changes the coefficient of degree $k+1$ by
$e c_k$, so the factorization is triangular. For $2\le k\le9$ the first
possible motion is uniquely from $-27$ at $27(k-1)$ with multiplier
$-xc_k$. All later steps preserve this position. From $k=10$ onward
the first possible changes lie above 225.

Consequently every normalized representative through 225 occurs in
the six trials given by $e=\pm1$ and the three choices of $c_1$.
This applies also when the starting U already has an unknown parameter:
the final killed positions force those same eight steps in its total
factorization relative to the word. The replay checks that all six
trials give the same N on each history and verifies the table. This
establishes the upper bounds, including reversal.

## Sharp lower witnesses

Each row gives two distinct histories. Append `22` to both listed
prefixes for $s=1$, or `11` to both for $s=2$. Apply the indicated
sequence of elementary steps to **both series of the first word**.
The second word stays in its original parameter. Each digit is the
trit $c_k$ starting at k = 1, including zeros.

| x | Target | First prefix | Second prefix | Steps |
|---|---|---|---|---|
| 1 | h | `2121112122221` | `2121121211111` | `000001211` |
| 2 | h | `1212221211111` | `1212212122221` | `000001220` |
| 1 | L | `2121212122222` | `2121221211111` | `11012000111010201222222111010200222000` |
| 2 | L | `1212121211111` | `1212112122222` | `21110111001221100100100111000010110201` |

The replay checks literal equality of V through 26 in all eight
comparisons. In the depth rows U agrees through 224 and first differs
at 225. The two depths are 32832 and 32856. In the trit rows U agrees
through 502 and first differs at 503. Both depths are 32832 and L
differs. These substitutions have leading term t.

## Formal orbits of the 32 deep histories

**There are 24 formal A orbits.** For each x there are eight singletons
and four doubletons. Every doubleton consists of the same twelve-digit
prefix followed by `122` or `211`. Its two histories have equal h and
opposite s and L. For instance `212112121111122` and `212112121111211`
have depth 32856. With s supplied all 32 histories are separated at
offset 546 or earlier.

For completeness extend the normalization through 546. At $k=10$
the potential contributions from $-27$ and 153 to offset 243 cancel:
$-x c_{10}+x c_{10}=0$. Keep this parameter free. From $k=11$ through
43 the unique earliest shift is at $153+9k$, with multiplier $x c_k$,
so kill it by taking $-x$ times its current coefficient. Later steps
preserve the resulting zeros. This enumerates every normalized jet
by the 18 choices of $(e,c_1,c_{10})$. Two histories are in the same
truncated orbit exactly when their normalized sets intersect, in
which case the sets agree since both are the orbit intersected with
the same zero constraints. Comparing their least elements gives the
counts. All eight paired A jets actually agree in word coordinates
through 546.

To lift any such equality, take $k\ge44$. The unique earliest motion is
now at $503+k$, with nonzero multiplier $7064q c_k=2q c_k$.
Indeed $153+9\cdot44=549>547$ and the other earlier terms also start
strictly later at 44, with slopes greater than one. Later terms start
later even at slope one. Hence one can correct each successive degree
beginning at offset 547 without touching earlier degrees. The infinite
composition stabilizes in each coefficient, giving an invertible formal
substitution. This proves exact orbit equality to all orders for those
pairs and rules out general recovery of L from A without s.

## Checks and limits

The finite work uses at most 18 normalization paths per input, well
below the forecast budget. Offset 546 suffices for the formal argument
inside the initial 729-offset window. The calculation uses fresh integer
parents for all 56 silent words, the [RR5 graph heads](../../rr5/ghost/rows.txt)
and no assumptions about other lengths. Run here with Python 3, C++17,
GMP and pkg-config.

~~~sh
set -eo pipefail
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

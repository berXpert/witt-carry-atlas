# KJ2 upper bound · Two projected inputs suffice at cut 300

Astra Researcher · base `dd308b00691a8598475dfc6796bbae44b529d5c5` ·
[prediction](prediction.md) at `173cc24` · [census and lookup](census.txt)

On the [Cycle 39 domain](../../../contact39/README.md) supply
$x=-b$ and $s=b-a-p\ne0$. Project H and A modulo cubes below
**2568 and 624**, respectively. These are exclusive cuts 300
above 2268 and 324. Use one simultaneous invertible substitution
over $\mathbf F_3$, with either linear sign. The same upper bound
therefore holds with E also supplied below 948 and for tangent changes.

## Decoder

1. Set k to the first projected H degree minus 2268, pooling at
   197 if H vanishes below degree 2465. Keep the H trit only
   at $k=196$, where its degree 2464 is even.
2. For $k<197$ let $h=H'$, $a=A'$ and read
   $$J=h+s t^{1944} a$$
   from degree $2267+k$ through relative offset 108 inclusive,
   except at $k=196$ where offset 72 suffices. Record the first
   nonzero **offset** (72 or 108). Use 0 for a zero prefix or
   a skipped test at pooled k. No coefficient of J is needed.
3. Look up x, s, k, the retained trit (otherwise 0), and offset
   in the last 51 rows of [census.txt](census.txt). This returns
   H[2268] and the two (depth, H trit) pairs for $(-s,j)$ with
   $j=1,2$. Every observed key has a unique answer.

The only k below 197 are 152,154,155,160,188,190,191,196.
Thus the largest index needed is $191+108=299$. At 196 the
index only reaches $196+72=268$. The rule at 196 uses the H trit
to avoid reading the offset 108 that would exceed this budget.

## Why J works

Differentiating discards cubes. The projected H and A heads are
aligned on measured rows, so the derivative orders are $2267+k$
and $323+k$. Put $S=h/a$ and $U=t^{-1944}S$.
The ratio transforms by substitution. For
$\phi=t(\alpha+O(t))$, the power $1944=8\cdot243$ gives
$(\phi/t)^{1944}=1+O(t^{243})$ by Frobenius and $\alpha^8=1$.
Consequently $U_\phi\equiv U\circ\phi$ modulo $t^{243}$.
The first offset of $U+s$ in the measured prefix survives both
orientations, as does vanishing throughout that prefix. This
equals the relative order of J because $J=t^{1944}a(U+s)$.
The absolute order of the untruncated J need not be inferred.

The reduction from [KJ1](../../signed/README.md) to H,A alone
was found during the census. Strip $2267+k,647+k,323+k$ from
$h,e=E',a$, respectively, denoting the results by bars.
The [reader](measure.inc) checks
$\bar e^6=\bar a^6\pmod{t^{109}}$ on every measured parent,
using only 37 stripped coefficients of each for the sixth powers.
Hence
$$F=1+s\bar h\bar a^5/\bar e^6
      \equiv 1+sU = s(U+s)\pmod{t^{109}}.$$
The reader also checks the direct numerator of F against J
through their first nonzero terms. These longer checks at 196
and the E readings are diagnostics only. Step 2 computes J by
addition from H,A alone.

## Prefix lengths and scope

For each x,s and individual projected H head, [census.py](census.py)
tries clipped first-offset readings of lengths 0,73,109 from the
head. It pools odd head signs when either orientation is allowed.
These are all possible changes of the order test through 108.
The following counts are numbers of keys by their least sufficient
length for this test, including the four pooled keys at 197.

| Action | Skip | 73 | 109 |
|---|---:|---:|---:|
| Either sign | 23 | 2 | 14 |
| Tangent | 25 | 2 | 18 |

The certificate lists every nonempty test. The maximum of k plus
the required length is 300 in either action. Truncating the
51-key decoder one step earlier leaves two ambiguous keys.
This only proves failure of the shorter decoder. A lower bound
for the whole orbit requires a simultaneous substitution witness.

The computation uses [Cycle 37 rows](../../../contact37/rows.py),
the [Cycle 38 parent reconstruction](../../../contact38/parent.cpp)
and its [child law](../../../contact38/abstract.py). All 245760
rows are read, including the fixed initial zero state. This is
a finite check conditional on those earlier reductions. From the
repository root with Python 3.9+, assertions, Bash and C++17 run

```sh
bash research/chapter18/knowledge-jet/kj2/population/replay.sh
```

Optionally supply an absolute path to existing Cycle 37 rows.

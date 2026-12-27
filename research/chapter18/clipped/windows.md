# What the two measurements remember

Base `a6d738959f616d3bbec24ae5c1f994fda1218dee` · [Cycle 5 windows](../paths/README.md) · [Full comparison](comparison.txt)

**A choice of coefficients can preserve contact while losing the last
digit.** Restrict the starting word T to [vertex 397](../comparison/README.md).
The orders are $(54,108)$ and the trigger is positive. Use the original
parameter throughout. Write $g=A+B$ and $E=B-A^2$. Append
`02110220011` or `02110220022`. The signed reading below is the matching
excess J together with its first residual coefficient divided by the final
leading sign of B. Both endings give the same reading after this division.

For measurements M and N on these words, say **M determines N** when
any two words agreeing on M also agree on N. This is directional.
Equivalence requires both directions.

| Measurement | Distinct readings | Determines signed contact? | Determines last digit of T? |
|---|---:|---|---|
| g through 72, E through 132 | 11 | yes | no |
| g through 78, E through 126 | 14 | yes | yes |
| Signed contact | 4 | yes | no |
| J alone | 3 | no | no |
| Last digit | 2 | no | yes |

The 14-class measurement determines the 11-class one. Three of the
11 classes split when more of g is read. Two of the 11 contain both
last digits. For example, `2112212` and `2122211` agree on the first
window and have signed contact $(234,-1)$. Their last digits are 2
and 1. Conversely `1111112` and `1212122` end in 2 but have different J.
Even J and the last digit together can lose the coefficient, as
`1111112` and `2112212` show.

## Four fixed readings suffice

Inside the 14-class measurement the unique minimum fixed subset
recovering the last digit is
$$
(g_{54},g_{72},g_{78},E_{126}).
$$
The same subset recovers signed contact and the entire 14-class
measurement. The [last fourteen rows](comparison.txt) are a decoder.
Trit 2 represents $-1$. Since B starts at 108, the three g readings
are also coefficients of A. The fourth is a discrepancy coefficient.
These are four queries to the indicated series. Forming E from raw
A and B may itself require additional coefficients. The minimum is
among fixed subsets of the second window, with no assertion about
adaptive queries, other functions, or other vertices.

## Why this decoder survives a change of parameter

The computation checks a stronger support property on every one of
the 14 classes. Through degree 78 the only possible exponents of g
are 54, 72 and 78. Through 126 the only exponent of E is 126.
For an invertible parameter change $f(t)=u t+O(t^2)$ over
$\mathbb F_3$, the first possible correction to $u^n t^n$ in
$f(t)^n$ has degree at least $n+3^{v_3(n)}$, by Frobenius.
For $n=54,72$ this is 81 in both cases. All four exponents are
even, so $u^n=1$. Also E transforms by composition since it is a
polynomial in the two response coordinates. The four readings are
therefore **invariant under every invertible change of parameter**.
With the vertex promised, the last digit can be read without knowing
the original local parameter. The response coordinates remain labeled.

This argument does not assume the reparametrized series arise from
another Witt word. It does require an invertible change. For instance
$f=t^3(1+t^2)$ sends $g_{54}t^{54}$ to a series with coefficient
$2g_{54}$ at 216. Thus simply tripling the index of the 72 reading
would give $g_{72}+2g_{54}$, although normalized contact is preserved.

## How the all-length claim was checked

From the repository root with Python 3.9+, C++17 and assertions enabled,

```bash
set -eo pipefail
cd research/chapter18/clipped
python3 -B compare.py | diff -u comparison.txt -
```

[compare.py](compare.py) takes the reverse closure of vertex 397 and
uses the [complete finite rows](../paths/scan.py) through 134, with
the same [graph and precision assumptions](../spectra/README.md).
The queue closes at 3,883 vertex and row pairs. Inspect **every incoming
edge** to 397 before deduplicating the child, so two last digits cannot
be merged away. Each of the 917 tested edges has a representative.
Every longer path has the same future as its retained state. No parameter
alignment is used. These counts describe a finite calculation, not
frequencies of words.

For each ordered pair of measurements, the output counts classes of the
first containing multiple values of the second and gives a conflicting
pair when possible. After verifying that the 14 keys determine all
the listed outputs, test subsets of their nonconstant coordinates in
increasing size. Constant coordinates cannot improve a minimum.
The separate Python integer-ghost implementation checks both windows
for a representative of every key. It checks the inputs, while the
signed contact rule uses the cycle-five transfer.

## Removing the vertex assumption

Now take **every** T of orders $(54,108)$. Write $s$ for the leading
sign of B. Orient by setting $g=s(A+B)$ and $E=sB-A^2$.
Append `0211022` for positive s or `0122011` for negative s,
then either 0011 or 0022. As above, divide the matching residual
coefficient by the leading sign of the final B.

| Data retained after orientation | Classes | Classes with ambiguous signed contact | Classes with ambiguous last digit |
|---|---:|---:|---:|
| Four readings | 24 | 0 | 24 |
| Four readings and s | 48 | 0 | 0 |

Thus **the original orientation carries arithmetic information lost
in the contact calculation**. For instance `1111111` and `2212222`
agree after orientation and give $(216,-1)$ but have opposite
triggers and opposite last digits. Retaining the trigger distinguishes
every last digit. It still does not determine the graph vertex in
one of the 48 classes. The words `2111122` and `02111122` reach
vertices 475 and 481 with identical readings, sign and last digit.

[extend.py](extend.py) repeats the incoming-edge calculation with
all eleven targets. The [decoder](extended.txt) follows 3,336 incoming
edges in 6,940 reachable product states. Its last columns give J,
normalized coefficient, last digit and possible vertex indices.
Run `python3 -B extend.py | diff -u extended.txt -` in this directory
with pipefail enabled. The support check permits E to vanish through
126 on this larger domain. The same invariance proof still applies,
since s comes from degree 108, which is even. The four readings
together with s are equivalent to retaining the oriented windows
through 78 and 126 together with s. These conclusions require the
starting orders and labeled coordinates, without a vertex promise.

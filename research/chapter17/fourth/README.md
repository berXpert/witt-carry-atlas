# Why the fourth differences are nine apart

**Both branches have a difference at 26856.** For 120 it is the fourth.
For 210 it is only the third because the term at 26811 is absent.
The next term arrives nine degrees later. The spacing comes from two
cubings acting on consecutive positions in the six-digit carry.

## A six-digit rule

Use the four singleton pairs from the [first separating window](../holdout/README.md).
Read digits from the left. Write ? for either 1 or 2 and let $A$ be
the carry of the **first six digits**. Over the ternary field set
$A=s t^{24} u$ with $u(0)=1$. The difference $D$ is the response of
the lexicographically smaller word minus the larger.

| First twelve | Remaining six, left and right | $s$ | $u$ through degree 9 |
|---|---|---:|---|
| 12011?212211 | 211212 and 221121 | −1 | $1+t^3-t^6-t^8$ |
| 21022?121122 | 112212 and 122121 | 1 | $1-t^8-t^9$ |

For these pairs the [calculation](derive.py) gives

$$
\boxed{D=t^{26784}(t^{54}-u^9)\pmod{t^{26866}}.}
$$

Frobenius multiplies every exponent of $u$ by nine. In particular
degree 3 becomes 27, degree 8 becomes 72 and degree 9 becomes 81.
Degree 6 interacts with the fixed offset 54, leaving a nonzero term
on both branches. Thus the offsets from 26784 are

| Branch | First | Second | Third | Fourth |
|---|---:|---:|---:|---:|
| 120 | 0 | 27 | 54 | 72 |
| 210 | 0 | 54 | 72 | 81 |

Digit six can vary without affecting this prediction. The four pairs
come from the earlier census. The calculation explains their fourth
differences. The [other 23 pairs](../prediction/README.md) have to be
checked separately to establish the global threshold in this family.

## Derivation and precision

Start with the [signed suffix polynomial](../suffix4/README.md) at
$e=1$. Its next possible weight is 166, starting at degree 26892.
Thus the same formal polynomial suffices here, with more precision
required in its inputs. Pull back through digits 11–12 and 9–10,
giving a polynomial $P$ in the eight-digit $A_8,Z_8$.

At each step the old $A,Z$ have weights 4 and 9 in units of $d/4$.
The [two-unit transfer](../localization/README.md) gives new weights
12 and 27, with errors starting at 24 and 36. For a power $i>0$ the
relative error order is multiplied by at least $3^{v_3(i)}$ because
of cubing. The script checks these bounds term by term before each
substitution.

**The six-digit step needs a correction.** Let $B$ be the six-digit
second row in the notation of the transfer, $p,q$ digits 7 and 8,
$X=B-pA^2$ and $U=A^3+pA^4+A^5-qX^2$. Direct integer ghost recursion
at lengths six and eight gives, for the four prefixes,

$$
A_8=U+s t^{108}+O(t^{124}),\qquad
B_8=X^3+qX^4+O(t^{196}).
$$

Using $Z_8=B_8-\beta_8 A_8^2$, the script evaluates $P$ twice,
with the true $A_8$ and with $U$ in its place, updating $Z_8$ each
time. The true value minus the uncorrected one is $t^{26730}$
through degree 26865. Dropping the correction would introduce a
spurious earlier difference. The truncation checks cover both
evaluations. The script uses no response row beyond length eight.

For clarity, the formal uncorrected substitution at length six
gives the following terms. Here $B=Z=s t^{54}v$ with
$v=1+O(t^{12})$, verified by the same ghosts. Set $c=[t^3]u$.
The last column divides each row by its starting power of $t$
and keeps only degrees visible through 26865.

| Start | Terms | Normalized contribution |
|---:|---|---|
| 26244 | $-B^{486}+sA^{729}B^{162}$ | 0 |
| 26568 | $-A^{864}B^{108}+sA^{1107}$ | 0 |
| 26730 | $-A^{567}B^{243}-sA^{810}B^{135}+A^{1053}B^{27}$ | $-1$ |
| 26784 | $-A^{1116}$ | $-u^9+c t^{81}$ |
| 26838 | $-A^{855}B^{117}-sA^{1098}B^9$ | $1-c t^{27}$ |
| 26856 | $-A^{876}B^{108}+sA^{1119}$ | 0 |

For the 26784 row, $1116=9\cdot124$ and
$u^{124}=u(u^3)^{41}=u-c t^9\pmod{t^{10}}$.
At 26838, $855=9\cdot95$ and $1098=9\cdot122$, with both
quotients congruent to 2 modulo 3. The two terms involving $c$
cancel at 26865. The ghost correction cancels the 26730 row.
This leaves the displayed six-digit rule.

## Replay

From the repository root with assertions enabled, run

```sh
python3 -B research/chapter17/fourth/derive.py | diff -u research/chapter17/fourth/results.txt -
```

The script computes the four signed differences before checking
the singleton pair names against the saved list. This is a finite
arithmetic derivation conditional on the two-unit identities.
It makes no assertion that the same formula holds for other lengths.

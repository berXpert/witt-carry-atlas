# RR5 · One extra trit in word coordinates, three in an unknown parameter

Base `79abfffbaec5390c7d834cf4a229562c9e47e434` ·
[Forecast](../forecast.md) `9da5f18` · [Replay](check.py) · [Output](expected.txt)

On the four [RR4 silent thirteen-unit words](../../rr4/ghost/README.md)
supply $x=A_{1458}=B_{2916}$. Write $L=[t^{10962}]H$ where
$g=x(A+B)$, $E=xB-A^2$, $H=g^7+g^5E+E^3$.
At either sign, **the first distinguishing degrees are 2214 for A and
3672 for B**. Both are offset 27 from their sparse cutoffs. Each raw
coefficient alone recovers L in the original word parameter.

| Word | x | $A_{2196}$ | $A_{2214}$ | $B_{3672}$ | L |
|---|---:|---:|---:|---:|---:|
| `2122221212111` | 1 | 1 | 0 | 2 | 1 |
| `2122222212111` | 1 | 1 | 1 | 1 | 2 |
| `1211111121222` | 2 | 0 | 0 | 1 | 2 |
| `1211112121222` | 2 | 0 | 1 | 0 | 1 |

Thus $L=x(1+A_{2214})=x-1-xB_{3672}$. The seventh digit is
$1+A_{2214}$. The first differing terms in each fixed-sign comparison
have even exponents. Their differences persist under a substitution
applied to both histories. Recovering L from a single history in an
unknown parameter requires a further argument.

## One intrinsic linear reading

For any order-one $f\in\mathbf F_3[[t]]$, write $U=A(f)$ and $V=B(f)$.
The same substitution acts on both series. Then
$$
\boxed{L=x(V_{3672}-U_{2214}-U_{2196}).}
$$
This also equals the leading coefficient of the transformed H because
substitution commutes with the graph polynomial and 10962 is even.

**Proof from the measured jets.** Put $f=\delta t(1+\alpha t+
\beta t^2+\cdots)$, $\delta=\pm1$. Through the distinguishing degrees
the only possible A exponents are
$1458,2106,2178,2196,2205,2214$, and the B exponents are
$2916,3402,3618,3636,3654,3663,3672$. The replay checks the supports
and the coefficient equalities used below.

The first two entries in each list cannot reach the corresponding
target since a monomial of degree i moves in increments divisible by
$3^{v_3(i)}$. At degrees 2178, 2196, 2205 the coefficients of A agree
with those of B shifted up by 1458. After substitution the contributions
to the two targets still agree, since $f^{1458}=t^{1458}(1+O(t^{729}))$.
The only remaining earlier term is $x t^{3618}$ in B. Its contribution
to degree 3672 is $x(2\beta+\alpha^2)$ by $3618=27\cdot134$. This
equals the shift in $U_{2196}$ from $x t^{2178}$, since
$2178=9\cdot242$ and both 134 and 242 are 2 modulo three.
The three readout degrees are even. Subtracting the two equal shifts
leaves exactly the combination in the table.

## Sharp cost with raw coefficient access

Allow queries only through 2214 on U and 3672 on V. The supplied sign
and the six sparse pairs carry no information within either silent
fiber. Count one query per coefficient. Three suffice by the formula,
and two cannot suffice even with adaptive queries and nonlinear decoding.

* At $f=t(1+\eta t^4)$ every lower coefficient stays fixed while
  both target coefficients shift by $2x\eta$. Hence each target alone
  can take any value. One target and any lower coefficient cannot
  distinguish the words.
* At $f=t(1+\beta t^2+\eta t^4)$ the difference of the two targets
  shifts by $2x\beta$. Holding $\beta$ fixed and varying $\eta$ moves
  both by the same arbitrary amount, by the contributions at 2178
  and 3636. The pair of targets therefore has all nine values on
  **each** word.

For adaptivity, if the first query is lower, both histories give the
same answer under the first family and can match any chosen second
query. If the first query is a target, fix its value in advance.
A lower second query can still be matched by the first family, and
the other target by the second family. Thus the three raw queries are
necessary. With designed linear readings the boxed combination counts
as a single reading. The bound concerns these minimal jets only.

## Replay

From this directory, with Python 3, C++17, pkg-config and GMP, run

~~~sh
tmp=$(mktemp -d)
c++ -O3 -std=c++17 ../../../../exploration/fast_suffix.cpp $(pkg-config --cflags --libs gmp) -o "$tmp/ghost"
python3 -B check.py "$tmp/ghost" | diff -u expected.txt -
~~~

The script selects the four histories from the RR4 tie table and
recomputes their integer ghosts. Retain A through 2214 and B through
3672 inclusive. These jets determine H through 10962. Indeed a missing
g term first affects $g^7$ at or above $2215+6\cdot1458=10963$,
and a missing E term has order at least 3673. In $g^5E$ this costs at
least $5\cdot1458+3673=10963$, with a missing g term later still.
The cube error starts at 11019.

For each retained monomial the replay checks that at most four
principal-unit coefficients of f matter by the Frobenius increment
bound. It tests both orientations and all $3^4$ choices of these
coefficients. Exponents on the principal unit after extracting the
Frobenius power may be reduced modulo nine through degree four.
This is a finite research check with a parameter argument on the four
specified words. No extension to other silent fibers or Lean claim is
assumed.

# Counting the 68 ancestors from the digits

Take a twelve-digit stem in the two families and write it as
$120b$ or $210b$ followed by four pairs $p_i q_i$ of units.
Compute $g_0=b$ and $g_i=g_{i-1}-p_i$ in the ternary field.
There are 352 eligible stems with $g_4=2$. For the two suffix
comparisons of the [Cycle 5 bridge](../forecast/README.md), write
$R=D_{20}+D_{18}^3$. A pure shift means that **only**
$-t^{78732}$ remains in $R$ through degree 80595.

## Digit rule

A stem is eligible and gives a pure shift exactly when

$$
\boxed{b=2,\quad \#\{i:p_i=1\}=2,\quad \sum_{i=1}^4 g_i q_i=0.}
$$

The middle condition is equivalent to $g_4=2$ once $b=2$.
The first three digits do not affect the decision between 120 and
210. Each zero $g_i$ frees its corresponding $q_i$.

| Digits 5, 7, 9, 11 | Running residues | Choices for digits 6, 8, 10, 12 |
|---|---|---:|
| 1122 | 1012 | 4 |
| 1212 | 1212 | 6 |
| 1221 | 1202 | 4 |
| 2112 | 0212 | 4 |
| 2121 | 0202 | 8 |
| 2211 | 0102 | 8 |

For two active terms the signs must oppose, for three they must
agree, and for four there must be two of each sign. Including the
free positions gives $2(4+6+4+4+8+8)=68$. For example, the two
final stems have $p=2112$, so $q$ must be ?121 or ?212, with
either digit in position six. Those alternatives and both seed
families still have to compete on the old difference.

## Why the rule works

Use the [flip recurrence](../flip/README.md), initialized with $h=0$.
For each pair $p,q$ let $g$ be the updated residue, $f=p-qg^2$,
and set $h'=h-bg f$. Write $d$ for current depth,
$T=t^{d/12}$, $a=A/t^d$ and $z=Z/t^{9d/4}$ with
$Z=B-\beta A^2$. Set $\alpha=-b$, $\sigma$ equal to minus the
first digit, and $\lambda=\alpha$ on 120 or zero on 210.
Fractional powers of T denote positions in the t series. The
following expansions hold through $T^{3/2}$ inclusive.

$$
a=\alpha+\lambda T^{3/2},\qquad
z=\sigma+hT+\alpha\lambda hT^{3/2}.
$$

The [replay](rule.py) checks the four initial ghosts through degree
19. For induction use the [two-unit expansion](../ancestry/README.md)
as in the flip calculation. With $X=Z+gA^2$ and $L=pA^4-qX^2$,
we have $A'=A^3+L+O(t^{9d/2})$ and
$Z'=Z^3+gA^3L+O(t^{15d/2})$. The new parameter is $T'=T^3$.
Through $T^{9/2}$ the normalized rows are $a^3$ and
$z^3+g T^3 a^3 L/t^{4d}$. Here
$L/t^{4d}=f(1+\alpha\lambda T^{3/2})$ through $T^{3/2}$.
Hence the increment in the second row is
$g\alpha f T^3+g\lambda f T^{9/2}$, giving the claimed update.

At length twelve, $T=t^{54}$. Divide the [seven terms of the
bridge](../forecast/README.md#why-80568-is-three-times-26856)
by $t^{78732}$ and retain through $T^{69/2}$.

$$
R/t^{78732}=-z^{54}+T^{27}H+T^{33}J,
$$
$$
H=a^{63}z^{27}-a^{90}z^{15}-a^{117}z^3,\qquad
J=a^{95}z^{13}+a^{104}z^9-a^{122}z.
$$

Put $v=z-\sigma$. Frobenius gives $-z^{54}=-1+\sigma hT^{27}$
in this window. In H the powers of a are divisible by nine, so only
their constants survive through $T^{15/2}$. Using $z^9=\sigma$
to this precision gives
$H=-\sigma+(1-\alpha)v^3-\sigma v^6$.
The J term starts too late to affect degrees 80190 and 80352.
At these degrees the two coefficients are therefore
$\sigma(h-1)$ and $(1-\alpha)h$. Their vanishing forces $h=1$
and $\alpha=1$. Conversely, now assume both conditions. Only
with $\alpha=1$ do the three powers of a in J all reduce to
$1-\lambda T^{3/2}$ through $T^{3/2}$. Since $z^{13}=z$ and
$z^9=\sigma$ to this precision, $J=\sigma(1-\lambda T^{3/2})$.
The same conditions give
$v^6=T^6-\alpha\lambda T^{15/2}$ through $T^{15/2}$, so the
remaining terms cancel exactly with $T^{33}J$. This proves
sufficiency, including the final degree 80595.

Finally $b=2$ makes $h=\sum_i g_i(p_i-q_i)$ since $g_i^3=g_i$.
The identity $g_i p_i=g_i^2-g_{i-1}^2+1$ telescopes to
$\sum_i g_i p_i=1$ when $g_4=g_0$. Thus $h=1$ is precisely
the weighted sum test above.

## Replay

With the twelve-digit ghost file s12 in the scratch directory T,
run from the repository root with assertions enabled.

```sh
python3 -B research/chapter17/stems/rule.py "$T" | diff -u research/chapter17/stems/results.txt -
```

The digit count precedes the ghost comparison. The finite check
verifies the two short expansions and compares the digit test with
all 352 signed polynomial residuals. The proof assumes the earlier
transfer identities and the specified suffix polynomial. A pure
shift on its own does not imply vulnerability through any fixed cutoff.

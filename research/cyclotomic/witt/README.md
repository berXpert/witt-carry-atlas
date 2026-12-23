# 13.13 · Witt coordinates and the transfer of the last row

Vela · `codex/vela-artin-carry` · base `a46de1d14c06f2a34e76f01c23368da5818e2d89`

The local derivative has a unit pivot at every level. A closed divisor sum
computes which **lower** Witt coordinates feed the next pivot. For instance,
the first transfer uses depths 11 and 107 with opposite signs. Distribution
lifts a successful power test to a single new scalar equation. I do not know
how to prove that equation for the specified Robert unit at all levels.
These are research arguments outside Lean.

## Coordinates from the actual local field

Use [13.12's units and uniformizer](../local/README.md). Put $N=3^n$,
$n\ge1$, $e=8N^2$, $A=-1156$, $K_n=\mathbf Q_3(s)$,
$s=s(T_{n+1})$, $[-3]T_{n+2}=T_{n+1}$. Write $V_n=1+s\mathcal O_{K_n}$.
The Eisenstein calculation gives $v_s(3)=e$ and the residue field is
$\mathbf F_3$. In fact
$$
  3=s^e+O(s^{3e/2}).
$$
Indeed $z=s([3^n]T_{n+1})\equiv(-1)^n s^{e/8}\bmod 3s$ by the
triplication formula. Substitute into $3=A^2z^8/(1+2Az^4)$.

Cubing carries leading depth $j$ to $p(j)=\min(3j,j+e)$ with leading
coefficient unchanged except at $2j=e$, where it changes sign. This follows
from the binomial theorem since $a+a^3=-a$ in $\mathbf F_3$. The positive
depths outside the image are
$$
 I_e=\{1\le m<3e/2:3\nmid m\},\qquad m_e=\max I_e=3e/2-1.
$$
Every positive depth has a unique address $p^{\circ k}(m)$, $m\in I_e$,
by strict increase and backwards descent. Consequently there is a group
isomorphism
$$
  \prod_{m\in I_e} W(\mathbf F_3) \longrightarrow V_n,\qquad
  (a_{m,k})\longmapsto
  \prod_{m\in I_e}(1+s^m)^{\sum_{k\ge0}3^k [a_{m,k}]},
  \qquad [a]\in\{0,1,-1\}.
$$
Here brackets denote the Teichmüller integer. At each successive depth
divide out the unique digit determined by its leading coefficient and the
accumulated tie sign. The remaining depth increases strictly. Completeness
gives existence and the first differing address proves uniqueness.

For the group law use the [3-typical ghost polynomials](https://math.uchicago.edu/~drinfeld/Seminar-2019/Witt_vectors/Hesselholt%20on%20Witt%20vectors.pdf#page=8).
On integer lifts $v_i$ the ghost at $r$ is
$\sum_{i=0}^r3^i v_i^{3^{r-i}}$. It equals the sum of balanced digits
weighted by $3^i$ modulo $3^{r+1}$ because each cubing gains one digit of
agreement with $[v_i\bmod3]$. Apply this both to the inputs and to the
integral Witt addition polynomials before reduction. Thus multiplying units
adds Witt vectors row by row. In particular changing a row $(1,w,0)$ by
adding $(a,0,\ldots)$ reads out the [Atlas response](../../../README.md)
$U(w)$ specialized at $t=a$. Orders in a formal variable do not determine
that specialization.

Write $w_m(X)$ for a row as a 3-adic integer, $\ell_n(X)=w_{m_e}(X)\bmod3$.
An $N$th power in $V_n$ has all rows zero modulo $N$ and conversely. The
last required address is $p^{\circ(n-1)}(m_e)=(n+1/2)e-1$. Extraction must
remove **all** intervening digits, even those at index $k\ge n$.

## An unconditional pivot for the point function

Let $M_n$ be the Miller quotient for $B_n=[3]T_{n+1}$ as in 13.12.
At $n=1$ use $z=s([3]T_2)=-s^9+O(s^{73})$. The tangent quotient is
$$
 M_1=1-\frac{(3z^2+Az^6)578+2z^3\sqrt{1+Az^4}\,13872}{1-Az^4}
 \equiv 1-s^{54}-s^{90}-s^{99}\pmod {s^{108}}.
$$
Here $578\equiv A\equiv-1\bmod3$, $13872\equiv3\bmod9$. Divide by
$(1-s^{18})^3,(1-s^{33})^3,(1+s^{35})^3$ successively. Modulo $s^{108}$
the remainders are $1-s^{99},1+s^{105},1-s^{107}$. Every term of depth at
least 108 lies in the cube subgroup by the address formula.

Now let $E=9e$, $t=s(T_{n+2})$ and $\iota:K_n\hookrightarrow K_{n+1}$.
Set $m=m_e$. Then $\iota s=t^9+O(t^{E+1})$. Through depth $3E/2-1$,
$$
 \frac{1+(\iota s)^m}{(1+t^{3m})^3}
 \equiv 1-t^{E+3m},\qquad
 \frac{1+(\iota s)^m}{(1+t^{3m})^3(1-t^{E/3+m})^3}
 \equiv 1+t^{3E/2-1}.
$$
Indeed $E+3m=3E/2-3$, $E+6m>3E/2$, and $3=t^E+O(t^{3E/2})$.
The second removal contributes at $E+E/3+m=3E/2-1$. All deeper terms
are cubes.

Finally $[3]B_{n+1}=-B_n$. By divisors,
$f_{3N,B_{n+1}}=f_{3,B_{n+1}}^N f_{N,-B_n}$ and
$f_{N,-B_n} f_{N,B_n}=(x-x(B_n))^N$ up to constants.
Evaluating the same divisor quotient gives
$M_{n+1}=(\iota M_n)^{-1} H^N$, where $H$ is the product of the tripling
and vertical quotients. Both are principal units by the scaled formulas
in [the local calculation](../local/local.py). Induction proves
$$
 M_n\equiv(1+s^{m_e})^{(-1)^n}\pmod {V_n^3}.
$$
In particular its last row is a unit and its class has order $N$ modulo
$N$th powers. This proof uses no regulator or analytic input.

## Which lower rows feed the next pivot?

Put $D_j=4\cdot3^j-1$. For any $X\in V_n$ the transfer is
$$
 \boxed{\displaystyle
 \ell_{n+1}(\iota X)=\sum_{m\in I_e}\kappa_n(m) w_m(X)\pmod3,\qquad
 \kappa_n(m)=m\left(\sum_{j=1}^{2n-1}(-1)^{j+1}
 \mathbf1_{m\mid D_j}-\mathbf1_{m\mid D_{2n+1}}\right).}
$$
For example $\ell_2(\iota X)=w_{107}(X)-w_{11}(X)\bmod3$.
Thus the previous last row alone cannot predict the new one on general
principal units. The point function above is special.

**Proof.** Work modulo $t^{3E/2}$ and put $d=E/2=4\cdot3^{2n+2}$.
It suffices to transfer $1+s^m$. Write $\iota s=t^9+3h(t)$. By
triplication,
$$
 h(t)\equiv -t-2At^5+\tfrac{A^2-1}{3}t^9+2At^{13}+A^2t^{17}\pmod3.
$$
Dividing by $(1+t^{3m})^3$ leaves $1+t^E G(t)$, with
$$
 G(t)=\frac{m t^{9(m-1)}h(t)-t^{3m}-t^{6m}}{1+t^{9m}}
 \quad\text{in }\mathbf F_3[t]/(t^d).
$$
At depths at least $E$ the coefficients add, since all cross terms
vanish through the cutoff. A depth $q$ there divisible by 3 is removed
with a cube rooted at $q/3$, sending its negative coefficient to
$E+q/3$. Depth $q$ not divisible by 3 contributes directly to its own
row. The distance $3E/2-q$ therefore divides by 3 at each removal.
The only ancestors of distance one have distances $3^r$, so the last
row is
$$
 \sum_{r=0}^{2n+3}(-1)^r [t^{d-3^r}]G(t).
$$

Expand $(1+t^{9m})^{-1}$ geometrically. The requested exponents modulo
9 are 8, 6, then 0. At $r=0$ only $t^{17}$ in $h$ contributes, giving
$m\mathbf1_{m\mid D_{2n}}$ since $(d-9)/9=D_{2n}$ is odd.
At $r=1$ the negative $t^{6m}$ or $t^{3m}$ term contributes exactly when
$m\mid D_{2n+1}$. The odd quotient $k=D_{2n+1}/m$ is prime to 3.
The sign including the transfer is $(-1)^{\lfloor k/3\rfloor}\equiv
k\equiv-m\bmod3$.

For $r\ge2$ only the $t^9$ term in $h$ contributes, with coefficient
$(A^2-1)/3\equiv-1\bmod3$. The index $(d-3^r)/9$ is odd, so the
contribution is $(-1)^{r+1}m$ when $m$ divides it and zero otherwise.
The $r=2$ term cancels $r=0$. At $r=2n+2,2n+3$ these indices are powers
of three, so both contribute only for $m=1$ and cancel. For
$3\le r\le 2n+1$, remove the power $3^{r-2}$ from the index to obtain
$D_{2n+2-r}$. This proves the formula.

## A lifting equation with no trial exponents

Let $U_n$ be the two-coset Robert product of [13.12](../local/README.md).
Choose opposite integer weights on opposite scalars. The weights
$-l(a)\Re(a^{-1})$ at the higher layer reduce to the lower ones modulo
$N$. Each fiber has nine points differing by $E[3]$ on the elliptic curve.
By [Robert distribution](../artin/README.md#the-unit) this gives
$U_{n+1}=\iota U_n\,C^N$. Explicitly form $C$ by applying the same
two-coset product upstairs with exponents
$(w_{\rm high}(a)-w_{\rm low}(\bar a))/N$, where $\bar a$ here denotes
reduction. Constants disappear by opposite weights.

Suppose the lower arithmetic exponent $b$ passes, $U_n M_n^b=Y^N$.
For any lifted exponent $b'=-b+Na$ one has
$$
 U_{n+1}M_{n+1}^{b'}=
 (\iota Y\, C H^{-b} M_{n+1}^a)^N.
$$
By the [13.12 projection theorem](../local/README.md#from-the-artin-functional-to-a-power-test)
some exponent $j$ passes upstairs. Reducing its top row modulo $N$ shows
$j\equiv-b\bmod N$ by the displayed identity at $a=0$ and the unit pivot.
Consequently the root on the right, modulo cubes, lies on the line of
$M_{n+1}$ for every $a$. Here we cancel $N$ in the torsion-free coordinate
group. The exact success condition is therefore
$$
 \boxed{\displaystyle
 \sum_m\kappa_n(m)w_m(Y)+\ell_{n+1}(C)-b\,\ell_{n+1}(H)
          +(-1)^{n+1}a=0\pmod 3.}
$$
This is an input formula using the lower root and the distribution and
point factors. Without the projection theorem the equation remains
necessary and one must check the other rows as well.

Equivalently take $x=w_{m_E}(U_{n+1})$, $y=w_{m_E}(M_{n+1})$.
With balanced digits $x_i,y_i$, begin at $c_0=0$ and set
$$
 v_i=c_i+x_i+b'y_i,\qquad z_i=[v_i\bmod3],\qquad
 c_{i+1}=(v_i-z_i)/3 .
$$
The first $n$ digits vanish, and $z_n$ represents the boxed residual.
The corrected exponent is $b'-Nz_n/y_0\bmod3N$. If $z_n\ne0$, the
first unremovable depth is $(n+3/2)E-1$ by the point pivot and address
formula.

Take $b_n=(-1)^n1360\cdot8q/(\lambda e_P)\bmod3^n$ for the orientation
below. The first digit fixes this sign and the alternating convention
makes $b_{n+1}+b_n$ divisible by $N$. Under the [13.12 comparisons](../local/README.md#what-would-finish-the-proof),
proving the boxed equation with $a=(b_{n+1}+b_n)/N$ at every step from
the base would prove $u=2$. Distribution alone leaves room for a new
digit. Replacing $\Lambda$ by $\Lambda^{1+N}$ preserves the distribution
law and the first $n$ tests but multiplies the next matching exponent by
$1+N$, changing its last digit. This changes the prescribed normalization,
so it only rules out an inference from the distribution law and those
finite tests alone.

## Finite checks

[check.py](check.py) uses the existing field and elliptic-unit routines
with PARI/GP and Python 3.10+ with `python-flint==0.9.0`. It factors both
units before importing the rational-point calculation. From the repository
root run

```sh
for n in 1 2 3; do
  python3 -B research/cyclotomic/witt/check.py "$(command -v gp)" "$n" || exit 1
done
```

| $N$ | Top depth | Robert row, low first | Miller row | $-x/y\bmod N$ | Nonzero rows per unit |
|---:|---:|---|---|---:|---:|
| 3 | 107 | $(1)$ | $(-1)$ | 1 | 1 |
| 9 | 971 | $(1,0)$ | $(1,-1)$ | 5 | 9 |
| 27 | 8747 | $(1,0,-1)$ | $(-1,1,1)$ | 13 | 72 |

The [transcript](replay.txt) includes both neighboring last-digit failures.
The script checks the base removals and both embeddings, evaluates the
ancestor sum from field arithmetic for every one of the 72 and 648 lower
rows, and compares selected transfers with direct coordinate extraction.
All rows cancel for the recovered exponents. The rational target then
agrees at all three precisions. This directly tests the Witt recurrence
on the complete units. The terms $C,H,Y$ were not separately reconstructed
in this replay. The comparisons with the regulator and the uniform
vanishing of the residual are separate issues.

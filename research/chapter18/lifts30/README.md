# Two parent formulas need degree four

Vela · base `e4728979bf40f90815ada9cd5251f99e771cf546` ·
[Forecast](prediction.md) at `a0ffe68` · [Replay](expected.txt)

**The least possible maximum degree is four.** Both formulas use
just parent degrees 405,406,407,408,414,423. The measured child
chooses one of them with one bit. The lower bound holds even
on one mixed signature and allows all parent slots through 423.

## Model

Use the [two mixed classes](../lifts29/README.md) of signatures
`1110000` and `2110000`, with first sign s, from arbitrary initial
zeros and eleven unit digits reaching a tie. We classify the original
width-81 parent orbits at $r=0$. Apply any common invertible
ternary substitution to a representative and all its series.
By [Paper II §9](../synthetic2/README.md) the selector may use the
signature, low g through 728 and E through 1269. Each fixed formula
reads Y from 405 through 423. Endpoints are inclusive. Measure total
degree after reducing each variable by $X^3=X$. A chosen output must
be constant on each orbit, with different values for the two orbits.
The decoder may use the known child to interpret those two values.
No child coefficients are supplied to the formula itself. Earlier
Y slots are fixed within a signature and would not affect the bound.

## Linear signed shears

Write $e_i=t^i$. Through 423 the two actual orbits at the least
representative are
$$
 Z+u e_{405}+b e_{414}-\ell su e_{423},\qquad
 Z=s(e_{324}-e_{402}-e_{406}-e_{408}-e_{422}),
$$
where $u=\pm1$, b runs over the field and $\ell=0,1$ labels
the orbit. A sign can be absorbed into u. Follow it by a tangent
substitution $f=t+c t^2+k t^3+\cdots$. Put
$$
 (x,r,z,w,p,q)=(Y_{405},Y_{406},Y_{407},Y_{408},Y_{414},Y_{423}).
$$
The origin contributes $s(4-134)c=-sc$ at 405, and
$$
 x=u-sc,\qquad r=-s,\qquad z=-sc,\qquad w=-s(1+c^2).
$$
Indeed at 408 the k terms from degrees 402 and 406 have total
slope $-s(134+406)=0$. The squared c terms have coefficients
$-s\binom{134}{2}$ and $-s\binom{406}{2}$, respectively $-s$
and zero. Term 405 cannot contribute since its three-part is 81.

Consequently $c=rz$ has degree two. It cannot be affine on the
combined parent family since negating a parent preserves c and
exchanges the two signatures, so such an affine expression would
be constant. But $sc=-z$ and **$sc^2=r-w$** are linear. These
identities reduce the cost of taking a square inside a product.

## The two formulas

The 414 direction becomes $e_{414}+c e_{423}$. Write
$$
 a=su=s(x-z),\qquad T=q-cp,\qquad
 d=[t^{423}]Z(f)-c[t^{414}]Z(f).
$$
Then $T=d-\ell a$. The measured child determines d by §9.
Use the bit $[d=2]$, with these readings in bit order:
$$
 F=T+a(T^2-T),\qquad G=(T-2)^2.
$$

| d | Chosen formula | Orbit 0 | Orbit 1 |
|---|---|---:|---:|
| 0 | F | 0 | 1 |
| 1 | F | 1 | 0 |
| 2 | G | 0 | 1 |

Explicitly in parent-only variables the formulas are
$$
\begin{aligned}
 F&=q-rzp+(x-z)\big[-r q^2-zpq+(r-w)p^2+r q-zp\big],\\
 G&=q^2+rzpq+z^2p^2-q+rzp+1.
\end{aligned}
$$
These are reduced quartics. The identity for G uses $r^2=1$ on
the actual family. This is a menu controlled by a child bit.
It does not assign that degree to a polynomial computing the
bit from the child or to a joint polynomial.

## Lower bound for arbitrary selection

Fix one sign s and one shear c. Consider the three translations
of the canonical origin by arbitrary multiples of $e_{423}$
through the parent endpoint, followed by the same shear.
Step 17 supplies them since $Z_{406}$ is a unit. These are actual
transformed fibers. They share every other parent coefficient
outside $x,p,q$ and give all three d. In each fiber a runs over
both signs, p runs freely and $T=d-\ell a$.

A two-entry menu must assign the same formula to two translations
$i\ne j$. Suppose its reduced degree is at most three. Freeze
the other slots, use the affine coordinates $a,p,T$, reduce powers
and use $a^2=1$. The result is
$$
 U(p,T)+aV(p,T),\qquad \deg V\le2.
$$
Constancy on orbit zero forces $V(p,i)=V(p,j)=0$ for every p.
The degree in p is at most two, so these vanish as polynomials
and $V=\lambda(T-i)(T-j)$. If $\lambda=0$, orbit one at i
forces U constant across the two other T levels, including j.
At j it forces U constant across the levels other than j.
Their overlap would collapse all outputs. Hence $\lambda\ne0$.

In the original formula the coefficients of
$x p^2,xpq,xq^2$ must therefore be
$$
 s\lambda(c^2,c,1).
$$
Only these three cubic terms contribute to the part linear in a
and quadratic in $p,T$. Lower degrees, frozen variables and power
reductions cannot contribute there. In particular the triple
is independent of the frozen slots even if those slots reveal c.
Its last two entries recover c. Each cubic can cover two
translations at **only one** shear. The three shears require at
least three formulas, proving the bound for a two-entry menu.

## Reproduction and scope

From this directory with Python 3.9+ and assertions enabled:

~~~sh
set -eo pipefail
python3 -B check.py | diff -u expected.txt -
~~~

[check.py](check.py) tests the three translated fibers at every
shear and sign using the earlier twelve actual points per child.
It obtains the selector from E by inverting a prefix normalization
on the known origin. It also checks the reduced formulas on all
216 projected cases and enumerates the quadratic possibilities
for V at each pair of translations. The argument uses the earlier
finite arithmetic classification and the written prefix theorem.
No new Lean result is claimed.

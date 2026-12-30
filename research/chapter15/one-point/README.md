# Can one marked point recover the run placement?

Vela · proposed continuation of [C15.6](../../CONJECTURES.md#chapter-15) ·
base `00cc959a1a4ec78aa3c07050770d78cf041bdea3` (fetched `origin/main`).
[Finite check](check.py) · [Recorded output](results.txt)

**Conjecture.** Fix $k\equiv0,1\pmod3$ and let
$w=1^{2h}2\,1^{2(k-h)}2$ in low-to-high order, $1\le h<k$.
On $E:y^2=x^3-x$ over $\mathbf F_3$, the order of
$\mathcal C(A_w(x)\,dx/y)$ at **the single point $(1,0)$**
determines $h$. Here $A_w$ is coordinate $|w|+1$ of the Witt sum
$(1,w,0,\ldots)+[x]$. The experiment keeps the coordinate $x$ fixed.

## Why this question

* [Reflection](../../../lean/WittCarryAtlas/Geometry/Reflection.lean) is
  verified in Lean. The [reviewed two-run argument](../../geometry/two-run-excess-review.md#equality-criterion)
  gives the same order $m=4\cdot3^k$ in $s=x-a$ at $a=0,-1,1$ before
  Cartier. On the curve these are orders $2m$. None distinguishes $h$.
* Write $\mathcal C(A_w\,dx/y)=Q_w\,dx/y$ and $c_a=\operatorname{ord}_{x-a}Q_w$.
  The [reviewed C15.4 argument](../review/cartier.md) gives
  $c_0=c_{-1}<c_1$. This compares points for **one word**.
  C15.6 asks whether the pair separates **different words** at fixed $k$.
  At $k=4$, $h=1,3$ tie at $c_0=137$ but give $c_1=173,161$.
  The dependence on $h$ is already nonmonotone since $h=2$ gives 159.
* [Chapter 13](../../chapter13/ROADMAP.md) has a separate arithmetic
  question. Its signed reconstruction theorems have input hypotheses,
  and the 54-trit comparison for E34 leaves exact equality open.
  This proposal uses only the finite-field geometry. It needs no
  arithmetic normalization or conjecture about ranks.

## What depends on the elliptic curve?

Keep $s=x-1$ and $A_w(1+s)=\sum u_i s^i$ fixed, with $u_{-1}=0$.
Compare the marked cubics
$$
 y^2=f(s)=s^3+\alpha s^2+\beta s,\quad
 (\alpha,\beta)=(0,-1),(0,1),(1,-1),(-1,-1).
$$
All are smooth since $\beta$ and $\alpha^2-4\beta$ are nonzero.
At $s=y=0$, $s$ has order two in $y$ and $ds/y=2\,dy/f'(s)$
is a unit differential. The curve order is therefore twice the
$s$-order of the coefficient after Cartier.

**Local calculation.** Use $ds/y=f(s)\,ds/y^3$ and the
[Cartier rule of Achter and Howe, §2.2](https://arxiv.org/pdf/1710.10726#page=5)
on meromorphic differentials. Extract the coefficient of $s^{3j+2}$
in $fA_w$ to obtain
$$
 [s^j]Q_{\alpha,\beta}
 =u_{3j-1}+\alpha u_{3j}+\beta u_{3j+1}.
$$
In particular $\mathcal C(ds/y)=\alpha\,ds/y$.

* For $\alpha\ne0$ the first term is **always** at $j=m/3$ with
  coefficient $\alpha u_m$. All earlier indices use coefficients below
  $m$, and $u_{m+1}=0$ by reflection. These two ordinary curves lose
  placement information in this order for every eligible $k$.
* For $\alpha=0$ the common term vanishes. Let
  $p=\operatorname{ord}_s(s\,dA_w(1+s)/ds)$, the first occupied exponent
  prime to three. **If $p\equiv1\pmod3$**, both supersingular models give
  $c_1=(p-1)/3$ with coefficient $\beta u_p$. All earlier pairs vanish
  term by term. If $p\equiv2\pmod3$, the pair beginning at $p$ can
  cancel, so the derivative order alone needs a further check.

The classification follows from [Silverman's coefficient criterion, Chapter V, p. 148](https://www.dma.ens.fr/~benoist/refs/Silverman.pdf#page=165).
In characteristic three the tested coefficient is exactly $\alpha$.
These implications are short research arguments using the cited inputs.
They concern the specified marked models and this particular observable.
No claim about arbitrary changes of coordinate or higher coefficients is intended.

## Evidence and next experiment

The two archives agree in all shared fields on 45 rows through $k=9$.
The [review archive](../review/centers.txt) contains 33 eligible placements
through $k=10$. The respective counts of distinct $c_1$ at
$k=3,4,6,7,9,10$ are $2,3,5,6,8,9$, the full counts at every level.
The [first archive](../cartier/rows.txt) gives $p=3c_1+1$ for the 24
eligible placements through $k=9$. A fresh run of the existing G4 engine
gives the same relation in the nine remaining cases at $k=10$.

At $k=12$ the [origin recurrence](../cartier/check.py) predicts just
one repeated value among the eleven placements, $c_0=906201$ for
$h=4,7,10$. This is a recurrence prediction. We computed the other
center directly for these three inputs.

| $h$ | $p$ | first unequal pair | $c_1$ in $s$ | order on $E$ |
|---:|---:|---:|---:|---:|
| 4 | 3205216 | $(0,2)$ | 1068405 | 2136810 |
| 7 | 3219634 | $(0,2)$ | 1073211 | 2146422 |
| 10 | 3136528 | $(0,2)$ | 1045509 | 2091018 |

All three orders differ even though their first surviving pairs agree.
It leaves eight placements unmeasured at one. The G4 runs reuse an
existing implementation and are finite evidence, outside Lean.

1. Complete the eight remaining $k=12$ cases at one. Save the first
   derivative exponent and both trits of the first unequal pair. Replay
   the triple using a second ghost implementation with audited bounds.
2. Try to prove $p\equiv1\pmod3$ by following the differentiated ghosts
   in [equation (2)](../cartier/proof.md) across the zero slot $2h+1$.
   The current lower bound $p\ge6\cdot3^k-3^h-1$ does not identify a
   survivor. Keep tied contributions from older rows. Then seek disjoint
   values of $p$ as $h$ varies. A residue failure challenges this route
   even if one-point recovery survives.
3. A repeated $c_1$ refutes the stronger conjecture. Check $c_0$ on
   both words to decide C15.6 for that pair. If only the two-point
   claim survives, first classify ties at zero. In particular, for
   $h\ge4$ with $h\equiv1\pmod3$ the origin predictor starts at the
   same seed, and none of its sign-dependent branches fire. Hence these
   placements have identical predicted $c_0$ at every fixed eligible $k$.

## Reproduce

From the worktree root with Python 3, C++17, GMP and pkg-config, run

```sh
python3 -B research/chapter15/cartier/check.py --archive
dir=research/chapter15/one-point
python3 -B "$dir/check.py"
out=$(mktemp -d)
c++ -O3 -std=c++17 research/geometry/vela/two-run/ghosts.cpp \
  $(pkg-config --cflags --libs gmp) -o "$out/ghosts"
python3 -B "$dir/check.py" --driver "$out/ghosts" > "$out/results.txt"
diff -u "$dir/results.txt" "$out/results.txt"
```

The archive-only command checks the summaries and origin prediction.
The driver adds $k=10,12$ at one with inclusive caps $8\cdot3^k$
of 472392 and 4251528. The largest readable $j$ are 157463 and
1417175. These fit the [engine limits](../../geometry/vela/two-run/README.md)
of 29 coordinates after the head and degree 8503056. A missing survivor
within the window is inconclusive and stops the check.

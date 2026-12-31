# Research review of the common reset and dimension bounds

This review separates three claims. The reset gives an infinite subfamily for 4 and 16. A short local expansion explains the new transitions in the gold graph. The finite graphs give rationally checked dimension inequalities. Connecting those graphs to the full Witt tree still uses the Atlas residual, carry-weight, boundary and return arguments. This is a research review, without Lean verification of those arguments.

## 1. The reset argument can use weaker data

Write $A=r_0$ for the first local residual coordinate, $d=v(A)$, and $q=3^h$. A pair $(u,v_*)$ bounds the orders of coordinates $2h+1,2h+2$ from below by $(uq,v_*q)$. At a digit, let $f$ bound the new first order from below. The shift and the scalar bounds, followed by ternary weighted homogeneity of carries, give valid next bounds

$$
u'=\min(v_*,4d,3f),\qquad v_*'=\min(3u,6d,3u').
$$

For a sign $a=\pm1$, take $f=\min(u,2d)$. For zero take $f=\min(u,d)$ and omit $4d,6d$. The bounds propagate to higher pairs because $v_*'\ge u'$ in each application below. In particular the carry from the preceding even slot costs at least $3v_*'q$, sufficient for the next odd slot. The first coordinate on a sign is $r_1-aA^2$ and on zero is $r_1+A$.

Here are the applications to the low-first words. Each triple gives the actual first order and the two lower bounds. The middle first orders use the small seed calculations, including the constant-carry adjustment at place 1 for 110.

| Seed | Place | Earlier word and triple | Next word and triple | Final triple |
|---|---:|---|---|---|
| 4 | 0 | 11 (5,6,12) | 110 (5,12,18) | (5,15,36) |
| 4 | 1 | — | 110 (12,18,36) | (12,36,54) |
| 16 | 0 | 12 (4,6,12) | 121 (6,12,18) | (6,18,36) |
| 16 | 1 | 12 (4,6,12) | 121 (8,12,18) | (8,18,36) |

Reflection covers place −1. All final rows satisfy $u>2d$ and $v_*\ge 4.5d$. **One opening zero suffices** for the following restricted family. This zero keeps the first order and gives at least $(3d,4.5d)$, the plain Z bounds. A zero keeps Z. A sign from Z doubles the order by strict dominance and gives bounds $(4d,6d)$ in the old units. A single subsequent zero keeps the doubled order and gives $(6d,12d)$, sufficient for Z in the new units. Thus both seeds scale identically at every prefix in

$$
0\{0,10,20\}^{*}.
$$

The same holds for infinite concatenations. The multiplier is two raised to the number of nonzero digits seen so far. This strengthens the two-zero reset statement for these blocks only. It does not prove unrestricted inclusion, and it does not by itself place 22 between the seeds indefinitely.

## 2. Where the coefficient at degree thirteen comes from

Start immediately after a zero from Z. Measure orders in units of the new first coordinate X, using $O(k)$ for order at least k. The next four coordinates have bounds $4.5,9,13.5,27$. Write $a=\pm1$. The first four scalar coordinates for a sign are

$$
-aX^2,\quad aX^4+X^5+O(7),\quad -aX^6+O(10),\quad aX^{12}+O(14).
$$

The accompanying checker inverts the normalized integral ghost equations through degree 13 for both signs before reducing modulo three. In particular the degree-nine term of the third coordinate and degree-thirteen term of the fourth vanish.

After sign a, write the first four coordinates as A, B, C, D. Their differences from the scalar list have orders at least $4.5,8.5,13.5,18$. At index one the cross-term costs at least $4.5+2+2$. At index two a carry has total weight nine, includes a shifted factor, and the minimum cost per weight for unshifted factors is $4/3$. A shifted weight-one factor costs at least 4.5, a shifted weight-three factor at least 9. At index three the least cost per weight is $6/9$.

After the next zero the first coordinates are $Y=A+B$, $J=C-ABY$, $K=D+O(18)$. Use a subscript F for the formal initial vector $[X]$. The errors in Y, J, K have orders at least $4.5,10.5,18$, respectively. The formal values are

$$
Y_F=-aX^2+aX^4+X^5+O(7),\qquad
J_F=-aX^6-aX^8-X^9+O(10),\qquad
K_F=aX^{12}+O(14).
$$

In particular $Y^3-J=aX^8+X^9+O(10)$ since cubing the error in Y costs at least 13.5. Apply a repeated sign $cc$. The tied-pair expansion gives

$$
W_0=K+Y^2(Y^3-J)-cJ^2+O(14)
   =(2a-c)X^{12}+X^{13}+O(14).
$$

Indeed the two copies of $cY^4$ from the scalar and the square cancel, and the first intermediate carry costs at least $6+4+4$. Also $W_1=-cY^6+O(16)=-cX^{12}+O(16)$ by the odd-coordinate expansion. On the next zero the first coordinate becomes

$$
W_0+W_1=(2a-2c)X^{12}+X^{13}+O(14).
$$

For $c=-a$ the factor moves from 13 to 12. For $c=a$ it moves from 12 to 13. In each case the exposed degree-thirteen coefficient is **one**. This calculation depends on the preceding zero from Z. A generic label with weaker bounds does not license the transition.

## 3. What the graph computation establishes

Run `python3 check_gold.py` from this chapter with NumPy available. The checker imports the transition functions but implements the inequalities independently. It enumerates the reachable states at truncation length five and counts outgoing digits with multiplicity. For the positive vector $w=M^{96}\mathbf{1}$ it tests the following strict componentwise inequalities using integers.

| Graph | States | Inequality | Dimension consequence |
|---|---:|---|---|
| Optimistic strict | 64,634 | $Mw<2.9221149462w$ | less than 0.97605649 |
| Refined strict | 64,244 | $Mw>2.9244003147w$ | greater than 0.97676810 |
| Optimistic checkpoint | 64,912 | $Mw<2.9782555825w$ | less than 0.99337844 |
| Refined checkpoint | 64,925 | $Mw>2.9784023535w$ | greater than 0.99342328 |

The logarithm comparisons use rational lower and upper sums for $2\operatorname{atanh}((x-1)/(x+1))$ with a geometric bound on the remainder. No floating-point rounding determines the displayed inequalities.

For the upper comparisons, the optimistic graph keeps five pairs, permits the unresolved branch after truncation and substitutes the label $5/2$. This is a language comparison only. A hidden first index at least five cannot yield the exceptional label $14/3$ after doubling, and a discarded secondary test can only produce $5/2$ or leave the stop uncertain. A checkpoint continuation after an uncertain stop can still take a sign. Keeping trailing zero pairs at the cap is safe because low coefficients evolve triangularly. The special return branch is taken before that truncation test. This bounds the old precision family, **not the full arithmetic address set**.

For the lower comparisons, probabilities proportional to the destination weights telescope along paths, bounding each length-n cylinder mass by a constant times the inverse growth rate to power n. Digit determinism is essential here. Every certified return to the graph therefore supplies the corresponding lower bound inside that cylinder. This leaves equality of the true local Hausdorff dimensions open.

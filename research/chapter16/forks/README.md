# Unit forks at a horizon

Base `ee735141dfa70ceaed268503de61fa23048390ff`. Research proof using
[amplification](../amplify/README.md), [transfer](../transfer/README.md)
and [the horizon seeds](../horizon/README.md). No Lean claim.

One may skip a failure k times, then encounter it and **preserve the
gap forever without zeros**. Each further pair of digits triples the
depth. Thus at length $9+2n$ and the single depth $162\cdot3^n$,
there are at least $2(n+1)$ different absolute gaps. Take any
$0\le k\le n$, then make $n-k$ preserving steps. The two seed
families give $15\cdot3^k$ and $9\cdot3^k+1$, disjoint modulo three.
The four internal-zero horizon families similarly supply $18\cdot3^k$
at length $13+2n$ and depth $972\cdot3^n$.

## State and transitions

Use the hypotheses and notation of amplification for $z=vh$, with
$U=A(v), X=A(z), Y=B(z)$ of orders $r,2r,3r$. In particular
$Y=U^3+O(4r)$, $R(z)=Y^3+O(10r)$, $W_1(z)\ge18r$ and
$W_3(v)\ge30r$. Here O bounds the order from below.

Take signs $c,\epsilon$. The exit word is $w=z,\epsilon c$ and
its fast child has sign c. Require
$E=A(z,\epsilon c,-c)$ to have order $15r/2<m<9r$.
The original seeds have $\epsilon=1$. The stricter lower bound holds
because $411>405$ and $2484>2430$. On the negative side negate c and
all digits, keeping $\epsilon$.

| Action | Appended to z | New c | New ε | New r | New m |
|---|---|---|---|---|---|
| Skip while ε=1 | −c, c | −c | 1 | 3r | min(3m,16r+m) |
| Exit then take fast child | εc, c | −c | −1 | 3r | m+15r |

Each row preserves the strict bounds on the new m. After the first
preserving step ε stays −1, while c flips on every step. The next
exit word extends the previous one by two copies of its fast sign.
For example the first family at k=0 has exit words `122111111`,
`12211111111`, `1221111111122`, `122111111112211`. Their signed
gaps all equal −15. The skipped prefixes before the first exit are
symmetric by the horizon theorem. Later exits on a preserving path are
repeat failures.

## Unit calculation

Normalize $c=1$ in the polynomial calculations below. Changing
$(X,Y,c)$ to $(-X,-Y,-c)$ negates all displayed response approximations.
This is a substitution in the formulas, not a symmetry assumption
on actual polynomials. Write $e=\epsilon$. For a first digit b,
$P=A(z,b)=Y-bX^2$ has order $3r$. By the unit identities,

$$
E=Z+O(9r),\qquad Z=X^3+Y^2+e X^2Y+(1+e)X^4.
$$

In particular $X^3+Y^2=O(7r)$. Replacing e by its opposite
gives the other delayed order $7r$ from the nonzero change in the
$X^2Y$ coefficient. Both fast children have order $6r$.

At $z'=z,b,1$, with either b, the corresponding coordinates satisfy

$$
X'=X^3-Y^2-bX^2Y+(b-1)X^4+Y^3+O(10r),\qquad
Y'=P^3+P^4+P^5+O(18r).
$$

All the window and residual hypotheses recur at $r'=3r$.
Indeed the amplification argument for $P$ and $Y'$ only needs
$B(z,b)=X^3+O(8r)$, $P=Y+O(4r)$ and unit cutoffs.
In its ghost-two calculation replace the middle sign by b.
The middle defect still vanishes below $30r$ since its scalar
degree starts at 21 and X has order $2r$. The other two defects
are unchanged. Hence $R(z')=(Y')^3+O(30r)$. The windows use only
whether each digit is a unit.

With $c'=-1$ and prospective orientation q, the next delayed response is

$$
(X')^3-(Y')^2+q(X')^2Y'-(1+q)(X')^4+O(27r).
$$

As in amplification, substituting the approximations costs $O(25r)$.
Reduce by $Y^2=Z-X^3-eX^2Y-(1+e)X^4$ using weights $(2,3,8)$
on $(X,Y,Z)$. The [finite ring calculation](symbolic.py) gives the
following residues through weight 24.

| e | b | q | Residue |
|---|---|---|---|
| 1 | −1 | 1 | $Z^3+X^8Z$ |
| ±1 | e | −1 | $X^6 Y Z+ Z^3-e X^8 Z$ |
| Other cases | | | nonzero multiple of $X^9Y$ plus terms of order above $21r$ |

For the preserving row the first term has order $15r+m$, strictly
below both $3m$ and $16r+m$. Discarded monomials have order at least
$25\min(r,m/8)$, strictly above $15r+m$ since $15r/2<m<9r$.
The skip row is the original amplification formula. For the other
cases the script checks that every retained term except $X^9Y$
has $4i+6j+15k>42$ for exponents i,j,k. Thus they give order
$21r$ exactly. In particular skipping with ε=−1 gives two next
delays of $21r$ and does not propagate the strict lower bound.

## Two-digit branch map

Return to arbitrary c. Write a for any sign and let $D_a=m$ for
$a=\epsilon c$, $D_a=7r$ otherwise. At $za$ the orders are
$(3r,6r)$ and the fast sign is c. In the last column the two entries
refer to the children of the indicated word.

| Suffix of z | d | e (order of B) | Signed child orders |
|---|---:|---:|---|
| 00 | 2r | 9r | both 4r |
| 0a | 4r | 8r | 9r at a, 8r at −a |
| a0 | 3r | 9r | both 6r |
| a,c | 6r | 9r | both 9r |
| a,−c | $D_a$ | 9r | both 9r |

For the last two rows $B(za,\pm c)=P^3+O(12r)$ by the same
unit calculation. At $za$ the strict transfer test holds since
$W_0,W_1,W_2\ge18r,27r,54r$ respectively, using the windows
of z and v. Thus the zero transition gives the a0 row, and the
alternating transfer theorem applies. Exactly one path at each
number of zero-sign blocks after the exit keeps the discrepancy.
After the skipped sign the full zero-sign subtree has zero gap on
every return since both initial delays equal $7r$.

At z0 the coordinates start at $2r,6r$ by the zero formulas.
Ghost two there agrees with ghost three at z below $18r$ by the zero
digit cutoff. By $W_1(z)$ and the ghost-one precision at z, this gives
$C(z0)=Y^3+O(18r)$. The zero formula for B gives order $9r$ at z00
since the subtracted product has order $10r$. At z0a the unit
formula gives B of order $8r$, and in the repeated-sign identity for
$A(z0,a,a)$ the term $C(z0)$ is alone at $9r$. The other terms start
at $10r$ or later. Finally $W_0,W_1,W_2$ at z0a are at least
$18r,42r,54r$ by two cutoff shifts and $W_{j+2}\ge3W_j$.
The strict transfer criterion holds since $18r>2(4r)+9r$.
So both z0a choices also have zero gap throughout matched zero-sign
returns. This statement does not cover arbitrary later unit digits.

## Counting depth and gap together

After k skips and j preserving steps, take ℓ alternating zero-fast
returns, where k+j+ℓ=n. The windows above permit this at every exit.
At length $9+2n$ the depths $162\\cdot3^{n-ℓ}2^ℓ$ are distinct for
different ℓ. For that depth either initial family permits k from zero
to n−ℓ, giving at least $2(n-ℓ+1)$ distinct magnitudes. Summing gives
at least $(n+1)(n+2)$ distinct pairs of depth and absolute gap.

## Replay

From the repository root with assertions enabled and GMP installed

```sh
D=research/chapter16
T=$(mktemp -d)
python3 "$D/forks/symbolic.py"
c++ -O3 -std=c++17 "$D/horizon/path.cpp" -lgmp -o "$T/path"
python3 "$D/forks/direct.py" "$T/path"
```

The symbolic output uses tuples of weight, exponents i,j,k and residue.
The direct traversal tests both length-eight starts, their negatives,
all k,j with $k+j\le3$ (skips then preserving steps), and all nine
two-digit suffixes on the initial and first preserved states.
Precision is one past the predicted delay for the paths and $10r$
for the branch table. See [output](results.txt).

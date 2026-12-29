# Mixed ternary anchors in the common positive blocks

[Construction](mixed.py) · [K10 primitives](../k10/rotation.md)

Fix a nonzero active constant b and hold the zero fiber pointwise
through width m. For every fixed l there are positive rotations
of length $O_l(m)$ at every anchor
$$
 i=(3t-1)/2+j_1+\dots+j_l<m
$$
where t and each j are powers of three, including one. Repeats
and carries are allowed. This gives a uniform bound for fixed l.

Start with $W=U^t$ in the K10 blocks. Its degree is
$d=(3t-1)/2$ along E, up to a unit. The block $V^j$ has
degree j along S. To add j take the positive commutator
$$
 W V^j W^{a-1} V^{j(c-1)}
$$
in application order, where a,c are the least powers of
three strictly exceeding $(d+j)/d,(d+j)/j$. The two large
powers are identities through $d+j$ by cubing. Thus the new
leading direction is the bracket with S up to sign. It first
gives the diagonal H, then alternates H and the skew matrix
$F-E$. Length divided by degree increases from L to at most
$3L+3$, since $ad,cj\le3(d+j)$.

Take the least power N of three above m. Apply
$V^h,W,V^{N-h+u}$ with $u=(-|W|)\bmod N$ counting blocks.
All options have the same length divisible by N and hence
fix the held fiber through m. As in K10 the first difference
for parameters h and k occurs at $i+3^{\nu_3(h-k)}$ if
visible. The active bracket with S is detected on $(b,1)$
by $(1,-b)$ for each of E, H and $F-E$. This permits successive
assignment of all visible shifted ternary places. The replay
checks four mixed anchors with both choices of b.

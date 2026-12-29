# RR11 · Diagonal polarization and the mixed line comparison

Base `e6f3a5cf1ae3bc6560a15e4d6c58812438909f2f`.
[Lean module](../../../../lean/WittCarryAtlas/RR11.lean) ·
[RR10 tensors](../../rr10/formal/README.md)

## A four-point difference is a difference of line sums

On two free ternary axes, let $L_b$ sum on the line through $(2,2)$
in direction $(1,b)$. In namespace `WittCarryAtlas.RR11` the theorem
`polarize` checks the following identity for **every** function F.
$$
 F(1,1)-F(1,0)-F(0,1)+F(0,0)=L_1(F)-L_2(F).
$$
The lines meet at the canceled center. Their other points are the
two diagonals of the four-point square. Theorem `split_tensor` applies
two further differences to the identity.

Each 16-point RR10 grid row has at least two differences in free
ternary variables. Apply this identity to those two variables. The
remaining two differences use distinct endpoints on separate axes.
Each new row is therefore a comparison of four full parallel lines
on 12 grid points. Each kills cubics by the RR10 two-difference
and full-sum test after affine substitution. The difference of the two
new rows equals the old row exactly, before quotienting by plane sums.

## Which lines can mix?

Use the projections $x=U_{4374}$ and $u=U_{5832}$, so $x\ne0$
and u is $-x$ on the grid and 0 on the residual set. These indices
are absolute. Theorem `fixed` forces both projections to be constant
on any complete line obeying these restrictions. For four parallel
lines whose base points satisfy $a+b=c+d$ modulo the common direction,
both projections satisfy the same equality. Theorem `grid_lines`
then gives zero, two or four grid lines. With two, `same_side` and
`cross_side` show that the grid signs are opposite on the same side
and equal across sides. The same applies to the residual signs.

## Residual cancellations on mixed tests

Now use offsets from 6561 and 10935. In a mixed comparison take the
two residual lines with relative weight $e=\pm1$. Their common
direction fixes $U_0,U_9$ and gives $U_{27}=a+td$ on each line with
the same slope d. Theorem `residual_sums` gives zero for a constant
times $U_{27}$ and $-d^2$ times that constant for its square. Thus the
readings $U_0 U_{27}$ and $U_9 U_{27}$ have zero line sums. For
$U_9 U_{27}^2$ use $U_9=(x-s)V_0^2$. Theorem `slot9_balance` shows
that the relative cancellations of x, s and $V_0$ force cancellation
of $U_9$. Then `quadratic_cancel` gives zero on the two lines together.
All three readings are extended by zero on the grid.

The stated projection laws, compatibility of the directions with
the grid, residual slot identities, and realization of the lines
are external arithmetic inputs. The last argument concerns mixed
tests only. The rank and separation calculations remain external.

Replay from the root with the pinned Lean toolchain and Std.

```sh
(cd lean && lean WittCarryAtlas/RR11.lean)
```

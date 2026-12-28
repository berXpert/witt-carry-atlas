# D3 · Window proof and forecast before replay

Base `25564c69e6aa8b944d64029ba515f2f858da51b7`,
`codex/astra-18-dual3`. Use both [D2](../boundary2/README.md) words w
and the same 162 cube directions D from 1458 through 1941. All precision
bounds exclude the endpoint.

## Wider window

Write d = 486 and A_i for the first response of w through i units,
retaining its initial zeros. Take p = A_11 below 1782, q = B_11 below
2268 and Y = q + p². Set H = A_8^27, J = A_9^27. By the [uniform
auxiliary estimate](../../delay15/README.md#uniform-auxiliary-window)
the auxiliary coordinates at 11 and 12 units equal p³ + H below
20d/3 = 3240 and Y³ + J below 10d = 4860 respectively.
The [exact unit equations](../../../../lean/WittCarryAtlas/Ternary/UnitResponse.lean)
for 2 then 1 then 2 therefore give

    Z = p³ + H − p⁴ + p⁵ − p²q² − p⁴q
    X = Z − Y²                       below 3240
    V = Y³ + J + Y⁴                   below 4698
    T = V + X²                       below 4698.

Indeed the remaining terms in Z begin at 7d. At the next step Y
has order 2d, Z order 3d, so the omitted fifth power and Y²Z²
start at 10d or higher. Errors in p³ begin at 3·1782, in p⁴ at
1782+1458, in Y at 2268, in Y² at 2268+972, in Y³ at 3·2268
and in Y⁴ at 2268+2916. The mixed terms in Z tolerate the same
cuts by multiplication. Squaring X gains 1458, giving the last
cutoff. Use A_8 below 120 and A_9 below 174. This is a paper
deduction using the earlier research estimate.

## Predictions

* Hold p,H,J fixed. For corrected minus omitted q−D expect
  ΔX = YD + D², ΔV = D³ + Y³D and ΔT = ΔV − XΔX.
  ΔV should be a cube and vanish below 4698 for D = t^1458
  by cancellation and the 162 gap in Y. The direction t^1461
  should have a raw change at 4377 with coefficient 2.
* For the single C18.97 omission t^1458 predict the defect
  ΔT + p³ΔX first at (4374,1), first noncube at (4618,1).
  The degree-4374 correction J in V must be retained on word data.
* In cube quotients predict joint rank 81 through exclusive T
  precision 4375, 82 at 4376, and 162 by 4616. Expect this both
  for fixed X cut 2916 and for the moving cut T−1458. Only the
  fixed X comparison gains independent readings from T.

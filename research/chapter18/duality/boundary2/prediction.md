# D2 boundary prediction

Base `e6419552126ddee2522d81a361bdd2993674d310`, branch
`codex/astra-18-dual2`. Freeze before generating new rows.

For each of 21111212211 and 021111212211 remove exactly the C18.97
monomial D = t^1458 from the second response q, holding every other
slot fixed. Write p for the first response. Use Delay19.pair with
m = 81, k = 2916, t = 4374, consuming p below 1458 and q below
1944. It applies to the actual data since 2187 ≤ k ≤ 2916 and
4374 ≤ min(4374, 3(2916−972)). Squaring A after 21 gains 1458
more degrees, so the last append 2 is justified below 4374 too.

In corrected minus omitted order expect the following for both rows.

* Y = q + p² changes only by D. D1's first E at (1216,1) and the
  higher noncube bound on q predict Y's first noncube at (1216,2).
* After 21 the first response changes by YD + D², giving (2430,2)
  first and (2674,2) first modulo cubes. The second stays fixed
  below 4374.
* After 212 expect the first change at (3888,1), hence the earlier
  first noncube at 3889 survives. Expect the first noncube change
  at (4132,1), opposite to the discrepancy change after 21.
  Compare every predicted corrected slot to word data. The omitted
  input is formal and need not be a word.

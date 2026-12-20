import WittCarryAtlas.Ternary.RowChecker

/-! # Unconditional divisibility through second order 36 -/
namespace WittCarryAtlas.Ternary.Rows

-- Witness data from python3 lean/tools/coverage_table.py 5.
def table5 (i : ℕ) : Vertex :=
  [(1, 4, 1, 2, 3, 26927878140093424660794),
   (1, 6, 1, 4, 5, 53844949466636075906796),
   (2, 4, 6, 7, 8, 328256967584000399949),
   (2, 4, 9, 10, 7, 27245328293934892675656),
   (2, 4, 11, 7, 8, 328256967491019482589),
   (2, 4, 12, 10, 7, 27245328293936054937123),
   (2, 6, 6, 13, 14, 190625583789),
   (5, 6, 7, 15, 15, 188286357654),
   (4, 6, 8, 15, 15, 96467701761),
   (2, 6, 9, 13, 14, 2353397895),
   (4, 6, 10, 15, 15, 1162261467),
   (2, 6, 11, 13, 14, 94157882028),
   (2, 6, 12, 13, 14, 28874961),
   (4, 6, 13, 15, 15, 190610880588),
   (4, 6, 14, 15, 15, 95305440294),
   (6, 6, 15, 15, 15, 0)].getD i (0,0,0,0,0,0)

set_option maxHeartbeats 2000000 in
theorem verified5 : check 5 3 16 table5 = true := by decide +kernel

theorem coverage5 : Covers 5 16 (label table5) (target table5) :=
  check_sound (L := 3) (by decide) (by decide) verified5

theorem screens5 : Screens 5 16 4 (label table5) (target table5) :=
  screen_sound (by decide +kernel)

theorem exceptional12 {w : List (ZMod 3)} (hf : firstExceptional w) :
    12 ≤ depth w :=
  coverage5.lower screens5 (by decide) (by decide) hf

theorem six36 {w : List (ZMod 3)} (hl : secondDepth w < 2*depth w)
    (he : secondDepth w ≤ 36) : 6 ∣ secondDepth w :=
  coverage5.six screens5 (by decide) (by decide) hl he

private def changeAt (i : ℕ) (v : Vertex) : Table := fun j => if j = i then v else table5 j

-- Wrong label, out-of-range pointer to a default zero state, broken
-- zero loop, and redirection between vertices 2 and 3 with equal labels.
theorem rejected5 :
    check 5 3 16 (changeAt 0 (1,5,1,2,3,state table5 0)) = false ∧
    check 5 3 16 (changeAt 7 (5,6,7,16,15,state table5 7)) = false ∧
    check 5 3 16 (changeAt 1 (1,6,0,4,5,state table5 1)) = false ∧
    label table5 2 = label table5 3 ∧
    check 5 3 16 (changeAt 0 (1,4,1,3,3,state table5 0)) = false := by
  decide +kernel

end WittCarryAtlas.Ternary.Rows

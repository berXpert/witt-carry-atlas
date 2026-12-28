import Schur
import Data22

namespace Chapter14.Extension
open Chapter14.Marked Chapter14.Retained

def upperRight := (full.take 24).map (List.drop 24)
def lowerLeft := (full.drop 24).map (List.take 24)
def lastPair (m : Matrix) := (m.drop 24).map (List.drop 24)
def correction := mul 24 lowerLeft witness
def finalBlock := subMod (lastPair full) (mul 2 correction upperRight)

theorem blocks : shape full 26 26 ∧ shape invFull 26 26 ∧
    (full.take 24).map (List.take 24) = retained ∧
    shape upperRight 24 2 ∧ shape lowerLeft 2 24 ∧
    lastPair full = [[0,2],[1,0]] := by decide

set_option maxHeartbeats 10000000 in
theorem elimination26 : shape correction 2 24 ∧ mul 24 correction retained = lowerLeft ∧
    finalBlock = [[0,1],[2,0]] := by decide

theorem final_inverse : mul 2 finalBlock (lastPair invFull) = unitMatrix 2 ∧
    mul 2 (lastPair invFull) finalBlock = unitMatrix 2 := by
  rw [elimination26.2.2]
  decide

set_option maxHeartbeats 10000000 in
theorem left26 : mul 26 invFull full = unitMatrix 26 := by decide

set_option maxHeartbeats 10000000 in
theorem right26 : mul 26 full invFull = unitMatrix 26 := by decide

theorem two_sided26 : ∃ w, shape w 26 26 ∧ mul 26 w full = unitMatrix 26 ∧
    mul 26 full w = unitMatrix 26 := ⟨invFull, blocks.2.1, left26, right26⟩

#print axioms blocks
#print axioms elimination26
#print axioms final_inverse
#print axioms two_sided26
end Chapter14.Extension

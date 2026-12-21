import WittCarryAtlas.Ternary.Return17
import WittCarryAtlas.Ternary.HalvingFamily

/-! # Arbitrary mixed returns and convergence from above -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v i : 𝔽} {s n h : ℕ}
variable {j m k : ℕ}
variable {x y z t : 𝒫} {l : List 𝔽}

abbrev Move17 := Bool × Bool × Bool

def digit17 (s : Bool) : 𝔽 := if s then 1 else -1

def block17 : Move17 → List 𝔽
  | (false,s,t) => [digit17 s,digit17 t]
  | (true,s,t) => [0,digit17 s,digit17 s,0,digit17 s,digit17 t]

def input17 (ls : List Move17) := seed17 ++ ls.flatMap block17
def halves17 (ls : List Move17) := (ls.filter Prod.fst).length

def Run17 (w : List 𝔽) (n : ℕ) :=
  At17 w ∧ lowSign w = secondSign w ∧ depth w = 8*2^n*excess17 w ∧
    lowSign w*sign17 w = (-1)^n

theorem Run17.small (hw : Run17 w n) : 8*excess17 w ≤ depth w := by
  rw [hw.2.2.1]
  exact Nat.mul_le_mul_right _ (Nat.le_mul_of_pos_right _ (by positivity))

theorem Run17.pair (hw : Run17 w n) (hi : i ≠ 0) (hc : c ≠ 0) :
    Run17 (unitPair w i c) n := by
  have hd := depth_pos w
  have ht := hw.small
  obtain ⟨hv,hx,_,ha,hh⟩ := hw.1.pair_step hi hc
  obtain ⟨hr,hs⟩ := hw.1.pair_exact hi hc (by omega)
  refine ⟨hv,by rw [ha,hh,hw.2.1],?_,by rw [ha,hs,hw.2.2.2]⟩
  rw [hx,hr,hw.2.2.1]
  ring

theorem Run17.six (hw : Run17 w n) (hb : b ≠ 0) (hi : i ≠ 0) :
    Run17 (six17 w b i) (n+1) := by
  have hd := depth_pos w
  have ht := hw.small
  obtain ⟨hv,hx,_,ha,hh⟩ := hw.1.six_step hb hi
  obtain ⟨hr,hs⟩ := hw.1.six_exact hb hi hw.2.1 (by omega)
  refine ⟨hv,ha.trans hh.symm,?_,?_⟩
  · rw [hx,hr,hw.2.2.1,pow_succ]; ring
  · rw [ha,hs,pow_succ,← hw.2.2.2]
    linear_combination -(lowSign w*sign17 w)*(unit_sq hb)

theorem digit17_ne (s : Bool) : digit17 s ≠ 0 := by cases s <;> decide

theorem family17 (ls : List Move17) : Run17 (input17 ls) (halves17 ls) := by
  induction ls using List.reverseRec with
  | nil =>
    obtain ⟨hw,hd,_,ha,hh,_,hr,hs⟩ := seed17_data
    change Run17 seed17 0
    exact ⟨hw,ha.trans hh.symm,by rw [hd,hr]; decide,by rw [ha,hs]; simp⟩
  | append_singleton ls u ih =>
    rcases u with ⟨_|_,s,t⟩
    · simpa [input17,block17,halves17,unitPair] using ih.pair (digit17_ne s) (digit17_ne t)
    · simpa [input17,block17,halves17,six17,repeatAt,entryTwo,entryOne] using
        ih.six (digit17_ne s) (digit17_ne t)

theorem Run17.finish (hw : Run17 w n) (hb : b ≠ 0) :
    OppCross (end17 w b) ∧ lowSign (end17 w b) = b ∧
    discSign (end17 w b) = b*(-1)^n ∧ discWeight (end17 w b) = 4+1/(16*2^n) := by
  have hd := depth_pos w
  have ht := hw.small
  obtain ⟨ho,hk,_,ha,_⟩ := hw.1.end_orders hb
  obtain ⟨hf,hj⟩ := hw.1.survives hb (by omega)
  refine ⟨ho,ha,?_,?_⟩
  · rw [show 294*depth w+3*excess17 w = 5*depth (end17 w b)+(24*depth w+3*excess17 w)
      by omega,mul_assoc,hw.2.2.2] at hf
    exact hf.disc_read.2
  · have hr := hw.1.positive_iff.mpr hw.2.1
    rw [discWeight,hj,hk,hw.2.2.1]
    push_cast
    field_simp
    ring

theorem weight_to_four {ε : ℚ} (hε : 0 < ε) :
    ∃ N : ℕ, ∀ ls : List Move17, N ≤ halves17 ls → ∀ b : 𝔽, b ≠ 0 →
      4 < discWeight (end17 (input17 ls) b) ∧ discWeight (end17 (input17 ls) b) < 4+ε := by
  obtain ⟨N,hN⟩ := pow_unbounded_of_one_lt (1/ε) (by norm_num : (1:ℚ) < 2)
  refine ⟨N,fun ls hn b hb => ?_⟩
  rw [((family17 ls).finish hb).2.2.2,lt_add_iff_pos_right,add_lt_add_iff_left]
  have hh := (div_lt_iff₀ hε).mp (hN.trans_le (pow_le_pow_right₀ (by norm_num) hn))
  exact ⟨by positivity,(div_lt_iff₀ (by positivity)).mpr (by linarith)⟩


theorem every_weight17 (n : ℕ) (hb : b ≠ 0) :
    ∃ w, OppCross w ∧ lowSign w = b ∧ discSign w = b*(-1)^n ∧
      discWeight w = 4+1/(16*2^n) := by
  let ls : List Move17 := List.replicate n (true,true,true)
  have he : halves17 ls = n := by simp [halves17,ls]
  have hf := family17 ls
  rw [he] at hf
  exact ⟨_,hf.finish hb⟩

end WittCarryAtlas.Ternary

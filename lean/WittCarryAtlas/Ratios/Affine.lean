import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp

/-! # The central interval and its legal backward moves

False denotes F with index h+1. True denotes E with positive index h.
The exponent h always counts the actual doublings.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

def Central (x : ℚ) := 4 < x ∧ x ≤ 6
def Switch (x : ℚ) := 9/2 < x ∧ x < 6
def allowed (e : Bool) (h : ℕ) := e = false ∨ 0 < h
def offset (e : Bool) : ℤ := if e then 18 else 16

def forward (e : Bool) (h : ℕ) (y : ℚ) : ℚ :=
  offset e / 3 + (y-8)/(3*2^h)

def back (e : Bool) (h : ℕ) (x : ℚ) : ℚ :=
  8 - 2^h*((offset e : ℚ)-3*x)

def Closed (P : ℚ → Prop) :=
  P 6 ∧ (∀ e h y, allowed e h → Central y → P y → P (forward e h y)) ∧
    ∀ x, Switch x → P (27/x) → P x

def Bad (P : ℚ → Prop) (x : ℚ) := Central x ∧ ¬P x

theorem switch_pair (hx : Switch x) : Switch (27/x) ∧ 27/(27/x) = x := by
  obtain ⟨hl,hu⟩ := hx
  have hp : 0 < x := by linarith
  exact ⟨⟨(lt_div_iff₀ hp).mpr (by linarith), (div_lt_iff₀ hp).mpr (by linarith)⟩,
    by field_simp⟩

theorem inverse (e : Bool) (h : ℕ) (x : ℚ) : forward e h (back e h x) = x := by
  unfold forward back
  field_simp
  ring

theorem back_forward (e : Bool) (h : ℕ) (y : ℚ) : back e h (forward e h y) = y := by
  unfold forward back
  field_simp
  ring

theorem forward_bounds (ha : allowed e h) (hy : Central y) :
    4 < forward e h y ∧ forward e h y < 6 ∧
    (if e then 16 < 3*forward e h y else 3*forward e h y < 16) := by
  have ht : (1:ℚ) ≤ 2^h := one_le_pow₀ (by norm_num)
  have hl : (4:ℚ) < y := hy.1
  have hu := hy.2
  have hd : (y-8)/(3*2^h) < (0:ℚ) := div_neg_of_neg_of_pos (by linarith) (by positivity)
  cases e
  · have hb : -(4/3:ℚ) < (y-8)/(3*2^h) := (lt_div_iff₀ (by positivity)).mpr (by linarith)
    norm_num [forward,offset]
    constructor <;> [linarith; constructor <;> linarith]
  · have hh : 0 < h := ha.resolve_left (by decide)
    have ht' : (2:ℚ) ≤ 2^h := by
      simpa using (pow_le_pow_right₀ (by norm_num : (1:ℚ) ≤ 2) hh)
    have hb : -(2/3:ℚ) < (y-8)/(3*2^h) := (lt_div_iff₀ (by positivity)).mpr (by linarith)
    norm_num [forward,offset]
    constructor <;> [linarith; constructor <;> linarith]

theorem Closed.special (hp : Closed P) : P (16/3) := by
  have step (e : Bool) (h : ℕ) (x y : ℚ) (ha : allowed e h) (hy : Central y)
      (he : forward e h y = x) (hh : P y) : P x := he ▸ hp.2.1 e h y ha hy hh
  apply hp.2.2 _ (by norm_num [Switch])
  rw [show (27:ℚ)/(16/3) = 81/16 by norm_num]
  apply step false 2 _ (19/4) (Or.inl rfl) (by norm_num [Central]) (by norm_num [forward,offset])
  apply step false 1 _ (9/2) (Or.inl rfl) (by norm_num [Central]) (by norm_num [forward,offset])
  apply step false 0 _ (11/2) (Or.inl rfl) (by norm_num [Central]) (by norm_num [forward,offset])
  apply step true 1 _ 5 (Or.inr (by decide)) (by norm_num [Central]) (by norm_num [forward,offset])
  exact step false 1 _ 6 (Or.inl rfl) (by norm_num [Central]) (by norm_num [forward,offset]) hp.1

theorem doubling (hl : 0 < x) (hu : x < 4) :
    ∃ h : ℕ, 2 ≤ 2^h*x ∧ 2^h*x < 4 ∧ ∀ j < h, 2^j*x < 2 := by
  obtain ⟨k,hk⟩ := pow_unbounded_of_one_lt (2/x) (by norm_num : (1:ℚ) < 2)
  have H : ∃ h : ℕ, 2 ≤ 2^h*x := ⟨k, ((div_lt_iff₀ hl).mp hk).le⟩
  have hm : ∀ j < Nat.find H, 2^j*x < 2 := fun j hj => lt_of_not_ge (Nat.find_min H hj)
  refine ⟨Nat.find H,Nat.find_spec H,?_,hm⟩
  cases he : Nat.find H with
  | zero => simpa
  | succ j =>
    have ht := hm j (by omega)
    rw [pow_succ]; linarith

theorem Bad.strict (hx : Bad P x) (hp : Closed P) : 4 < x ∧ x < 6 :=
  ⟨hx.1.1,lt_of_le_of_ne hx.1.2 (fun he => hx.2 (he.symm ▸ hp.1))⟩

theorem Bad.swap (hx : Bad P x) (hp : Closed P) (hs : Switch x) : Bad P (27/x) := by
  obtain ⟨⟨hl,hu⟩,_⟩ := switch_pair hs
  exact ⟨⟨by linarith,hu.le⟩,fun h => hx.2 (hp.2.2 x hs h)⟩

theorem Bad.move (hx : Bad P x) (hp : Closed P) (ha : allowed e h)
    (hy : Central (back e h x)) : Bad P (back e h x) :=
  ⟨hy,fun hh => hx.2 (by simpa only [inverse] using hp.2.1 e h _ ha hy hh)⟩

theorem Bad.next (hx : Bad P x) (hp : Closed P) :
    ∃ e h, allowed e h ∧ Bad P (back e h x) ∧ (0 < h → 14/3 < x) := by
  obtain ⟨hl,hu⟩ := hx.strict hp
  have hd : x ≠ 16/3 := fun he => hx.2 (he.symm ▸ hp.special)
  let c := decide (16 < 3*x)
  have hb : 0 < (offset c : ℚ)-3*x ∧ (offset c : ℚ)-3*x < 4 := by
    by_cases hs : 16 < 3*x
    · simp [offset,c,hs]; constructor <;> linarith
    · have : 3*x < 16 := lt_of_le_of_ne (le_of_not_gt hs) (fun h => hd (by linarith))
      simp [offset,c,hs]; constructor <;> linarith
  obtain ⟨h,hm,hn,hj⟩ := doubling hb.1 hb.2
  have ha : allowed c h := by
    by_cases hs : 16 < 3*x
    · right
      by_contra! h0
      simp [show h = 0 by omega,offset,c,hs] at hm
      linarith
    · left; simp [c,hs]
  refine ⟨c,h,ha,hx.move hp ha (by unfold Central back; constructor <;> linarith),?_⟩
  intro he
  have ht := hj 0 he
  by_cases hs : 16 < 3*x
  · linarith
  · simp [offset,c,hs] at ht; linarith

end WittCarryAtlas.Ratios.Descent

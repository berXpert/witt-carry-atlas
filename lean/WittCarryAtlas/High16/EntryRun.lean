import WittCarryAtlas.High16.EntryPair
import WittCarryAtlas.High16.EntryTest

/-! A failed first sign rules out every continued pair path. -/
noncomputable section
namespace WittCarryAtlas.High16.Entry
open Polynomial Witt
open Ternary hiding P Van
open Transport (P Van)
local notation "𝔽" => ZMod 3
variable {w : List 𝔽} {p a b i c : 𝔽} {k : ℕ} {l : List 𝔽}

theorem band.persist (h : band w) (ho : obstructed w) (hl : l.length = 2*k)
    (hz : 0 ∉ l) : band (w++l) ∧ obstructed (w++l) := by
  induction k generalizing w l with
  | zero =>
    have : l = [] := List.length_eq_zero_iff.mp (by omega)
    simpa [this] using And.intro h ho
  | succ k ih =>
    cases l with
    | nil => simp at hl
    | cons a l =>
      cases l with
      | nil => simp at hl; omega
      | cons b l =>
        simp only [List.length_cons] at hl
        simp only [List.mem_cons,not_or] at hz
        have ha : a ≠ 0 := Ne.symm hz.1
        have hb : b ≠ 0 := Ne.symm hz.2.1
        obtain ⟨n,hd,hn⟩ := ho.next ha
        have next := ih (w:=w++[a]++[b]) (l:=l)
          (h.pair ha hb).1 (h.force ha hb hd hn) (by omega) hz.2.2
        simpa using next

theorem band.no_high (h : band w) (ho : obstructed w)
    (hp : p ≠ 0) (ha : a ≠ 0) (hb : b ≠ 0) (ht : tied (stem w p a b)) :
    ¬highStem (stem w p a b) := by
  intro hh
  have hv := depth_pos w
  obtain ⟨hs,hu,hr,_⟩ := h
  have e : Entry w p := ⟨hs,hu,by omega,hp⟩
  obtain ⟨n,hd,hn,_⟩ := ho
  have hc := hd.coeff_ne_zero
  rw [coeff_derivative,← Nat.cast_succ] at hc
  obtain ⟨hc,ht'⟩ := mul_ne_zero_iff.mp hc
  have h3 : ¬3 ∣ n+1 := mt (CharP.cast_eq_zero_iff 𝔽 3 _).mpr ht'
  rcases e.necessary ha hb ht hh with ⟨_,_,⟨_,he⟩|⟨_,he⟩⟩
  · exact h3 (he.2.2.1 _ (by omega) hc)
  · exact h3 (dvd_trans (by decide : 3 ∣ 9) (he.2.2.1 _ (by omega) hc))

/-- A sign survives if any choice of the second sign and any further unit pairs
lead to a high opening with a safe start in the given band. -/
def survives (w : List 𝔽) (i : 𝔽) :=
  ∃ c l k p a b, c ≠ 0 ∧ (l : List 𝔽).length = 2*k ∧ 0 ∉ l ∧
    p ≠ 0 ∧ a ≠ 0 ∧ b ≠ 0 ∧ tied (stem (w++[i]++[c]++l) p a b) ∧
    highStem (stem (w++[i]++[c]++l) p a b)

theorem band.survival_bound (h : band w) (hi : i ≠ 0) (hs : survives w i) :
    Van (4*depth w-secondDepth w-1) (derivative (A (w++[i]))) := by
  obtain ⟨c,l,k,p,a,b,hc,hl,hz,hp,ha,hb,ht,hh⟩ := hs
  by_contra hv
  obtain ⟨hd,hn⟩ := first_mismatch hv
  have ho := h.force hi hc hd (by omega)
  obtain ⟨hw,ho'⟩ := (h.pair hi hc).1.persist ho hl hz
  exact hw.no_high ho' hp ha hb ht hh

theorem band.survival_support (h : band w) (hi : i ≠ 0) (hs : survives w i) :
    supported (A (w++[i])) 3 (4*depth w-secondDepth w) :=
  fun _ hx hc => cube_support (h.survival_bound hi hs) hx hc

theorem band.two_signs (h : band w) (hi : i ≠ 0) (hc : c ≠ 0) (hn : i ≠ c)
    (hs : survives w i) (ht : survives w c) : supported (A w) 3 (3*depth w-secondDepth w) := by
  have hd := (h.survival_bound hi hs).sub (h.survival_bound hc ht)
  rw [show A (w++[i]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hi)),
    show A (w++[c]) = _ from U_append_sign _ (sq_eq_one_iff.mp (unit_sq hc)),
    map_sub,map_sub,sub_sub_sub_cancel_left,derivative_C_mul,derivative_C_mul,
    ← sub_mul,← map_sub,derivative_pow,show (↑(2:ℕ):𝔽) = -1 by decide,
    show 2-1 = (1:ℕ) by decide,pow_one,map_neg,map_one,neg_one_mul,neg_mul,mul_neg,
    ← mul_assoc] at hd
  unfold Van at hd
  rw [trailingDegree_neg] at hd
  have hv : HasOrder (C (c-i) : P) 0 := by
    rw [HasOrder,trailingDegree_C (sub_ne_zero.mpr hn.symm)]; rfl
  have ho := hv.mul (show HasOrder (A w) (depth w) from d_eq_natTrailingDegree _)
  have hx := depth_pos w
  have he := h.2.2.2
  have hmul : Van (4*depth w-secondDepth w-1) (C (c-i)*A w*derivative (A w)) := hd
  have hy := cancel_order (n:=3*depth w-secondDepth w-1) ho (hmul.lower (by omega))
  exact fun _ ha hb => cube_support hy ha hb

end WittCarryAtlas.High16.Entry

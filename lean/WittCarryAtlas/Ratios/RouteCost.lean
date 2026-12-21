import WittCarryAtlas.Ratios.Budget

/-! # Cost of replaying a certified exit -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

variable {l u : Point} {A B C H D : ℤ}

theorem route_cost (sl : startTest l) (su : startTest u)
    (hl : val l ≤ x) (hu : x ≤ val u) (r : Route)
    (ht : testRoute l u C H D r A B) (ha : 0 ≤ A) :
    Switch (value C H x) ∧ (0 < C+(H:ℚ)*x ∧ C+(H:ℚ)*x < D) ∧
    ∀ G : ℚ → Prop, G (27/value C H x) → Within G (r.length+1) (value A B x) := by
  obtain ⟨pl,ql,dl,_⟩ := start_sound sl
  obtain ⟨pu,qu,_⟩ := start_sound su
  have hv : 0 < val l := by linarith
  have hx := hv.trans_le hl
  induction r generalizing A B with
  | nil =>
    simp only [testRoute,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨⟨⟨rfl,rfl⟩,tl⟩,tu⟩ := ht
    obtain ⟨h₁,h₂⟩ := exit_sound pl ql tl
    obtain ⟨h₃,h₄⟩ := exit_sound pu qu tu
    have hs : Switch (value A B x) :=
      ⟨h₃.1.trans_le (value_anti ha hx hu),(value_anti ha hv hl).trans_lt h₁.2⟩
    exact ⟨hs,linear_window hl hu h₂ h₄,fun _ hg => (done_in hg 0).step (.inl ⟨hs,rfl⟩)⟩
  | cons c r ih =>
    obtain ⟨e,h⟩ := c
    simp only [testRoute,Bool.and_eq_true,decide_eq_true_eq] at ht
    obtain ⟨⟨⟨he,tl⟩,tu⟩,tr⟩ := ht
    have hn : 0 ≤ nextA h A := by unfold nextA; positivity
    have hm : Central (value (nextA h A) (nextB e h B) x) :=
      ⟨(inside_sound pu tu).1.trans_le (value_anti hn hx hu),
        (value_anti hn hv hl).trans (inside_sound pl tl).2⟩
    obtain ⟨hs,hb,hg⟩ := ih tr hn
    exact ⟨hs,hb,fun G hG => (hg G hG).step
      (.inr ⟨hm,e,h,he,by rw [next_value,inverse]⟩)⟩

theorem certificate_cost {w : List Bool} {r : Route} (hb : 0 < b)
    (ho : ¬2 ∣ b) (ha : a % 8 = 4) (ht : valid (w,r,C,H,D))
    (hl : val (lo w) ≤ frac a b) (hu : frac a b ≤ val (hi w)) :
    Within (Exit b) 16 (frac a b) := by
  simp only [valid,Bool.and_eq_true,decide_eq_true_eq] at ht
  obtain ⟨⟨⟨sl,su⟩,_,hlen,hd,h₁,h₂⟩,hr⟩ := ht
  obtain ⟨_,⟨hx,hz⟩,hw⟩ := route_cost sl su hl hu r hr (by decide)
  have hs : Switch (frac a b) :=
    ⟨(start_sound sl).2.2.1.trans_le hl,hu.trans_lt (start_sound su).2.2.2⟩
  have hq : (0:ℚ) < b := by exact_mod_cast hb
  have he : (C:ℚ)+H*frac a b = frac (C*b+H*a) b := by
    unfold frac; push_cast; field_simp
  rw [he] at hx hz
  have h₃ : 0 < C*b+H*a := by
    have := (lt_div_iff₀ hq).mp hx
    rw [zero_mul] at this
    exact_mod_cast this
  have h₄ : C*b+H*a < D*b := by exact_mod_cast (div_lt_iff₀ hq).mp hz
  obtain ⟨c,hc⟩ := residue_test.mpr ⟨h₁,h₂⟩ a b ha ho
  have h₅ : 0 < a := by
    have := (lt_div_iff₀ hq).mp hs.1
    exact_mod_cast (show (0:ℚ) < a by linarith)
  have hg : Exit b (27/value C H (frac a b)) := by
    rw [value_frac h₅,frac,div_div_eq_mul_div,show (27:ℚ)*a = ↑(27*a : ℤ) by push_cast; rfl]
    right
    rcases hd with rfl|rfl
    · exact ⟨c,5,27*a,by omega,by omega,by rw [show c*2^5 = C*b+H*a by omega]; rfl⟩
    · exact ⟨c,6,27*a,by omega,by omega,by rw [show c*2^6 = C*b+H*a by omega]; rfl⟩
  have hm : Move (frac a b) (value 27 0 (frac a b)) := .inl ⟨hs,by simp [value]⟩
  exact ((hw _ hg).step hm).mono (by omega)

end WittCarryAtlas.Ratios.Descent

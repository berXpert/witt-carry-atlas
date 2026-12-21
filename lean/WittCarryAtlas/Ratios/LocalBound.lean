import WittCarryAtlas.Ratios.Phases

/-! # Bounded paths to a smaller base at odd denominators -/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

theorem no_hard_E (hb : 0 < b) (ho : ¬2 ∣ b) {tail : List Bool}
    (hl : tail.length = 15) (hw : Walk (Hard b) b a (true::tail)) : False := by
  obtain ⟨⟨w,r,C,H,D⟩,_,ht,l,s,he⟩ := coverage tail hl
  rw [he] at hw
  have band (z) (hz : Hard b z) : 4 ≤ frac z b ∧ frac z b ≤ 28/5 := by
    have hu : (5:ℚ)*z ≤ 28*b := by exact_mod_cast hz.1.2.2
    exact ⟨hz.1.2.1.1.le,(div_le_iff₀ (by positivity : (0:ℚ) < b)).mpr (by linarith)⟩
  obtain ⟨z,hz,hl',hu⟩ := hw.locate hb band l w s
  have hn : ¬8 ∣ z := fun h => hz.2 ((eight_cost hb h hz.1.2.1).mono (by omega))
  have := hz.1.1
  exact hz.2 ((certificate_cost hb ho (by omega : z%8 = 4) ht hl' hu).mono (by omega))

theorem four_cost (hb : 0 < b) (ho : ¬2 ∣ b) (ha : 4 ∣ a) (hx : Central (frac a b)) :
    Within (Exit b) (32+6*b.toNat) (frac a b) := by
  rw [show 32+6*b.toNat = 32+4*b.toNat+2*b.toNat by omega]
  refine increasing_phase hb (Q := fun z => 4 ∣ z) ?_ ha hx
  intro z hz hc
  by_cases hh : 28*b < 5*z
  · exact .inl ((high_cost hb hz hc hh).mono (by omega))
  by_cases ht : Within (Exit b) (32+4*b.toNat) (frac z b)
  · exact .inl ht
  have hs : Hard b z := ⟨⟨hz,hc,by omega⟩,fun h => ht (h.mono (by omega))⟩
  obtain ⟨e,he,hm⟩ := hs.step hb
  cases e
  · have h := (frac_bounds (P := fun _ => False) (a := z) hb ⟨hc,id⟩).1
    exact .inr ⟨_,by simp [jump]; omega,he.1,he.2.1,hm⟩
  · obtain ⟨w,hw,hw'⟩ := hard_walk hb he 15 (fun h => ht ((h.step hm).mono (by omega)))
    exact (no_hard_E hb ho hw (a := z) ⟨hs,hw'⟩).elim

theorem gain_cost {t : ℤ} {n : ℕ} (hb : 0 < b) (ht : t = 1 ∨ t = 2)
    (next : ∀ z, 2*t ∣ z → Central (frac z b) → Within (Exit b) n (frac z b))
    (ha : t ∣ a) (hx : Central (frac a b)) :
    Within (Exit b) (n+1+2*b.toNat) (frac a b) := by
  refine increasing_phase hb (Q := fun z => t ∣ z) ?_ ha hx
  intro z hz hc
  by_cases h : End (frac z b)
  · exact .inl (done_in (.inl h) _)
  obtain ⟨e,k,he,hy,_⟩ := next_move hc h
  obtain ⟨hu,hm⟩ := num_move hb he hy
  cases k with
  | zero =>
    have he' : e = false := he.resolve_right (by decide)
    subst e
    have hh := (frac_bounds (P := fun _ => False) (a := z) hb ⟨hc,id⟩).1
    exact .inr ⟨_,by norm_num [num,offset]; omega,
      by rcases ht with rfl|rfl <;> norm_num [num,offset]; omega,hu,hm⟩
  | succ k =>
    have hd : t ∣ offset e*b-3*z := by
      rcases ht with rfl|rfl <;> cases e <;> norm_num [offset] <;> omega
    have hh := dvd_mul_of_dvd_right hd ((2:ℤ)^k)
    left
    apply Within.step _ hm
    apply next _ _ hu
    unfold num
    rw [pow_succ',mul_assoc]
    rcases ht with rfl|rfl <;> norm_num <;> omega

theorem odd_cost (hb : 0 < b) (ho : ¬2 ∣ b) (hx : Central (frac a b)) :
    Within (Exit b) (34+10*b.toNat) (frac a b) := by
  have ht (z) (hz : (2:ℤ)*1 ∣ z) (hc : Central (frac z b)) :=
    gain_cost (n := 32+6*b.toNat) hb (Or.inr rfl)
      (fun _ hd hh => four_cost hb ho hd hh) hz hc
  exact (gain_cost hb (Or.inl rfl) ht (one_dvd _) hx).mono (by omega)

end WittCarryAtlas.Ratios.Descent

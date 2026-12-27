import WittCarryAtlas.Binomial.Last18

/-! # Delayed response and the first surviving inner coefficient -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Inner18
open Witt Ternary Transport18 Response18 List18 Last18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i j k n l : ℕ} {a b : 𝔽} {p q : 𝒫}

/-- Signed first noncube term, with its coefficient supplied separately. -/
def Read (p : 𝒫) (i : ℕ) (a : 𝔽) := Rel p 0 i ∧ ¬3 ∣ i ∧ p.coeff i = a

theorem Read.congr (hp : Read p i a) (h : Rel q p (i+1)) : Read q i a :=
  ⟨(h.cut (Nat.le_succ i)).trans hp.1,hp.2.1,
    (h.read (Nat.lt_succ_self i) hp.2.1).trans hp.2.2⟩

private theorem of_van (h : Van (p-q) i) : Rel p q i := ⟨0,by simpa using h⟩

theorem Read.scale (hp : Read p i a) (b : 𝔽) : Read (C b*p) i (b*a) :=
  ⟨by simpa using hp.1.scale b,hp.2.1,by rw [coeff_C_mul,hp.2.2]⟩

private theorem mono (h : First p (3*j) b) : Van (p-T b j) (3*j+1) := by
  apply Van.of_eq
  intro k hk
  rw [T,coeff_C_mul_X_pow]
  split
  · subst k; exact h.2.1
  · exact le_order_iff.mp h.1 k (by omega)

private theorem low_mono (h : Van (p-T b j) (3*j+1)) (hb : b ≠ 0) :
    First p (3*j) b := by
  have ht : Van (X^(3*j)) (3*j) := le_order_iff.mpr (X_pow_dvd_iff.mp (dvd_refl _))
  have hh : First (T b j) (3*j) b := ⟨ht.left _,by simp [T],hb⟩
  exact hh.congr h (by omega)

private theorem shifted (hp : Read p i a) (b : 𝔽) (j : ℕ) :
    Read (T b j*p) (i+3*j) (b*a) := by
  refine ⟨by simpa using shift hp.1 b j,by have := hp.2.1; omega,?_⟩
  rw [T,mul_assoc,coeff_C_mul,coeff_X_pow_mul,hp.2.2]

/-- A square gains the leading order and changes the sign. -/
theorem Read.sq (hp : Read p i a) (hf : First p (3*j) b) (hi : 3*j < i) :
    Read (p^2) (i+3*j) (-b*a) := by
  apply (shifted hp (-b) j).congr
  have hh := Transport18.square hp.1 (mono hf) hi
  simpa only [T,map_neg,neg_mul,zero_sub,← Nat.add_assoc] using hh

/-- The second product is invisible if the second factor agrees with a
cube long enough. No derivative computation on the product is needed. -/
theorem Read.product (hp : Read p i a) (hl : Van p k) (hk : k ≤ i)
    (hf : First q (3*j) b) (hq : Rel q 0 n)
    (ht : i+3*j+1 ≤ n+k) :
    Read (q*p) (i+3*j) (b*a) := by
  apply (shifted hp b j).congr
  obtain ⟨r,hr⟩ := hp.1
  rw [sub_zero] at hr
  have hv : Van (r^3) k := by simpa using hl.sub (hr.cut hk)
  obtain ⟨s,hs⟩ := hq
  rw [sub_zero] at hs
  refine ⟨(s-C b*X^j)*r,?_⟩
  rw [mul_pow,sub_pow_char,mul_pow,cube_const,← pow_mul,Nat.mul_comm j 3]
  have h1 := ((mono hf).mul hr).cut (show i+3*j+1 ≤ 3*j+1+i by omega)
  have h2 := (hs.mul hv).cut ht
  convert h1.add h2 using 1
  unfold T
  ring

/-- At k=1 the inner comparison reduces to the negative product
and a square which begins beyond the target. -/
theorem inner_product (hp : Read p 11179 1) (hv : Van p 8748)
    (hw : First q (3*l) (-1)) (hc : Rel q 0 (3*l+2432)) (hl : 3807 ≤ l) :
    Read (innerQ 1 1 p q) (11179+3*l) 1 := by
  have ht := hp.product hv (by decide) hw hc (by omega)
  have hs : Read (C (-1)* (q*p)) (11179+3*l) 1 := by
    simpa using ht.scale (-1)
  apply hs.congr
  apply of_van
  have h2 := (hw.1.pow 2).cut (show 11179+3*l+1 ≤ 2*(3*l) by omega)
  convert (Van.zero _).sub h2 using 1
  rw [innerQ,map_one,map_neg,map_one,one_mul,one_mul,one_mul,sub_sq,
    show (2:𝒫) = -1 by
      rw [show (2:𝒫) = C (2:𝔽) by rw [map_ofNat],show (2:𝔽) = -1 by decide,
        map_neg,map_one]]
  ring

/-- Only responses of the fourteen-unit prefix appear in the external
hypotheses. The first noncube need not be the first ordinary term. -/
structure Delay (w : List 𝔽) (l : ℕ) : Prop where
  low : 3807 ≤ l
  high : l ≤ 3889
  lead : First (A (w++[2])) l (-1)
  visible : Read (A (w++[2])) 3889 (-1)
  aux : ∀ i, 13122 ≤ i → i < 3*l+2432 → ¬3 ∣ i → (auxC (w++[2])).coeff i = 0

private theorem two : (2:𝔽) ≠ 0 := by decide

/-- L = B + A², with B a cube in the entire required window. -/
theorem square13 (h : Start w 243 1 2) (hd : Delay w l) :
    Read (A w^2) 3889 (-1) := by
  apply hd.visible.congr
  obtain ⟨r,hr⟩ := h.bClass.cut (show 3890 ≤ 17*243-1 by decide)
  rw [sub_zero] at hr
  refine ⟨0-r,?_⟩
  rw [show A (w++[2]) = B w-C 2*A w^2 from U_append_sign _ (sq_eq_one_iff.mp (unit_sq two)),
    show (2:𝔽) = -1 by decide,map_neg,map_one,sub_pow_char]
  convert (Van.zero _).sub hr using 1
  ring

theorem first15 (h : Start w 243 1 2) (hd : Delay w l) :
    Read (A (w++[2]++[1])) 6805 (-1) := by
  have hf : First (A w^2) (3*972) 1 := by
    have ha := low_mono (j:=2*243) (h.aGap.cut (by decide)) one_ne_zero
    simpa only [one_pow] using ha.pow 2
  have h4 : Read (C 2*A w^4) 6805 (-1) := by
    have ht := ((square13 h hd).sq hf (by decide)).scale 2
    rw [← pow_mul,show (2:ℕ)*2 = 4 by decide,show (2:𝔽)*(-1 * -1) = -1 by decide] at ht
    exact ht
  apply h4.congr
  refine ⟨A w,?_⟩
  rw [show A (w++[2]++[1]) = B (w++[2])-C 1*A (w++[2])^2 from
    U_append_sign _ (Or.inl rfl),map_one,one_mul]
  have hl := hd.low
  have hy := (hd.lead.1.pow 2).cut (show 6806 ≤ 2*l by omega)
  have hz := (h.z two).cut (show 6806 ≤ 36*243 by decide)
  have h5 := (h.low.1.pow 5).cut (show 6806 ≤ 5*(6*243) by decide)
  convert (hz.add h5).sub hy using 1
  ring

theorem product_input (h : Start w 243 1 2) (hd : Delay w l) :
    Read (A (w++[2]++[1])^2) 11179 1 := by
  have hf := low_mono (j:=6*243) ((h.u_gap two one_ne_zero).cut (by decide)) one_ne_zero
  have ht := (first15 h hd).sq hf (by decide)
  rw [show (-1:𝔽)*(-1) = 1 by decide] at ht
  exact ht

theorem second_lead (h : Start w 243 1 2) (hd : Delay w l) :
    First (B (w++[2]++[1])) (3*l) (-1) := by
  have hf := hd.lead.pow 3
  rw [show (-1:𝔽)^3 = -1 by decide] at hf
  have hl := hd.low
  have hu := hd.high
  apply hf.congr (m:=3*l+1) _ (by omega)
  apply ((h.v two one_ne_zero).cut (show 3*l+1 ≤ 54*243 by omega)).trans
  rw [add_sub_cancel_left]
  exact ((hd.lead.1.pow 4).left _).cut (by omega)

theorem second_class (h : Start w 243 1 2) (hd : Delay w l) :
    Rel (B (w++[2]++[1])) 0 (3*l+2432) := by
  have hl := hd.low
  have hu := hd.high
  have hy := hd.lead.1
  have hz := (low_mono (j:=6*243) ((h.z_gap two).cut (by decide)) one_ne_zero).1
  have h4 := (hy.pow 4).cut (show 3*l+2432 ≤ 4*l by omega)
  have h5 := (hy.pow 5).cut (show 3*l+2432 ≤ 5*l by omega)
  have h7 := (hy.pow 7).cut (show 3*l+2432 ≤ 7*l by omega)
  have h8 := (hy.pow 8).cut (show 3*l+2432 ≤ 8*l by omega)
  have h22 := ((hy.pow 2).mul (hz.pow 2)).cut (show 3*l+2432 ≤ 2*l+2*(3*1458) by omega)
  have h41 := ((hy.pow 4).mul hz).cut (show 3*l+2432 ≤ 4*l+3*1458 by omega)
  have hv : Van (B (w++[2]++[1]) - auxC (w++[2])) (3*l+2432) := by
    rw [B_append_sign _ (Or.inl rfl),map_one,one_mul,one_mul,one_mul]
    convert ((((h4.add h5).sub h7).sub h8).add h22).sub h41 using 1
    ring
  have hh : Rel (B (w++[2]++[1])) 0 13122 := by
    refine ⟨A (w++[2]),?_⟩
    rw [sub_zero]
    apply (h.v two one_ne_zero).trans
    rw [add_sub_cancel_left]
    exact ((hy.pow 4).left _).cut (by omega)
  apply criterion.mpr
  intro i hi hn
  by_cases hk : i < 13122
  · exact criterion.mp hh i hk hn
  rw [hv.eq i hi,hd.aux i (by omega) hi hn]

theorem inner (h : Start w 243 1 2) (hd : Delay w l) :
    Read (innerQ 1 1 (A (w++[2]++[1])^2) (B (w++[2]++[1]))) (11179+3*l) 1 :=
  inner_product (product_input h hd) ((h.next two one_ne_zero).low.1.pow 2)
    (second_lead h hd) (second_class h hd) hd.low

def prior (z : ℕ) := run (seed z 2 1 1 1 1) [(2,1),(2,2),(1,1),(2,1)]

theorem prior_start (z : ℕ) : Start (prior z) 243 1 2 := by
  let l : Pairs := [(2,1),(2,2),(1,1),(2,1)]
  have hl : List18.Units l := by simp [List18.Units,l]; decide
  have hs := word_start z two one_ne_zero one_ne_zero one_ne_zero one_ne_zero hl
  rw [show trit (2-1-1) l = 2 by decide,show -(2:𝔽) = 1 by decide,
    show 3*3^l.length = 243 by decide] at hs
  exact hs

theorem stem_eq (z : ℕ) : stem z = prior z++[2]++[1] := by
  simp [stem,prior,run]

private theorem exact_data (p : 𝒫) : Data 729 p p :=
  ⟨by rw [sub_self]; exact Van.zero _, Rel.refl _ _⟩

theorem stem_read {z : ℕ} (hd : Delay (prior z) l) :
    Read (innerQ 1 1 (A (stem z)^2) (B (stem z))) (11179+3*l) 1 := by
  rw [stem_eq]
  exact inner (prior_start z) hd

theorem endpoint {z : ℕ} (hd : Delay (prior z) l) :
    Read (terminal z 1) (89911+3*l) (-1) := by
  have ht := matching z (exact_data _) (exact_data _)
  have hh := stem_read hd
  have hu := hd.high
  have hi : 11179+3*l < 24056 := by omega
  have hc := read_shift ht hi hh.2.1
  rw [hh.2.2,mul_one] at hc
  rw [show 89911+3*l = 11179+3*l+3*26244 by omega]
  exact ⟨(detect (by decide : (-1:𝔽) ≠ 0) ht hi.le).mpr hh.1,by have := hh.2.1; omega,hc⟩

theorem no_zero (hf : First (A (prior 0++[2])) 3889 (-1))
    (ha : ∀ i, 13122 ≤ i → i < 14099 → ¬3 ∣ i → (auxC (prior 0++[2])).coeff i = 0) :
    Read (innerQ 1 1 (A (stem 0)^2) (B (stem 0))) 22846 1 ∧
    Read (terminal 0 1) 101578 (-1) := by
  have hv : Read (A (prior 0++[2])) 3889 (-1) :=
    ⟨criterion.mpr (fun i hi _ => le_order_iff.mp hf.1 i hi),by decide,hf.2.1⟩
  have hd : Delay (prior 0) 3889 := ⟨by decide,le_rfl,hf,hv,ha⟩
  exact ⟨stem_read hd,endpoint hd⟩

theorem one_zero (hf : First (A (prior 1++[2])) 3807 (-1))
    (hv : Read (A (prior 1++[2])) 3889 (-1))
    (ha : ∀ i, 13122 ≤ i → i < 13853 → ¬3 ∣ i → (auxC (prior 1++[2])).coeff i = 0) :
    Read (innerQ 1 1 (A (stem 1)^2) (B (stem 1))) 22600 1 ∧
    Read (terminal 1 1) 101332 (-1) := by
  have hd : Delay (prior 1) 3807 := ⟨le_rfl,by decide,hf,hv,ha⟩
  exact ⟨stem_read hd,endpoint hd⟩

end WittCarryAtlas.Binomial.Inner18

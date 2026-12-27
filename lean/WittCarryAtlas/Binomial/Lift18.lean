import WittCarryAtlas.Ternary.RowAgreement

/-! # The precision sequence for the local lifting equation

All jets use polynomial representatives. Equality below exclusive precision n
is Van (p - q) n. H¹ is presented by its zero-class predicate Image.
-/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Lift18
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {g p q a h u v : 𝒫} {m n j d : ℕ} {s c : 𝔽}

def slot (m : ℕ) (c : 𝔽) : 𝒫 := C c * X^m

theorem slot_van (m : ℕ) (c : 𝔽) : Van (slot m c) m := by
  apply le_order_iff.mpr
  intro i hi
  simp [slot, hi.ne]

@[simp] theorem slot_read (m : ℕ) (c : 𝔽) : (slot m c).coeff m = c := by
  simp [slot]

private theorem step (hp : Van p m) (hc : p.coeff m = 0) : Van p (m+1) := by
  apply le_order_iff.mpr
  intro i hi
  rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h|rfl
  · exact le_order_iff.mp hp _ h
  · exact hc

/-- Fill any tail by successive division by the nonzero leading coefficient. -/
theorem fill (hg : HasOrder g d) (hp : Van p (d+m)) (n : ℕ) :
    ∃ h : 𝒫, Van h m ∧ Van (p-g*h) n := by
  induction n with
  | zero => exact ⟨0, Van.zero _, by simp [Van]⟩
  | succ n ih =>
    by_cases hn : n < d+m
    · exact ⟨0, Van.zero _, by simpa using hp.cut (show n+1 ≤ d+m by omega)⟩
    obtain ⟨h,hh,hr⟩ := ih
    let r := p-g*h
    let c := r.coeff n / g.coeff d
    have hs := slot_van (n-d) c
    have hv : Van g d := le_of_eq hg.symm
    have eq : d+(n-d) = n := by omega
    have hc := coeff_mul_of_order_ge hv hs
    rw [eq, slot_read, show g.coeff d * c = r.coeff n from
      mul_div_cancel₀ _ hg.coeff_ne_zero] at hc
    refine ⟨h+slot (n-d) c, hh.add (hs.cut (by omega)), ?_⟩
    rw [mul_add, show p-(g*h+g*slot (n-d) c) = p-g*h-g*slot (n-d) c by ring]
    have ht := hv.mul hs
    rw [eq] at ht
    exact step (hr.sub ht) (by rw [coeff_sub, hc]; exact sub_self _)

/-- The h representative is unique through the last observable tail slot. -/
theorem cancel (hg : HasOrder g 486) :
    Van (g*h) 1245 ↔ Van h 759 := by
  unfold Van
  rw [trailingDegree_mul, hg, show (1245:ℕ) = 486+759 by decide, ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)]

def δ (s : 𝔽) (g a h : 𝒫) := C s * a^3 + g*h

def Kernel (s : 𝔽) (g : 𝒫) (m : ℕ) (a h : 𝒫) :=
  Van a 405 ∧ Van h m ∧ Van (δ s g a h) 1245

def Image (s : 𝔽) (g : 𝒫) (m : ℕ) (p : 𝒫) :=
  ∃ a h : 𝒫, Van a 405 ∧ Van h m ∧ Van (p - δ s g a h) 1245

theorem delta_sub (s : 𝔽) (g a h u v : 𝒫) :
    δ s g (a-u) (h-v) = δ s g a h - δ s g u v := by
  unfold δ
  rw [sub_pow_char]
  ring

/-- Changing representatives in I[405,415) and I[m,759) changes nothing. -/
theorem delta_congr (hg : HasOrder g 486) (ha : Van (a-u) 415)
    (hh : Van (h-v) 759) (s : 𝔽) :
    Van (δ s g a h - δ s g u v) 1245 := by
  rw [← delta_sub]
  exact ((ha.pow 3).left _).add ((cancel hg).mpr hh)

/-- Difference of two lifts is a kernel element, and adding one preserves a lift. -/
theorem fiber (ha : Van a 405) (hh : Van h m)
    (hu : Van u 405) (hv : Van v m) (hp : Van (p - δ s g u v) 1245) :
    Van (p - δ s g a h) 1245 ↔ Kernel s g m (a-u) (h-v) := by
  rw [Kernel, delta_sub, and_iff_right (ha.sub hu), and_iff_right (hh.sub hv)]
  constructor
  · intro ht
    simpa using hp.sub ht
  · intro ht
    simpa using hp.sub ht

theorem unique_h (hg : HasOrder g 486) (ha : Van (a-u) 415)
    (hk : Kernel s g m a h) (hl : Kernel s g m u v) : Van (h-v) 759 := by
  have hx := hk.2.2.sub hl.2.2
  rw [← delta_sub, δ] at hx
  apply (cancel hg).mp
  simpa using hx.sub ((ha.pow 3).left (C s))

/-- The free coordinates of H⁰ are exactly the final A slots. -/
theorem kernel_iff (hs : s ≠ 0) (hg : HasOrder g 486) (hm : 729 ≤ m) (hn : m ≤ 759) :
    (∃ h, Kernel s g m a h) ↔ Van a ((486+m+2)/3) := by
  constructor
  · rintro ⟨h,_,hh,hk⟩
    have hv : Van g 486 := le_of_eq hg.symm
    have hx : Van (C s * a^3) (486+m) := by
      simpa [δ] using (hk.cut (show 486+m ≤ 1245 by omega)).sub (hv.mul hh)
    apply le_order_iff.mpr
    intro i hi
    have he := le_order_iff.mp hx (i*3) (by omega)
    rw [coeff_C_mul, ← expand_cube, coeff_expand_mul (by decide : 0 < 3)] at he
    exact (mul_eq_zero.mp he).resolve_left hs
  · intro ha
    have hh : Van (0 - C s * a^3) (486+m) :=
      (Van.zero _).sub (((ha.pow 3).left _).cut (by omega))
    obtain ⟨h,hv,hk⟩ := fill hg hh 1245
    refine ⟨h, ha.cut (by omega), hv, ?_⟩
    rw [show 0-C s*a^3-g*h = 0 - δ s g a h by unfold δ; ring] at hk
    simpa using (Van.zero 1245).sub hk

/-- All consistency conditions, for arbitrary target representatives. -/
theorem image_iff (hs : s ≠ 0) (hg : HasOrder g 486) (hn : m ≤ 759)
    (hp : Van p 1215) :
    Image s g m p ↔ ∀ i < 486+m, ¬3 ∣ i → p.coeff i = 0 := by
  constructor
  · rintro ⟨a,h,_,hh,he⟩ i hi hd
    have hv : Van g 486 := le_of_eq hg.symm
    rw [he.eq i (by omega), δ, coeff_add, le_order_iff.mp (hv.mul hh) i hi,
      coeff_C_mul, ← expand_cube, coeff_expand (by decide : 0 < 3), if_neg hd,
      mul_zero, zero_add]
  · intro hh
    let a := C s * contract 3 p
    have ha : Van a 405 := by
      apply Van.left
      apply le_order_iff.mpr
      intro i hi
      rw [coeff_contract (by decide : 3 ≠ 0)]
      exact le_order_iff.mp hp _ (by omega)
    have hsq : C s * a^3 = (contract 3 p)^3 := by
      unfold a
      rw [mul_pow, cube_const, ← mul_assoc, ← map_mul, ← sq, unit_sq hs, map_one, one_mul]
    have he : Van (p - C s * a^3) (486+m) := by
      apply Van.of_eq
      intro i hi
      rw [hsq, ← expand_cube, coeff_expand (by decide : 0 < 3)]
      split
      · rename_i hd
        rw [coeff_contract (by decide : 3 ≠ 0), Nat.div_mul_cancel hd]
      · exact hh i hi (by assumption)
    obtain ⟨h,hv,hk⟩ := fill hg he 1245
    exact ⟨a,h,ha,hv,by rwa [show p-δ s g a h = p-C s*a^3-g*h by unfold δ; ring]⟩

/-- Equality in H¹ is agreement on the obstruction coordinates. -/
theorem class_eq (hs : s ≠ 0) (hg : HasOrder g 486) (hn : m ≤ 759)
    (hp : Van p 1215) (hq : Van q 1215) :
    Image s g m (p-q) ↔ ∀ i < 486+m, ¬3 ∣ i → p.coeff i = q.coeff i := by
  rw [image_iff hs hg hn (hp.sub hq)]
  simp only [coeff_sub, sub_eq_zero]

/-- The coefficient map is well defined modulo the h precision. -/
theorem read_congr (hm : m < 759) (hh : Van (h-v) 759) :
    h.coeff m = v.coeff m := hh.eq _ hm

/-- The left injection uses the same representatives and equality relation. -/
theorem inclusion (hk : Kernel s g (m+1) a h) : Kernel s g m a h :=
  ⟨hk.1,hk.2.1.cut (by omega),hk.2.2⟩

/-- Exactness at the larger kernel. -/
theorem exact_kernel (hk : Kernel s g m a h) :
    Kernel s g (m+1) a h ↔ h.coeff m = 0 :=
  ⟨fun hl => le_order_iff.mp hl.2.1 m (by omega),
   fun he => ⟨hk.1,step hk.2.1 he,hk.2.2⟩⟩

/-- Exactness at the newly read coefficient. The boundary is represented
by g times the monomial of degree m. -/
theorem exact_slot :
    (∃ a h, Kernel s g m a h ∧ h.coeff m = c) ↔
      Image s g (m+1) (g * slot m c) := by
  constructor
  · rintro ⟨a,h,⟨ha,hh,hk⟩,hc⟩
    refine ⟨0-a,slot m c-h,(Van.zero _).sub ha,step ((slot_van m c).sub hh) ?_,?_⟩
    · rw [coeff_sub, slot_read, hc, sub_self]
    · rw [delta_sub, show δ s g 0 (slot m c) = g * slot m c by simp [δ], sub_sub_cancel]
      exact hk
  · rintro ⟨a,h,ha,hh,hk⟩
    refine ⟨0-a,slot m c-h,⟨(Van.zero _).sub ha,
      (slot_van m c).sub (hh.cut (by omega)),?_⟩,?_⟩
    · rw [delta_sub, show δ s g 0 (slot m c) = g * slot m c by simp [δ]]
      exact hk
    · rw [coeff_sub,slot_read,le_order_iff.mp hh _ (by omega),sub_zero]

/-- Exactness at the finer cokernel, expressed as equality modulo its image. -/
theorem exact_image :
    Image s g m p ↔ ∃ c, Image s g (m+1) (p - g*slot m c) := by
  constructor
  · rintro ⟨a,h,ha,hh,hk⟩
    refine ⟨h.coeff m,a,h-slot m (h.coeff m),ha,step (hh.sub (slot_van _ _)) ?_,?_⟩
    · rw [coeff_sub,slot_read,sub_self]
    · convert hk using 1
      unfold δ
      ring
  · rintro ⟨c,a,h,ha,hh,hk⟩
    refine ⟨a,h+slot m c,ha,(hh.cut (by omega)).add (slot_van _ _),?_⟩
    convert hk using 1
    unfold δ
    ring

/-- The map on cokernels is well defined and onto, by the identity on targets. -/
theorem forget (hp : Image s g (m+1) p) : Image s g m p := by
  obtain ⟨a,h,ha,hh,hk⟩ := hp
  exact ⟨a,h,ha,hh.cut (by omega),hk⟩

/-- The coefficient removes a free coordinate exactly every third step.
At every other step it adds a consistency condition. -/
theorem transition (hs : s ≠ 0) (hg : HasOrder g 486) (hm : 729 ≤ m) (hn : m < 759) :
    (∃ a h, Kernel s g m a h ∧ h.coeff m = c) ↔ c = 0 ∨ 3 ∣ (486+m) := by
  have hv : Van g 486 := le_of_eq hg.symm
  have ht := hv.mul (slot_van m c)
  rw [exact_slot, image_iff hs hg (by omega) (ht.cut (by omega))]
  constructor
  · intro he
    by_cases hd : 3 ∣ (486+m)
    · exact Or.inr hd
    have h0 := he (486+m) (by omega) hd
    rw [coeff_mul_of_order_ge hv (slot_van m c), slot_read] at h0
    exact Or.inl ((mul_eq_zero.mp h0).resolve_left hg.coeff_ne_zero)
  · intro he i hi hd
    rcases he with rfl|hd'
    · simp [slot]
    exact le_order_iff.mp ht i (by
      have hne : i ≠ 486+m := fun e => hd (e.symm ▸ hd')
      omega)

/-- Linearization of the actual truncated discrepancy. -/
theorem linearize (hh : Van h m) (hm : 729 ≤ m) (s : 𝔽) (g a p q : 𝒫) :
    Van (p + (g+h)^2 - C s*(q+a)^3) 1245 ↔
      Van ((p+g^2-C s*q^3) - δ s g a h) 1245 := by
  have h2 := (hh.pow 2).cut (show 1245 ≤ 2*m by omega)
  have he : p+(g+h)^2-C s*(q+a)^3 = ((p+g^2-C s*q^3) - δ s g a h) + h^2 := by
    rw [add_pow_char q a 3, add_sq, show (2:𝒫) = -1 by
      rw [show (2:𝒫) = C (2:𝔽) by rw [map_ofNat], show (2:𝔽) = -1 by decide,
        map_neg, map_one]]
    unfold δ
    ring
  rw [he]
  exact ⟨fun ht => by simpa using ht.sub h2, fun ht => ht.add h2⟩

end WittCarryAtlas.Binomial.Lift18

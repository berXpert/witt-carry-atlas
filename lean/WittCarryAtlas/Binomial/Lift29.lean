import WittCarryAtlas.Binomial.Lift28

/-! # Tangent attainment and the obstruction to two fixed ternary readings -/
noncomputable section
set_option maxRecDepth 4096
open Polynomial
namespace WittCarryAtlas.Binomial.Lift29
open Witt Ternary Lift26 Lift27
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
local notation "J" => jet 432
local notation "B" => (ZMod 3 × ZMod 3)

variable {f g p : 𝒫} {c : 𝔽} {n h : ℕ}

def Tangent (f : 𝒫) := Van (f-X) 2

inductive Chain : ℕ → 𝒫 → Prop
  | start : Chain 0 X
  | next {k : ℕ} {f : 𝒫} (prev : Chain k f) (c : 𝔽) :
      Chain (k+1) (f.comp (X+C c*X^(k+2)))

theorem Tangent.step (hf : Tangent f) : Step f 1 ((f-X).coeff 2) :=
  ⟨by decide,hf,rfl⟩

private theorem later (hp : Van p n) (hg : Step g h c) :
    Van (p.comp g-p) (n+h) := by
  apply invariant hg
  intro i hi _
  have hn : n ≤ i := le_of_not_gt fun he => mem_support_iff.mp hi (le_order_iff.mp hp i he)
  have h1 : 1 ≤ part i := by unfold part; exact Nat.one_le_pow _ _ (by decide)
  exact Nat.add_le_add hn (Nat.le_mul_of_pos_right h h1)

theorem Chain.tangent (hf : Chain n f) : Tangent f := by
  induction hf with
  | start => simp [Tangent,Van.zero]
  | @next k f prev c ih =>
    have h1 : Van (f-X) 2 := ih
    have h2 : Van (X : 𝒫) 1 := le_order_iff.mpr (by simp)
    have h3 : Van f 1 := by simpa using (h1.cut (show 1 ≤ 2 by decide)).add h2
    have hg := elementary (show 0 < k+1 by omega) c
    simpa [Tangent] using ((later h3 hg).cut (show 2 ≤ 1+(k+1) by omega)).add h1

private theorem pivot137 (hg : Step g h c) :
    Van (g^137-X^137) (137+h) ∧ (g^137-X^137).coeff (137+h) = -c := by
  have h1 : part 137 = 1 := by
    rw [part,Nat.factorization_eq_zero_of_not_dvd (by decide : ¬3 ∣ 137),pow_zero]
  simpa only [reach,unitPart,h1,mul_one,Nat.div_one,neg_one_mul,
    show ((137 : ℕ) : 𝔽) = -1 by decide] using monomial hg 137

private theorem raise (hp : Van p n) (he : p.coeff n = 0) : Van p (n+1) := by
  apply le_order_iff.mpr
  intro i hi
  rcases Nat.lt_or_eq_of_le (Nat.le_of_lt_succ hi) with h|rfl
  · exact le_order_iff.mp hp _ h
  · exact he

theorem attain_root (p : 𝒫) (hp : Van p 138) (k : ℕ) :
    ∃ f : 𝒫, Chain k f ∧ Van (f^137-X^137-p) (138+k) := by
  induction k with
  | zero =>
    refine ⟨X,.start,?_⟩
    exact (show Van ((X : 𝒫)^137-X^137) 138 by simp [Van.zero]).sub hp
  | succ k ih =>
    obtain ⟨f,hf,he⟩ := ih
    let c := (f^137-X^137-p).coeff (138+k)
    let g : 𝒫 := X+C c*X^(k+2)
    have hg : Step g (k+1) c := elementary (by omega) c
    have hl := later (pivot137 hf.tangent.step).1 hg
    rw [sub_comp,pow_comp,pow_comp,X_comp] at hl
    have hm := pivot137 hg
    rw [show 137+(k+1) = 138+k by omega] at hm
    have ha := raise (he.add hm.1) (by rw [coeff_add,hm.2]; exact add_neg_cancel _)
    refine ⟨_,.next hf c,?_⟩
    convert ha.add hl using 1
    · dsimp [g]
      ring

theorem attain (p : 𝒫) (hp : Van p 138) :
    ∃ f : 𝒫, Chain 6 f ∧ J (f^411) = J (X^411) + J (p^3) := by
  obtain ⟨f,hf,he⟩ := attain_root p hp 6
  have hv : Van ((f^137-X^137-p)^3) 432 := he.pow 3
  rw [sub_pow_char,sub_pow_char,← pow_mul,← pow_mul,show 137*3 = 411 by decide] at hv
  refine ⟨f,hf,?_⟩
  have hx := zero_iff.mpr hv
  rw [map_sub,map_sub,sub_eq_zero,sub_eq_iff_eq_add] at hx
  rw [hx,add_comm]

def P (f : 𝒫) := J (f^414 + f^426)
def Q (f : 𝒫) := J (f^423 + f^429)

private theorem part_at (i u r : ℕ) (he : i = 3^r*u) (hu : ¬3 ∣ u) :
    part i = 3^r := by
  have h : u ≠ 0 := by rintro rfl; exact hu (dvd_zero _)
  rw [he,part,Nat.factorization_mul (by positivity) h,Finsupp.add_apply,
    Nat.factorization_pow_self (by decide : Nat.Prime 3),
    Nat.factorization_eq_zero_of_not_dvd hu,add_zero]

private theorem fixed (hf : Step f 1 c) (i : ℕ) (hi : 432 ≤ i + part i) :
    J (f^i) = J (X^i) := by
  rw [← sub_eq_zero,← map_sub,zero_iff]
  exact (monomial hf i).1.cut (by simpa [reach] using hi)

theorem fixedA (hf : Tangent f) : J (f^405) = J (X^405) :=
  fixed hf.step _ (by rw [part_at 405 5 4 (by decide) (by decide)]; decide)

theorem fixedQ (hf : Tangent f) : Q f = Q X := by
  have a := fixed hf.step 423 (by rw [part_at 423 47 2 (by decide) (by decide)]; decide)
  have b := fixed hf.step 429 (by rw [part_at 429 143 1 (by decide) (by decide)]; decide)
  rw [Q,Q,map_add,map_add,a,b]

private theorem shear (hf : Step f 1 c) (i r : ℕ) (hi : ¬3 ∣ i)
    (hu : (i : 𝔽) = 1) (hb : 432 ≤ 3^r*(i+2)) :
    J (f^(i*3^r)) = J (X^(i*3^r)) + c • J (X^((i+1)*3^r)) := by
  have hn : part i = 1 := by
    rw [part,Nat.factorization_eq_zero_of_not_dvd hi,pow_zero]
  have ht := monomial hf i
  simp only [reach,unitPart,hn,mul_one,Nat.div_one,hu,one_mul] at ht
  have hv := raise (ht.1.sub (Lift18.slot_van (i+1) c))
    (by rw [coeff_sub,ht.2,Lift18.slot_read,sub_self])
  have hx := (hv.pow (3^r)).cut hb
  have hc : (C c : 𝒫)^(3^r) = C c := by
    clear hx hb
    induction r with
    | zero => simp
    | succ r ih => rw [pow_succ,pow_mul,ih,cube_const]
  rw [Lift18.slot,sub_pow_char_pow,sub_pow_char_pow,mul_pow,hc,← pow_mul,← pow_mul,
    ← pow_mul,C_mul'] at hx
  have he := zero_iff.mpr hx
  rw [map_sub,map_sub,map_smul,sub_eq_zero,sub_eq_iff_eq_add] at he
  rw [he,add_comm]

theorem moveP (hf : Step f 1 c) : P f = P X + c • Q X := by
  have a : J (f^414) = J (X^414) + c • J (X^423) :=
    shear hf 46 2 (by decide) (by decide) (by decide)
  have b : J (f^426) = J (X^426) + c • J (X^429) :=
    shear hf 142 1 (by decide) (by decide) (by decide)
  simp only [P,Q,map_add,a,b,smul_add]
  exact add_add_add_comm _ _ _ _

/-- Necessary comparisons between points with the same first sign
in opposite mixed orbits. The signed Q coefficient runs through both units. -/
def Mixed (L : V 432 →ₗ[𝔽] B) :=
  ∀ f : 𝒫, Tangent f → ∀ b a : 𝔽, a ≠ 0 → L (b • P f + a • Q f) ≠ 0

def plane (L : V 432 →ₗ[𝔽] B) : B →ₗ[𝔽] B :=
  (LinearMap.fst 𝔽 𝔽 𝔽).smulRight (L (P X)) + (LinearMap.snd 𝔽 𝔽 𝔽).smulRight (L (Q X))

theorem plane_apply (L : V 432 →ₗ[𝔽] B) (z : B) :
    plane L z = L (z.1 • P X + z.2 • Q X) := by
  rw [map_add,map_smul,map_smul]
  rfl

theorem plane_bijective {L : V 432 →ₗ[𝔽] B} (hm : Mixed L) :
    Function.Bijective (plane L) := by
  have hi : Function.Injective (plane L) := by
    rw [injective_iff_map_eq_zero]
    rintro ⟨b,d⟩ h
    rw [plane_apply] at h
    change L (b • P X + d • Q X) = 0 at h
    by_cases hd : d = 0
    · subst d
      by_cases hb : b = 0
      · subst b; rfl
      have hg := elementary (show 0 < 1 by decide) (-1)
      have ht : Tangent (X+C (-1 : 𝔽)*X^(1+1)) := hg.2.1
      have bad := hm _ ht b b hb
      rw [moveP hg,fixedQ ht,smul_add,neg_one_smul,smul_neg,add_assoc,neg_add_cancel,
        add_zero] at bad
      rw [zero_smul,add_zero] at h
      exact (bad h).elim
    · exact (hm X (by simp [Tangent,Van.zero]) b d hd h).elim
  exact ⟨hi,Finite.surjective_of_injective hi⟩

theorem attain_plane (b d : 𝔽) :
    ∃ f : 𝒫, Chain 6 f ∧ J (f^411) = J (X^411) + (b • P X + d • Q X) := by
  have h := (Lift18.slot_van 138 b).add
    ((Lift18.slot_van 142 b).cut (by decide : 138 ≤ 142))
  have k := ((Lift18.slot_van 141 d).cut (by decide : 138 ≤ 141)).add
    ((Lift18.slot_van 143 d).cut (by decide : 138 ≤ 143))
  obtain ⟨f,hf,he⟩ := attain _ (h.add k)
  refine ⟨f,hf,?_⟩
  simp only [Lift18.slot,add_pow_char,mul_pow,cube_const,← pow_mul] at he
  simp only [C_mul',map_add,map_smul] at he
  rw [P,Q,map_add,map_add,smul_add,smul_add]
  exact he

theorem collision {L : V 432 →ₗ[𝔽] B} (hm : Mixed L) :
    ∃ f : 𝒫, Chain 6 f ∧ L (J (f^411)) = L (J (f^405)) := by
  obtain ⟨z,hz⟩ := (plane_bijective hm).2 (L (J (X^405)) - L (J (X^411)))
  rw [plane_apply] at hz
  obtain ⟨f,hf,he⟩ := attain_plane z.1 z.2
  refine ⟨f,hf,?_⟩
  rw [fixedA hf.tangent,he,map_add,hz,add_sub_cancel]

theorem obstruction :
    ¬ ∃ L : V 432 →ₗ[𝔽] B, Mixed L ∧
      ∀ f : 𝒫, Tangent f → L (J (f^411 - f^405)) ≠ 0 := by
  rintro ⟨L,hm,h⟩
  obtain ⟨f,hf,he⟩ := collision hm
  apply h _ hf.tangent
  rw [map_sub,map_sub,he,sub_self]

/-- Disjoint image sets for the two translated mixed orbits. -/
def DisjointReadings (L : V 432 →ₗ[𝔽] B) (s : 𝔽) :=
  ∀ f : 𝒫, Tangent f → ∀ a a' b b' : 𝔽, a ≠ 0 → a' ≠ 0 →
    L (a • J (f^405) + b • P f) ≠ L (a' • (J (f^405) - s • Q f) + b' • P f)

theorem necessary {s : 𝔽} (hs : s ≠ 0) {L : V 432 →ₗ[𝔽] B}
    (hd : DisjointReadings L s) : Mixed L := by
  intro f hf b d hd0 he
  have ha := div_ne_zero hd0 hs
  apply hd f hf (d/s) (d/s) b 0 ha ha
  rw [zero_smul,add_zero,smul_sub,smul_smul,div_mul_cancel₀ _ hs,map_add,map_sub]
  rw [map_add] at he
  rw [eq_neg_of_add_eq_zero_left he,sub_eq_add_neg]

theorem three_readings {s : 𝔽} (hs : s ≠ 0) :
    ¬ ∃ L : V 432 →ₗ[𝔽] B, DisjointReadings L s ∧
      ∀ f : 𝒫, Tangent f → L (J (f^411 - f^405)) ≠ 0 := by
  rintro ⟨L,hd,ht⟩
  exact obstruction ⟨L,necessary hs hd,ht⟩

end WittCarryAtlas.Binomial.Lift29

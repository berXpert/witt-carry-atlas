import WittCarryAtlas.Ternary.PackedRows

/-! # A finite simulation of every normalized word through an inclusive cutoff -/
open Polynomial

namespace WittCarryAtlas.Ternary.Rows
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {K L i j n R : ℕ}

variable {w : List 𝔽} {s : ℕ}

def modulus (L : ℕ) := 3 * scale L

private theorem sp (L : ℕ) : 0 < scale L := by unfold scale; positivity
private theorem mp (L : ℕ) : 0 < modulus L := Nat.mul_pos (by decide) (sp _)

def slot (K L s j i : ℕ) := digit (modulus L) s (i+(K+1)*j)

def encode (K L : ℕ) (f : ℕ → ℕ → ℤ) :=
  pack (modulus L) (fun k => (f (k/(K+1)) (k%(K+1)) % (modulus L : ℤ)).toNat) ((K+1)*L)

private theorem slot_encode (hj : j < L) (hi : i ≤ K) (f : ℕ → ℕ → ℤ) :
    (slot K L (encode K L f) j i : ℤ) = f j i % (modulus L : ℤ) := by
  have h : i+(K+1)*j < (K+1)*L := by
    have := Nat.mul_le_mul_left (K+1) hj
    rw [Nat.mul_succ] at this
    omega
  have hp : (0:ℤ) < modulus L := by exact_mod_cast mp L
  rw [slot,encode,digit_pack h,Nat.add_mul_div_left _ _ (by omega),Nat.div_eq_of_lt
    (by omega),zero_add,Nat.add_mul_mod_self_left,Nat.mod_eq_of_lt (by omega),
    Int.toNat_of_nonneg (Int.emod_nonneg _ hp.ne')]
  intro k _
  have := Int.emod_lt_of_pos (f (k/(K+1)) (k%(K+1))) hp
  omega

private def Rep (L : ℕ) (q : ℚ) (z : ℤ) := q - z / (scale L : ℚ) ∈ negligible 3

private theorem Rep.reduce {q : ℚ} {z : ℤ} (h : Rep L q z) :
    Rep L q (z % (modulus L : ℤ)) := by
  have hs : (scale L : ℚ) ≠ 0 := by exact_mod_cast (sp L).ne'
  have he := congrArg (Int.castRingHom ℚ) (Int.emod_add_mul_ediv z (modulus L : ℤ))
  simp only [map_add,map_mul,Int.coe_castRingHom] at he
  have e : (z : ℚ) / scale L - (↑(z % (modulus L : ℤ)) : ℚ) / scale L =
      3 * (↑(z / (modulus L : ℤ)) : ℚ) := by
    rw [← sub_div,div_eq_iff hs,sub_eq_iff_eq_add]
    rw [← he] -- clear the scale only in the resulting linear identity
    simp only [modulus]
    push_cast
    ring
  have t : (3 : ℚ) * (↑(z / (modulus L : ℤ)) : ℚ) ∈ negligible 3 :=
    ⟨1,by decide,z / (modulus L : ℤ),by norm_num⟩
  rw [← e] at t
  unfold Rep at *
  simpa only [sub_add_sub_cancel] using (negligible 3).add_mem h t

private theorem unscale {r a : ℕ} (hr : r < modulus L) (ha : a < 3)
    (h : Rep L a r) : r / scale L = a := by
  obtain ⟨d,hd,z,hz⟩ := h
  have hs : (scale L : ℚ) ≠ 0 := by exact_mod_cast (sp L).ne'
  push_cast at hz
  field_simp at hz
  have he : ((↑(scale L * a) : ℤ) - r) * d = (modulus L : ℤ) * z := by
    suffices ((↑(scale L * a) : ℚ) - r) * d = (modulus L : ℚ) * z by exact_mod_cast this
    unfold modulus
    push_cast
    linear_combination hz
  have hc : IsCoprime (modulus L : ℤ) (d : ℤ) := by
    rw [modulus,scale,← pow_succ']
    exact ((Nat.prime_three.coprime_iff_not_dvd.mpr hd).pow_left _).isCoprime
  have he' := Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr
    (Int.emod_eq_zero_of_dvd (hc.dvd_of_dvd_mul_right ⟨z,he⟩))
  have hlt : scale L * a < modulus L := by
    rw [modulus,mul_comm 3]
    exact Nat.mul_lt_mul_of_pos_left ha (sp L)
  rw [Int.emod_eq_of_lt (by omega) (by exact_mod_cast hlt),
    Int.emod_eq_of_lt (by omega) (by exact_mod_cast hr)] at he'
  rw [← show scale L * a = r by exact_mod_cast he',Nat.mul_div_cancel_left _ (sp L)]

def Sim (K L : ℕ) (w : List 𝔽) (s : ℕ) :=
  ∀ j < L, ∀ i ≤ K, Rep L ((wordGhost w j).coeff i) (slot K L s j i)

def head (K L s i : ℕ) := slot K L s 0 i / scale L

theorem Sim.head_eq (h : Sim K L w s) (hl : 0 < L) (hi : i ≤ K) :
    head K L s i = ((A w).coeff i).val := by
  apply unscale (Nat.mod_lt _ (mp L)) (ZMod.val_lt _)
  have ht := (wordGhost_zero w K).symm i hi
  simp [rational,coeff_zeroLift] at ht
  unfold Rep
  simpa using (negligible 3).add_mem ht (h _ hl i hi)

theorem discard (hk : K < H L) (hj : L ≤ j) (w : List 𝔽) :
    AgreeThrough 3 K (wordGhost w j) 0 := by
  have ht := (strictMono_nat_of_lt_succ H_step).monotone
    (hj.trans (Nat.le_add_left j (activeRun w).length))
  have hb := (wordGhost_at w j).below ((hk.trans_le ht).trans_le
    (Nat.le_mul_of_pos_left _ (closedWeight_pos w)))
  intro i hi
  obtain ⟨z,hz,he⟩ := hb i hi
  rw [coeff_zero,sub_zero]
  rw [coeff_zero] at he
  simpa using (negligible 3).add_mem hz ((negligible_int z).mpr he)


def delta (K L j b : ℕ) (u : ℕ → ℕ) (i : ℕ) : ℤ :=
  (scaledF K L (j+1) b u i : ℤ) - scaledF K L j b u i

def initial (K L : ℕ) :=
  let x := fun i : ℕ => if i = 1 then 1 else 0
  encode K L fun j i => delta K L j 0 x i - delta K L j 1 x i

def step (K L s b : ℕ) :=
  encode K L fun j i =>
    (if j+1 < L then (slot K L s (j+1) i : ℤ) else 0) -
      delta K L j b (head K L s) i

private theorem delta_eq {u : ℕ → ℕ} {p : ℤ[X]} {b : ℕ}
    (hu : Window K u p) (hb : b < 3) (hj : j < L) (hi : i ≤ K) :
    (delta K L j b u i : ℚ) / scale L =
      ((scalarD j b).comp (rational p)).coeff i := by
  rw [scalarD_comp,coeff_sub,delta,Int.cast_sub,sub_div,Int.cast_natCast,Int.cast_natCast,
    scaledF_eq hu hb hj hi,scaledF_eq hu hb hj.le hi]

theorem initial_sim (K L : ℕ) : Sim K L [] (initial K L) := by
  intro j hj i hi
  rw [initial,slot_encode hj hi]
  apply Rep.reduce
  have hx : Window K (fun i => if i = 1 then 1 else 0) X := by
    refine ⟨by simp,fun i _ => ?_⟩
    simp [coeff_X]
    split <;> simp_all [eq_comm]
  unfold Rep
  rw [Int.cast_sub,sub_div,delta_eq hx (by decide : 0 < 3) hj hi,
    delta_eq hx (by decide : 1 < 3) hj hi,wordGhost_empty,coeff_sub]
  simp [rational]

theorem Sim.step (hs : Sim K L w s) (hl : 0 < L) (hk : K < H L) (b : 𝔽) :
    Sim K L (w++[b]) (Rows.step K L s b.val) := by
  have hw : Window K (head K L s) (zeroLift (A w)) := by
    refine ⟨?_,fun i hi => ?_⟩
    · rw [coeff_zeroLift,A_below_W w 0 (W_pos w)]; simp
    rw [hs.head_eq hl hi,coeff_zeroLift]
    exact ⟨ZMod.val_lt _,rfl⟩
  intro j hj i hi
  rw [Rows.step,slot_encode hj hi]
  apply Rep.reduce
  have hbase : reducePoly 3 (C (digitLift b)) = reducePoly 3 (C (b.val : ℤ)) := by
    simp only [reducePoly,coe_mapRingHom,Polynomial.map_C,Int.coe_castRingHom,cast_digitLift,
      Int.cast_natCast,ZMod.natCast_zmod_val]
  have hc : AgreeThrough 3 K ((scalarD j (digitLift b)).comp (rational (zeroLift (A w))))
      ((scalarD j b.val).comp (rational (zeroLift (A w)))) := by
    rw [scalarD_comp,scalarD_comp]
    exact ((carryF_congr hbase rfl _).sub (carryF_congr hbase rfl _)).agree _
  have ht := ((wordGhost_append w b j K).trans
    ((AgreeThrough.refl 3 K _).sub hc)) i hi
  rw [coeff_sub] at ht
  have hr : Rep L ((wordGhost w (j+1)).coeff i)
      (if j+1 < L then (slot K L s (j+1) i : ℤ) else 0) := by
    split
    · exact hs _ (by assumption) _ hi
    · simpa [Rep] using discard hk (j := j+1) (by omega) w i hi
  unfold Rep at *
  rw [Int.cast_sub,sub_div,delta_eq hw b.val_lt hj hi]
  convert (negligible 3).add_mem ht hr using 1
  ring

def firstIndex (f : ℕ → Bool) : ℕ → ℕ
  | 0 => 0
  | n+1 => if f 0 then 0 else firstIndex (fun i => f (i+1)) n + 1

private theorem first_eq {f : ℕ → Bool} {d : ℕ} (h : ∀ i < n,
    (i < d → f i = false) ∧ (i = d → f i = true)) : firstIndex f n = min d n := by
  induction n generalizing f d with
  | zero => simp [firstIndex]
  | succ n ih =>
    cases d with
    | zero => simp [firstIndex,(h 0 (by omega)).2 rfl]
    | succ d =>
      rw [firstIndex,if_neg (by simp [(h 0 (by omega)).1 (by omega)])]
      rw [ih (d := d) (fun i hi => ⟨fun hlt => (h _ (by omega)).1 (by omega),
        fun he => (h _ (by omega)).2 (by omega)⟩)]
      omega

def labels (K L s z : ℕ) :=
  (firstIndex (fun i => head K L s i != 0) (K+1),
   firstIndex (fun i => head K L z i != head K L s i) (K+1))

theorem Sim.labels {z : ℕ} (hs : Sim K L w s) (hz : Sim K L (w++[0]) z) (hl : 0 < L) :
    Rows.labels K L s z = cappedPair K w := by
  apply Prod.ext <;> apply first_eq <;> intro i hi
  · rw [hs.head_eq hl (by omega)]
    have hf := depth_first w
    constructor
    · intro h; simp [le_order_iff.mp hf.1 _ h]
    · rintro rfl; simp [hf.2.2]
  · rw [hs.head_eq hl (by omega),hz.head_eq hl (by omega),
      show A (w++[0]) = A w + B w from U_append_zero w,coeff_add]
    have hf := second_first w
    constructor
    · intro h; simp [le_order_iff.mp hf.1 _ h]
    · intro h
      rw [h,hf.2.1]
      simp only [bne_iff_ne]
      intro he
      have hcast := congrArg (Nat.cast : ℕ → 𝔽) he
      exact hf.2.2 (by simpa only [ZMod.natCast_zmod_val,add_eq_left] using hcast)


set_option maxHeartbeats 2000000 in
/-- At degree twelve the parent has invisible A and visible B.
The zero child has visible A. -/
theorem return_from_overflow :
    let go := step 12 5
    let s := go (go (go (go (initial 12 5) 1) 0) 2) 2
    let z := go s 0
    labels 12 5 s z = (13,12) ∧ labels 12 5 z (go z 0) = (12,13) := by
  decide +kernel

end WittCarryAtlas.Ternary.Rows

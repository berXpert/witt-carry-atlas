import WittCarryAtlas.Binomial.Inner18

/-! # Auxiliary noncube bound at the delayed response

We work off the multiples of three, through 14579 inclusive.
The scalar costs at 9 and 27 need not be discarded on the full jet.
-/
noncomputable section
open Polynomial WittVector
namespace WittCarryAtlas.Binomial.Aux18
open Witt Ternary Response18 List18 Last18 Inner18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i j k n : ℕ} {b x β : 𝔽} {p : 𝒫} {f g : ℚ[X]}

def Off (f : ℚ[X]) := ∀ i ≤ 14579, ¬3 ∣ i → f.coeff i ∈ negligible 3

theorem Off.via (hg : Off g) (h : AgreeThrough 3 14579 f g) : Off f := by
  intro i hi hd
  simpa only [sub_add_cancel] using (negligible 3).add_mem (h i hi) (hg i hi hd)

theorem Off.sub (hf : Off f) (hg : Off g) : Off (f-g) := by
  intro i hi hd
  rw [coeff_sub]
  exact (negligible 3).sub_mem (hf i hi hd) (hg i hi hd)

private theorem neg (hf : Off f) : Off (-f) := by
  intro i hi hd
  rw [coeff_neg]
  exact (negligible 3).neg_mem (hf i hi hd)

private theorem expanded (f : ℚ[X]) : Off (expand ℚ 3 f) := by
  intro i _ hd
  rw [coeff_expand (by decide : 0 < 3),if_neg hd]
  exact (negligible 3).zero_mem

/-- Replace an integral cube by a tripled polynomial before applying
a divided Frobenius power. This handles a nonintegral scalar cost. -/
theorem divided (u : ℤ[X]) (j : ℕ) : Off (scaled 3 j ((u^3)^(3^j))) := by
  have he : reducePoly 3 (u^3) = reducePoly 3 (expand ℤ 3 u) := by
    rw [map_pow,reducePoly,coe_mapRingHom,map_expand,expand_cube]
  apply Off.via _ ((scaled_pow_congr he j).agree 14579)
  intro i _ hd
  rw [← map_pow,scaled,show rational (expand ℤ 3 (u^(3^j))) =
    expand ℚ 3 (rational (u^(3^j))) from map_expand,coeff_C_mul,
    coeff_expand (by decide : 0 < 3),if_neg hd,mul_zero]
  exact (negligible 3).zero_mem

/-- The expanded lower scalar row remains invisible after substitution. -/
private theorem lower (a : ℤ) (j : ℕ) (u : ℤ[X]) :
    Off ((expand ℚ 3 (scalarD j a)).comp (rational u)) := by
  have he : reducePoly 3 (u^3) = reducePoly 3 (expand ℤ 3 u) := by
    rw [map_pow,reducePoly,coe_mapRingHom,map_expand,expand_cube]
  have ht := ((carryF_congr (b := C a) rfl he (j+1)).sub
    (carryF_congr (b := C a) rfl he j)).agree 14579
  rw [← scalarD_comp,← scalarD_comp,map_pow,
    show rational (expand ℤ 3 u) = expand ℚ 3 (rational u) from map_expand,
    expand_eq_comp_X_pow,← comp_assoc] at ht
  rw [expand_eq_comp_X_pow,comp_assoc,pow_comp,X_comp]
  exact (expanded ((scalarD j a).comp (rational u))).via (by
    rw [expand_eq_comp_X_pow]; exact ht)

private theorem edge (hw : Off (wordGhost w (j+3)))
    (hd : Off ((triplingDelta j (digitLift b)).comp (rational (zeroLift (A w))))) :
    Off (wordGhost (w++[b]) (j+2)) := by
  rw [triplingDelta,sub_comp] at hd
  have ht := lower (digitLift b) j (zeroLift (A w))
  have hu := hd.sub (neg ht)
  rw [sub_neg_eq_add,sub_add_cancel] at hu
  exact (hw.sub hu).via (wordGhost_append w b (j+2) 14579)

private theorem two : (2:𝔽) ≠ 0 := by decide

theorem last_edge (hb : b ≠ 0) (hw : Off (wordGhost w 3)) (ha : Van (A w) 1458) :
    Off (wordGhost (w++[b]) 2) := by
  apply edge (j:=0) hw
  have hc : AgreeThrough 3 9 (triplingDelta 0 (digitLift b))
      (C (-1/3)*X^9) := tripling_zero (digitLift_sign hb) 0
  apply Off.via _ (hc.comp_zeroLift ha (by decide))
  rw [mul_comp,C_comp,pow_comp,X_comp]
  have hh := neg (divided (zeroLift (A w)) 1)
  rw [scaled,map_pow,map_pow,← pow_mul,← neg_mul,← map_neg] at hh
  convert hh using 1
  norm_num

private theorem scalar_two (hb : b ≠ 0) :
    AgreeThrough 3 29 (triplingDelta 2 (digitLift b)) (C (-1)*X^27) := by
  intro i hi
  by_cases he : i ≤ 27
  · exact tripling_two (digitLift_sign hb) 0 i he
  rw [coeff_C_mul_X_pow,if_neg (by omega),sub_zero]
  exact tripling_off (digitLift_sign hb) (by omega) (by norm_num; omega)

theorem third_edge (hb : b ≠ 0) (hw : Off (wordGhost w 5)) (ha : Van (A w) 486) :
    Off (wordGhost (w++[b]) 4) := by
  apply edge (j:=2) hw
  apply Off.via _ ((scalar_two hb).comp_zeroLift ha (by decide))
  rw [mul_comp,C_comp,pow_comp,X_comp,map_neg,map_one,neg_one_mul]
  have hh := neg (divided ((zeroLift (A w))^9) 0)
  rw [scaled,map_pow,map_pow,map_pow] at hh
  simpa only [pow_zero,pow_one,inv_one,map_one,one_mul,← pow_mul] using hh

theorem middle_edge (hb : b ≠ 0) (hw : Off (wordGhost w 4)) (ha : Van (A w) 972) :
    Off (wordGhost (w++[b]) 3) := by
  have ht := lift_tripling (b:=b) (j:=1) (N:=14579) ha
    (by rw [cutoff,if_neg hb]; decide)
  exact (hw.sub ((expanded _).via ht)).via (wordGhost_append w b 3 14579)

private theorem dep (h : Van (A w) i) : i ≤ depth w :=
  ENat.coe_le_coe.mp (le_trans h (d_eq_natTrailingDegree _).le)

private theorem rowstep (hb : b ≠ 0) (hd : k ≤ depth w)
    (ht : 14579 < triplingLimit j*k) (hr : rowAgree w (j+1) 14579) :
    rowAgree (w++[b]) j 14579 :=
  hr.shift (by rw [cutoff,if_neg hb]; exact ht.trans_le (Nat.mul_le_mul_left _ hd))

private theorem base_rows (z : ℕ) : rowAgree (seed z 2 1 1 1 1) 9 14579 := by
  let w := gap [] z
  have h0 : depth w = 1 := (stateC.initial.persist z).1.trans initial_depth
  have ho := (stateC.initial.persist z).2.opening two
  have h1 : depth (w++[2]) = 2 := ho.1.trans (by rw [show depth (gap [] z) = 1 from h0])
  have hr : stateR (w++[2]) := after_unit w two
  have ht : tied (w++[2]) := ho.2.1
  have he : trigger (w++[2]) = 2 := ho.2.2
  have h2 := (depth_decline ht one_ne_zero (by rw [he]; decide)).1
  unfold tied at ht
  have hv := (hr.reset one_ne_zero (by omega)).1
  have h3 := unit_depth_ge (w:=w++[2]++[1]) one_ne_zero
  have hu := ((hr.unit one_ne_zero).reset one_ne_zero (by omega)).1
  have h4 := unit_depth_ge (w:=w++[2]++[1]++[1]) one_ne_zero
  have hx : seed z 2 1 1 1 1 = w++[2]++[1]++[1]++[1]++[1] := by
    simp [seed,w,gap_eq]
  rw [hx]
  apply rowstep one_ne_zero (k:=12) (by omega) (by decide)
  apply rowstep one_ne_zero (k:=6) (by omega) (by decide)
  apply rowstep one_ne_zero (k:=4) (by omega) (by decide)
  apply rowstep one_ne_zero h1.ge (by decide)
  apply rowstep two h0.ge (by decide)
  exact (high w 5 14 (by decide)).mono (by decide)

private theorem pair_rows {a : 𝔽} (h : Start w k x β) (ha : a ≠ 0) (hb : b ≠ 0)
    (h1 : 14579 < triplingLimit j*(12*k)) (h2 : 14579 < triplingLimit (j+1)*(6*k))
    (hr : rowAgree w (j+2) 14579) : rowAgree (w++[a]++[b]) j 14579 :=
  rowstep hb (dep (h.first_low ha)) h1 (rowstep ha (dep h.low.1) h2 hr)

theorem prior_off (z : ℕ) : Off (wordGhost (prior z++[2]) 2) := by
  let u := seed z 2 1 1 1 1
  let v := u++[2]++[1]
  let t := v++[2]++[2]
  let s := t++[1]++[1]
  have h0 : Start u 3 (-2) (2-1-1) := Seeds18.five_units z two one_ne_zero
    one_ne_zero one_ne_zero one_ne_zero
  have h1 := h0.next two one_ne_zero
  have h2 := h1.next two two
  have h3 := h2.next one_ne_zero one_ne_zero
  have r1 : rowAgree v 7 14579 :=
    pair_rows h0 two one_ne_zero (by decide) (by decide) (base_rows z)
  have r2 : rowAgree t 5 14579 :=
    pair_rows h1 two two (by decide) (by decide) r1
  have r3 : rowAgree s 3 14579 :=
    pair_rows h2 one_ne_zero one_ne_zero (by decide) (by decide) r2
  apply last_edge two _ (prior_start z).low.1
  rw [show prior z = s++[2]++[1] by simp [s,t,v,u,prior,run]]
  exact middle_edge one_ne_zero
    (third_edge two ((expanded _).via r3) h3.low.1) (h3.first_low two)

private theorem rational_low (hp : Van p n) :
    (n : ℕ∞) ≤ (rational (zeroLift p)).trailingDegree := by
  apply le_order_iff.mpr
  intro i hi
  simp [rational,coeff_zeroLift,le_order_iff.mp hp i hi]

private theorem ninth {u : ℤ[X]} (hu : Van (reducePoly 3 u) 2916) :
    Off (scaled 3 2 (u^(3^2))) := by
  apply Off.via _ ((scaled_pow_congr (reduce_zeroLift _).symm 2).agree 14579)
  intro i hi _
  rw [scaled,map_pow,coeff_C_mul,le_order_iff.mp (order_pow_ge (rational_low hu) _) i
    (by norm_num; omega),mul_zero]
  exact (negligible 3).zero_mem

/-- The divided cube is insensitive to the tail once two leading
orders plus the tail order reach 14580. -/
theorem cube_tail {u : ℤ[X]} (hp : Van p 1458)
    (hu : Van (reducePoly 3 u-p^3) 5832) :
    Off (scaled 3 1 (u^(3^1))) := by
  let t := zeroLift p ^ 3
  let r := zeroLift (reducePoly 3 u-p^3)
  have he : reducePoly 3 u = reducePoly 3 (t+r) := by
    simp [r,t,reduce_zeroLift]
  apply Off.via _ ((scaled_pow_congr he 1).agree 14579)
  apply (divided (zeroLift p) 1).via
  have ht : (4374:ℕ∞) ≤ (rational t).trailingDegree := by
    rw [show rational t = rational (zeroLift p)^3 by rw [← map_pow]]
    exact order_pow_ge (rational_low hp) 3
  have hr := rational_low hu
  have hs : (4374:ℕ∞) ≤ (rational (t+r)).trailingDegree := by
    rw [map_add]
    exact order_add_ge ht (le_trans (by norm_num : (4374:ℕ∞) ≤ ↑(5832:ℕ)) hr)
  have hv : (8748:ℕ∞) ≤ ((rational (t+r))^2 + rational (t+r)*rational t +
      (rational t)^2).trailingDegree :=
    order_add_ge (order_add_ge (order_pow_ge hs 2) (order_mul_ge hs ht)) (order_pow_ge ht 2)
  have hh : (14580:ℕ∞) ≤ (rational ((t+r)^3)-rational (t^3)).trailingDegree := by
    rw [map_pow,map_pow]
    convert order_mul_ge hr hv using 2
    rw [map_add]
    change (rational t + rational r)^3 - rational t^3 = _
    change _ = rational r * _
    ring
  intro i hi
  have hx := le_order_iff.mp (show ((14580:ℕ):ℕ∞) ≤ _ from hh) i (by omega)
  rw [coeff_sub,sub_eq_zero] at hx
  change (scaled 3 1 ((t+r)^3)).coeff i - (scaled 3 1 (t^3)).coeff i ∈ _
  rw [scaled,scaled,coeff_C_mul,coeff_C_mul,hx,sub_self]
  exact (negligible 3).zero_mem

private def lift (w : List 𝔽) := row (integralSuffix 3 (w.map digitLift))

private theorem lift_coeff (w : List 𝔽) (j : ℕ) :
    reducePoly 3 ((lift w).coeff j) = (differenceRow w).coeff j := by
  rw [← WittVector.map_coeff,lift,reduce_row,List.map_map,
    show (Int.castRingHom 𝔽) ∘ digitLift = id from funext cast_digitLift,List.map_id]

theorem extract (hw : Off (wordGhost w 2)) (ha : Van (A w) 2916)
    (hp : Van p 1458) (hb : Van (B w-p^3) 5832) :
    ∀ i ≤ 14579, ¬3 ∣ i → (auxC w).coeff i = 0 := by
  have h0 := ninth (u:=(lift w).coeff 0) (by rw [lift_coeff,(differenceRow_head w).1]; exact ha)
  have h1 := cube_tail (u:=(lift w).coeff 1) hp
    (by rw [lift_coeff,(differenceRow_head w).2]; exact hb)
  have hg : Off (normalized (((lift w).shift 1).shift 1) 0) := by
    rw [normalized_shift,normalized_shift,shift_coeff,Nat.add_zero]
    exact (hw.sub h0).sub h1
  rw [normalized_zero,shift_coeff,shift_coeff,Nat.add_zero] at hg
  intro i hi hd
  have hz := hg i hi hd
  rw [auxC,← lift_coeff]
  simp only [rational,coe_mapRingHom,coeff_map,Int.coe_castRingHom,negligible_int] at hz
  simpa only [reducePoly,coe_mapRingHom,coeff_map,Int.coe_castRingHom] using hz

theorem auxiliary (z : ℕ) :
    ∀ i ≤ 14579, ¬3 ∣ i → (auxC (prior z++[2])).coeff i = 0 := by
  have h := prior_start z
  apply extract (prior_off z) (h.first_low two) h.low.1
  apply ((h.z two).cut (show 5832 ≤ 36*243 by decide)).trans
  convert (((h.low.1.pow 4).left (C (2:𝔽))).cut
    (show 5832 ≤ 4*(6*243) by decide)).add
      ((h.low.1.pow 5).cut (show 5832 ≤ 5*(6*243) by decide)) using 1
  ring

theorem unprefixed (hf : First (A (prior 0++[2])) 3889 (-1)) :
    Read (innerQ 1 1 (A (stem 0)^2) (B (stem 0))) 22846 1 ∧
    Read (terminal 0 1) 101578 (-1) :=
  no_zero hf (fun i _ hi hd => auxiliary 0 i (by omega) hd)

theorem prefixed (hf : First (A (prior 1++[2])) 3807 (-1))
    (hv : Read (A (prior 1++[2])) 3889 (-1)) :
    Read (innerQ 1 1 (A (stem 1)^2) (B (stem 1))) 22600 1 ∧
    Read (terminal 1 1) 101332 (-1) :=
  one_zero hf hv (fun i _ hi hd => auxiliary 1 i (by omega) hd)

end WittCarryAtlas.Binomial.Aux18

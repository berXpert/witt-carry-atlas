import WittCarryAtlas.Binomial.Scaled18

/-! # Transfer from a directed initial tie below weight 27

U and V represent the normalized intermediate responses X/g^36
and -Y/g^39. All inputs below are finite polynomial windows.
-/

noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Transfer18
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {g e u v : 𝒫} {D h : ℕ}

def H (g e : 𝒫) := e^3+g^7+g^5*e

/-- The second approximation is multiplied by g to clear the denominator. -/
structure Windows (g e u v : 𝒫) (D : ℕ) : Prop where
  depth : HasOrder g (6*D)
  u_low : X^(18*D) ∣ u-1
  v_low : X^(6*D) ∣ v-1
  left : X^(27*D) ∣ u-(1-g^3+g^4+g^2*e)
  right : X^(15*D) ∣ g*v-(g-g^2-e)

private theorem cube (f : 𝒫) : expand 𝔽 3 f = f^3 := by
  rw [← map_frobenius_expand 3]
  ext i
  rw [coeff_map, frobenius_def]
  exact (show ∀ a : 𝔽, a = a^3 by decide) _

private theorem cube_sub (a b : 𝒫) : (a-b)^3 = a^3-b^3 := by
  rw [← cube, map_sub, cube, cube]

private theorem cube_add (a b : 𝒫) : (a+b)^3 = a^3+b^3 := by
  rw [← cube, map_add, cube, cube]

private theorem linear {a : 𝒫} {m n : ℕ} (ha : X^m ∣ a-1)
    (hp : (a-1)^(n+1) = a^(n+1)-1) (hn : 2 ≤ n+1) :
    X^(2*m) ∣ a^n+a-2 := by
  have hd : X^(2*m) ∣ (a-1)^(n+1) := by
    rw [Nat.mul_comm, pow_mul]
    exact (pow_dvd_pow_of_dvd ha 2).trans (pow_dvd_pow _ hn)
  rw [hp] at hd
  have hq : X^m ∣ a^n-1 := by
    simpa only [one_pow] using ha.trans (sub_dvd_pow_sub_pow a (1:𝒫) n)
  rw [show a^n+a-2 = (a^(n+1)-1)-(a-1)*(a^n-1) by ring]
  apply dvd_sub hd
  rw [two_mul, pow_add]
  exact mul_dvd_mul ha hq

private theorem gdiv (hw : Windows g e u v D) : X^(6*D) ∣ g :=
  X_pow_dvd_iff.mpr (hasOrder_iff.mp hw.depth).1

theorem Windows.left_power (hw : Windows g e u v D) :
    X^(27*D) ∣ u^26-(1+g^3-g^4-g^2*e) := by
  have hp : (u-1)^(26+1) = u^(26+1)-1 := by
    rw [show 26+1 = (3*3)*3 by decide, pow_mul, pow_mul, pow_mul, pow_mul,
      cube_sub, one_pow, cube_sub, one_pow, cube_sub, one_pow]
  have ha := linear hw.u_low hp (by decide)
  rw [show u^26-(1+g^3-g^4-g^2*e) = (u^26+u-2)-(u-(1-g^3+g^4+g^2*e)) by ring]
  exact dvd_sub ((pow_dvd_pow _ (by omega : 27*D ≤ 2*(18*D))).trans ha) hw.left

theorem Windows.right_power (hw : Windows g e u v D) :
    X^(45*D) ∣ g^3*v^24-(g^3+g^6+e^3) := by
  have hp : (v-1)^(8+1) = v^(8+1)-1 := by
    rw [show 8+1 = 3*3 by decide, pow_mul, pow_mul, cube_sub, one_pow, cube_sub, one_pow]
  have hb := linear hw.v_low hp (by decide)
  have hd : X^(15*D) ∣ g*v^8-(g+g^2+e) := by
    rw [show g*v^8-(g+g^2+e) = g*(v^8+v-2)-(g*v-(g-g^2-e)) by ring]
    apply dvd_sub _ hw.right
    have he := mul_dvd_mul (gdiv hw) hb
    rw [← pow_add] at he
    exact (pow_dvd_pow _ (by omega : 15*D ≤ 6*D+2*(6*D))).trans he
  have ht := pow_dvd_pow_of_dvd hd 3
  rw [← pow_mul, show 15*D*3 = 45*D by omega, cube_sub, cube_add, cube_add,
    mul_pow, ← pow_mul, ← pow_mul] at ht
  exact ht

/-- The transfer retains every coefficient strictly below 45D. -/
theorem Windows.transfer (hw : Windows g e u v D) :
    X^(45*D) ∣ g^3*(u^26-v^24)+H g e := by
  have ha := mul_dvd_mul (pow_dvd_pow_of_dvd (gdiv hw) 3) hw.left_power
  rw [← pow_mul, ← pow_add, show 6*D*3 + 27*D = 45*D by omega] at ha
  rw [show g^3*(u^26-v^24)+H g e =
    g^3*(u^26-(1+g^3-g^4-g^2*e))-(g^3*v^24-(g^3+g^6+e^3)) by unfold H; ring]
  exact dvd_sub ha hw.right_power

/-- Both sides use strict lower windows. This also handles zero polynomials. -/
theorem Windows.shift (hw : Windows g e u v D) (hh : h ≤ 27*D) :
    (h : ℕ∞) ≤ (u^26-v^24).trailingDegree ↔
      (↑(18*D+h) : ℕ∞) ≤ (H g e).trailingDegree := by
  have hg : (g^3).trailingDegree = ↑(18*D) := by
    rw [pow_succ, pow_two, trailingDegree_mul, trailingDegree_mul, hw.depth,
      ← ENat.coe_add, ← ENat.coe_add, show 6*D+6*D+6*D = 18*D by omega]
  have hd := (pow_dvd_pow (X:𝒫) (by omega : 18*D+h ≤ 45*D)).trans hw.transfer
  have he : X^(18*D+h) ∣ g^3*(u^26-v^24) ↔ X^(18*D+h) ∣ H g e :=
    ⟨fun t => by simpa using dvd_sub hd t, fun t => by simpa using dvd_sub hd t⟩
  rw [X_pow_dvd_iff, X_pow_dvd_iff, ← le_order_iff, ← le_order_iff,
    trailingDegree_mul, hg, ENat.coe_add,
    ENat.add_le_add_iff_left (ENat.coe_ne_top _)] at he
  exact he

private theorem exact_cut {a : 𝒫} {m : ℕ} :
    HasOrder a m ↔ (m : ℕ∞) ≤ a.trailingDegree ∧ ¬ (↑(m+1) : ℕ∞) ≤ a.trailingDegree := by
  rw [hasOrder_iff, le_order_iff, le_order_iff]
  constructor
  · exact fun h => ⟨h.1, fun hn => h.2 (hn m (by omega))⟩
  · rintro ⟨hl,hh⟩
    refine ⟨hl, fun hm => hh ?_⟩
    intro i hi
    rcases show i=m ∨ i<m by omega with rfl | h
    · exact hm
    · exact hl i h

/-- Every exact excess below 27D is decided by the initial tie.
Equality at the cutoff is outside the verified range. -/
theorem Windows.exact_iff (hw : Windows g e u v D) (hh : h < 27*D) :
    HasOrder (u^26-v^24) h ↔ HasOrder (H g e) (18*D+h) := by
  rw [exact_cut, exact_cut, hw.shift hh.le, hw.shift (Nat.succ_le_of_lt hh), Nat.add_assoc]

/-- At the first surviving index the shift also determines the sign. -/
theorem Windows.coefficient (hw : Windows g e u v D) (hh : h < 27*D)
    (ho : HasOrder (u^26-v^24) h) :
    (H g e).coeff (18*D+h) = -(g.coeff (6*D) * (u^26-v^24).coeff h) := by
  have hg : HasOrder (g^3) (18*D) := by
    rw [pow_succ, show 18*D = 2*(6*D)+6*D by omega]
    exact hw.depth.sq.mul hw.depth
  have ht := X_pow_dvd_iff.mp hw.transfer (18*D+h) (by omega)
  rw [coeff_add, hg.coeff_mul ho, ← cube, show 18*D = 3*(6*D) by omega,
    coeff_expand_mul' (by decide : 0 < 3), add_comm] at ht
  rw [show 18*D = 3*(6*D) by omega]
  exact eq_neg_of_add_eq_zero_left ht

/-- The former target is equivalent to silence through 44D inclusive. -/
theorem Windows.initial_test (hw : Windows g e u v D) (hD : 0 < D)
    {J : ℕ} (hj : HasOrder (u^26-v^24) J) :
    26*D < J ↔ ∀ i ≤ 44*D, (H g e).coeff i = 0 := by
  have ht := hw.shift (show 26*D+1 ≤ 27*D by omega)
  rw [hj, ENat.coe_le_coe, le_order_iff, show 18*D+(26*D+1) = 44*D+1 by omega] at ht
  simpa only [Nat.lt_succ_iff, Nat.succ_le_iff] using ht

/-- The current target is still inside the 27D transfer window.
The division is a floor, so fractional thresholds are retained exactly. -/
theorem Windows.scaled_iff (hw : Windows g e u v D) (hD : 0 < D)
    {J d : ℕ} (hj : HasOrder (u^26-v^24) J) (hd : d = 1134*D) :
    5103*J > 121*d ↔ ∀ i ≤ 18*D+242*D/9, (H g e).coeff i = 0 := by
  have ht := hw.shift (show 242*D/9+1 ≤ 27*D by omega)
  rw [hj, ENat.coe_le_coe, le_order_iff, ← Nat.add_assoc] at ht
  simp only [Nat.lt_succ_iff] at ht
  rw [← ht]
  omega

/-- At D=9 the tie calculation needs the coefficient at degree 402. -/
theorem Windows.nine (hw : Windows g e u v 9) :
    HasOrder (u^26-v^24) 240 ↔ HasOrder (H g e) 402 :=
  hw.exact_iff (h := 240) (by decide)

/-- At D=27 the stronger observation is three degrees below the cutoff. -/
theorem Windows.twenty_seven (hw : Windows g e u v 27) :
    HasOrder (u^26-v^24) 726 ↔ HasOrder (H g e) 1212 :=
  hw.exact_iff (h := 726) (by decide)

end WittCarryAtlas.Binomial.Transfer18

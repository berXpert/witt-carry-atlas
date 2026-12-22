import WittCarryAtlas.Binomial.Iterate
import WittCarryAtlas.Examples.ScalePairs

/-! # The first linear terms on the seed 10220011

We extend the double-zero argument by one degree using the shift from 1022.
All finite data come from the earlier witnesses.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {i c : 𝔽} {a b n h : ℕ}

open Examples
local notation "v" => ([1,0,2,2] : List 𝔽)
local notation "z" => (twoZeros v)
local notation "seed" => ([1,0,2,2,0,0,1,1] : List 𝔽)

private theorem linear_mul (x y : 𝒫) :
    (x*y).coeff 1 = x.coeff 0*y.coeff 1+x.coeff 1*y.coeff 0 := by
  rw [coeff_mul,show Finset.antidiagonal (1 : ℕ) = {(0,1),(1,0)} by decide]
  simp

private theorem cube_off (x : 𝒫) (hn : ¬ 3 ∣ n) : (x^3).coeff n = 0 := by
  rw [← expand_cube,coeff_expand (by decide : 0 < 3),if_neg hn]

private theorem get_d {u : List 𝔽} (hd : d u = n) : depth u = n := by
  rw [d_eq_natTrailingDegree,ENat.coe_inj] at hd
  exact hd

private theorem get_e {u : List 𝔽} (he : e u = n) : secondDepth u = n := by
  rw [e_eq_natTrailingDegree,ENat.coe_inj] at he
  exact he

private theorem stem :
    Safe (v++[0]) ∧ depth v = 13 ∧ secondDepth v = 12 ∧
    depth (v++[0]) = 12 ∧ secondDepth (v++[0]) = 37 ∧ (A (v++[0])).coeff 13 = -1 := by
  obtain ⟨hd,he,ha,_⟩ := witness_1022
  obtain ⟨hx,hy,_⟩ := witness_10220
  have hd := get_d (n := 13) hd
  have he := get_e (n := 12) he
  have hx := get_d (n := 12) hx
  have hy := get_e (n := 37) hy
  have hs : Safe (v++[0]) := safe_below72 (hy.trans_lt (by decide))
  refine ⟨hs,hd,he,hx,hy,?_⟩
  let u : List 𝔽 := [1,0,2]
  have hs' : Safe u := (show Safe (u++[2]) from hs.prefix).prefix
  have hu : unitEnd u := ⟨[1,0],2,by decide,rfl⟩
  obtain ⟨hp,hq,_⟩ := witness_102
  have hd' : depth u = 4 := get_d hp
  have he' : secondDepth u = 8 := get_e hq
  have := hu.scales.1
  have hb : Van (B v - A u^3) 14 :=
    hs'.unit_cube hu (show (2 : 𝔽) ≠ 0 by decide) (by omega) (by omega) (by omega)
  rw [show A (v++[0]) = A v+B v from U_append_zero _,coeff_add,ha,
      hb.eq 13 (by decide),cube_off _ (by decide),add_zero]

private theorem double_windows {u : List 𝔽} (hs : Safe (u++[0])) (hd : depth u = 13)
    (he : secondDepth u = 12) (hx : depth (u++[0]) = 12) (hy : secondDepth (u++[0]) = 37) :
    Van (A (twoZeros u++[1,1]) - A (twoZeros u)^2*A u^3) 65 ∧
    Van (B (twoZeros u++[1,1]) - C (-1)*A (twoZeros u)^6) 74 := by
  have hp := hs.prefix.Q_lower
  have hc := hs.prefix.shift_aux (n := 40) (by omega) (by omega) (by omega) (by omega)
  have ha := (depth_first (u++[0])).1
  have hb := (second_first (u++[0])).1
  have hm := hs.double_depth.trans hx
  have hk : Van (K (twoZeros u) + A u^3) 41 := by
    have ht := (ha.mul hb).mul (ha.add (hb.cut (by omega)))
    have hv := (hc.sub (ht.cut (by omega))).sub ((hb.pow 3).cut (by omega))
    rw [K,twoZeros,B_append_zero,show A (u++[0]++[0]) = A (u++[0])+B (u++[0]) from
      U_append_zero _,add_pow_char]
    have eq : A (u++[0])^3 = A u^3+B u^3 := by
      rw [show A (u++[0]) = A u+B u from U_append_zero _,add_pow_char]
    rw [eq]
    convert hv using 1
    ring
  have ht := (depth_first (twoZeros u)).1
  have hj : Van (B (twoZeros u)) 36 := by
    have hv := ((hk.cut (by decide : 36 ≤ _)).sub (((depth_first u).1.pow 3).cut
      (by omega))).add ((ht.pow 3).cut (by omega))
    simpa only [K,add_sub_cancel_right,sub_add_cancel] using hv
  have hj' : 36 ≤ secondDepth (twoZeros u) :=
    ENat.coe_le_coe.mp (le_trans hj (e_eq_natTrailingDegree _).le)
  have h₀ : 3*depth (twoZeros u) ≤ secondDepth (twoZeros u) := by omega
  have hz := hs.double_aux hx
  constructor
  · refine ((repeat_window one_ne_zero h₀).cut (by omega)).trans ?_
    convert (hz.cut (by decide : 65 ≤ _)).sub (((ht.pow 2).mul hk).cut (by omega)) using 1
    ring
  · exact (repeat_B hs.zero_again h₀ (hz.cut (by omega)) one_ne_zero).cut (by omega)

private theorem product_next {x y : 𝒫} (hx : First x 12 1) (hx' : x.coeff 13 = -1)
    (hy : First y 13 (-1)) : (x^2*y^3).coeff 64 = -1 := by
  obtain ⟨f,hf,hf₀⟩ := hx.factor17
  obtain ⟨g,hg,hg₀⟩ := hy.factor17
  rw [hf,show 13 = 1+12 by rfl,coeff_X_pow_mul] at hx'
  rw [hf,hg,mul_pow,mul_pow,mul_mul_mul_comm,← pow_mul,← pow_mul,← pow_add,
    show 64 = 1+(12*2+13*3) by rfl,coeff_X_pow_mul,linear_mul,cube_off _ (by decide),
    mul_zero,zero_add,coeff_zero_eq_eval_zero,eval_pow,← coeff_zero_eq_eval_zero,
    pow_two,linear_mul,hf₀,hg₀,hx']
  decide


theorem seed_data :
    Band seed ∧ depth seed = 63 ∧ secondDepth seed = 72 ∧
      lowSign seed = -1 ∧ secondSign seed = -1 := by
  obtain ⟨hd,he,hx,hy⟩ := witness_10220011
  have hs : Safe seed := (stem.1.zero_again.unit one_ne_zero).unit one_ne_zero
  exact ⟨⟨hs,⟨z++[1],1,one_ne_zero,rfl⟩,by omega,by omega⟩,hd,he,hx,hy⟩

private theorem abs_linear : (A seed).coeff 64 = -1 ∧ (B seed).coeff 73 = 0 := by
  obtain ⟨hs,hd,he,hx,hy,hq⟩ := stem
  obtain ⟨ha,hb⟩ := double_windows hs hd he hx hy
  have ht : Van (A z-A (v++[0])) 37 := by
    rw [twoZeros,A,U_append_zero,add_sub_cancel_left,← hy]
    exact (second_first _).1
  have hf : First (A (v++[0])) 12 1 :=
    ⟨by rw [← hx]; exact (depth_first _).1,witness_10220.2.2.1,one_ne_zero⟩
  have hg : First (A v) 13 (-1) :=
    ⟨by rw [← hd]; exact (depth_first _).1,witness_1022.2.2.1,by decide⟩
  constructor
  · exact (ha.eq 64 (by decide)).trans
      (product_next (hf.congr ht (by decide)) ((ht.eq 13 (by decide)).trans hq) hg)
  · refine (hb.eq 73 (by decide)).trans ?_
    rw [coeff_C_mul,show 6 = 2*3 by rfl,pow_mul,cube_off _ (by decide),mul_zero]

private theorem next_unit {x : 𝒫} {α : 𝔽} (hx : First x n α) :
    x.coeff (n+1) = α*(unitPart x n α).coeff 1 := by
  conv_lhs =>
    rw [(normalize hx).1,mul_assoc,coeff_C_mul,add_comm,coeff_X_pow_mul]

theorem seed_linear : (unitA seed).coeff 1 = 1 ∧ (unitB seed).coeff 1 = 0 := by
  obtain ⟨_,hd,he,hx,hy⟩ := seed_data
  have ha : (A seed).coeff (depth seed+1) = lowSign seed*(unitA seed).coeff 1 :=
    next_unit (depth_first _)
  have hb : (B seed).coeff (secondDepth seed+1) = secondSign seed*(unitB seed).coeff 1 :=
    next_unit (second_first _)
  rw [hd,hx,show 63+1 = 64 by rfl,abs_linear.1] at ha
  rw [he,hy,show 72+1 = 73 by rfl,abs_linear.2] at hb
  exact ⟨by simpa using ha.symm,by simpa using hb.symm⟩

private theorem linear_power {x : 𝒫} (hx : x.coeff 0 = 1) (k : ℕ) :
    (x^k).coeff 1 = k*x.coeff 1 := by
  induction k with
  | zero => simp [coeff_one]
  | succ k ih =>
    rw [pow_succ,linear_mul,coeff_zero_eq_eval_zero,eval_pow,← coeff_zero_eq_eval_zero,
      hx,one_pow,ih,Nat.cast_succ]
    ring

theorem seed_excess : wordExcess seed 8 7 = 1 := by
  have hx : (unitA seed).coeff 0 = 1 := (normalize (depth_first _)).2
  have hy : (unitB seed).coeff 0 = 1 := (normalize (second_first _)).2
  change HasOrder (unitB seed^7 - unitA seed^8) 1
  apply hasOrder_iff.mpr
  constructor
  · intro j hj
    rw [show j = 0 by omega,coeff_sub,coeff_zero_eq_eval_zero,coeff_zero_eq_eval_zero,
      eval_pow,eval_pow,← coeff_zero_eq_eval_zero,← coeff_zero_eq_eval_zero,hx,hy,
      one_pow,one_pow,sub_self]
  · rw [coeff_sub,linear_power hy,linear_power hx,seed_linear.1,seed_linear.2]
    decide

end WittCarryAtlas.Binomial

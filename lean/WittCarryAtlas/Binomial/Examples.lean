import WittCarryAtlas.Binomial.Precision
import WittCarryAtlas.Certificates.Orders
import WittCarryAtlas.Ternary.TrapRuns

/-! # Exact identity and equal signed pairs with different excesses

The untrusted tables come from tools/ghost_table.py with inclusive cutoffs
8 (empty), 14 (121), 15 (122). All arithmetic is rechecked below.
-/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Binomial
open Witt Ternary Certificates
local notation "𝔽" => ZMod 3
set_option maxHeartbeats 1600000

private def table : Table :=
  [[[1, 1, 0, 0, 0, 0, 0, 0, 0],
    [1, 3, 3, 1, 0, 0, 0, 0, 0],
    [1, 9, 36, 84, 126, 126, 84, 36, 9]],
   [[0, -1, -1, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, -1, -3, -3, -1, 0, 0]],
   [[0, -1, -4, -9, -13, -13, -9, -4, -1]]]

private theorem table_ok : check [] table 2 8 = true := by
  decide +kernel

private def table121 : Table :=
  [[[1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 3, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 9, 36, 84, 126, 126, 84, 36, 9, 1, 0, 0, 0, 0, 0],
    [1, 27, 351, 2925, 17550, 80730, 296010, 888030, 2220075, 4686825, 8436285, 13037895, 17383860, 20058300, 20058300],
    [1, 81, 3240, 85320, 1663740, 25621596, 324540216, 3477216600, 32164253550, 260887834350, 1878392407320, 12124169174520, 70724320184700, 375382930211100, 1823288518168200],
    [1, 243, 29403, 2362041, 141722460, 6774333588, 268715232324, 9097930008684, 268388935256178, 7007933309466870, 163985639441524758, 3473513999079569874, 67154603982205017564, 1193285655376104542868, 19603978624036003204260]],
   [[1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, -3, 0, 5, 0, -3, -1, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, -9, 27, -12, -90, 126, 126, -288, -117, 365, 117, -288, -126, 126, 90],
    [1, -27, 324, -2223, 9126, -19305, -5265, 150930, -345735, -58305, 1695330, -2381535, -3040830, 11386035, -2263545],
    [1, -81, 3159, -78840, 1411020, -19222596, 206329356, -1779536304, 12437288370, -70232658210, 314140898214, -1050764278824, 2150340249096, 791686839600, -26884695889800]],
   [[-1, 0, -4, -11, -14, -13, -9, -4, -1, 0, 0, 0, 0, 0, 0],
    [-1, 0, -12, -33, -90, -303, -790, -1776, -3789, -7433, -12849, -19227, -24818, -27699, -26829],
    [-1, 0, -36, -99, -702, -3285, -13845, -59220, -230625, -850884, -3011868, -10137852, -32608782, -100620828, -297933156],
    [-1, 0, -108, -297, -5994, -31239, -269226, -1689120, -10899981, -66158469, -382655637, -2140886943, -11518152048, -59949084663, -302378370489]],
   [[1, 0, -12, -96, -610, -2903, -10714, -32266, -80949, -171149, -308185, -476444, -635560, -733681, -733967],
    [1, 0, -36, -288, -1398, -1797, 37698, 422106, 2721693, 12250797, 33029592, -40690752, -1253621536, -10294070049, -61866346245],
    [1, 0, -108, -864, -306, 56817, 617238, 2950470, -5402637, -222332805, -2048879997, -10110542220, -4999656360, 426015394623, 4640723168553]],
   [[0, 0, -36, -864, -20334, -314637, -4017502, -43068312, -397958351, -3224824358, -23200767722, -149666322703, -872718145700, -4630915048030, -22489079489266],
    [0, 0, 0, 0, 0, 0, -46656, -3359232, -159680160, -5663093616, -164531540304, -4075486961040, -88492928162868, -1715825586492972, -30116396188373058]],
   [[0, 0, -144, -8640, -600384, -27645756, -1108414336, -37417217130, -1104580531100, -28836449804516, -674786815003268, -14292923621770645, -276326922911071944, -4910068670129765530, -80664770526208961044]]]

private theorem table121_ok : check [1, -1, 1] table121 5 14 = true := by
  decide +kernel

private def table122 : Table :=
  [[[1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 3, 3, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, 9, 36, 84, 126, 126, 84, 36, 9, 1, 0, 0, 0, 0, 0, 0],
    [1, 27, 351, 2925, 17550, 80730, 296010, 888030, 2220075, 4686825, 8436285, 13037895, 17383860, 20058300, 20058300, 17383860],
    [1, 81, 3240, 85320, 1663740, 25621596, 324540216, 3477216600, 32164253550, 260887834350, 1878392407320, 12124169174520, 70724320184700, 375382930211100, 1823288518168200, 8144022047817960],
    [1, 243, 29403, 2362041, 141722460, 6774333588, 268715232324, 9097930008684, 268388935256178, 7007933309466870, 163985639441524758, 3473513999079569874, 67154603982205017564, 1193285655376104542868, 19603978624036003204260, 299287406993616315585036]],
   [[1, -1, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, -3, 0, 5, 0, -3, -1, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [1, -9, 27, -12, -90, 126, 126, -288, -117, 365, 117, -288, -126, 126, 90, -12],
    [1, -27, 324, -2223, 9126, -19305, -5265, 150930, -345735, -58305, 1695330, -2381535, -3040830, 11386035, -2263545, -29160090],
    [1, -81, 3159, -78840, 1411020, -19222596, 206329356, -1779536304, 12437288370, -70232658210, 314140898214, -1050764278824, 2150340249096, 791686839600, -26884695889800, 112220885701080]],
   [[-1, 0, -4, -11, -14, -13, -9, -4, -1, 0, 0, 0, 0, 0, 0, 0],
    [-1, 0, -12, -33, -90, -303, -790, -1776, -3789, -7433, -12849, -19227, -24818, -27699, -26829, -22606],
    [-1, 0, -36, -99, -702, -3285, -13845, -59220, -230625, -850884, -3011868, -10137852, -32608782, -100620828, -297933156, -847380570],
    [-1, 0, -108, -297, -5994, -31239, -269226, -1689120, -10899981, -66158469, -382655637, -2140886943, -11518152048, -59949084663, -302378370489, -1480160799468]],
   [[-1, 0, -12, -96, -610, -2903, -10714, -32266, -80949, -171149, -308185, -476444, -635560, -733681, -733967, -636310],
    [-1, 0, -36, -288, -2262, -15621, -105438, -698646, -4397979, -25987995, -144788430, -768009480, -3900467656, -18938832237, -87378810705, -380374713467],
    [-1, 0, -108, -864, -10674, -109071, -1100394, -10498554, -96064173, -848413413, -7251790149, -60096952044, -483704268168, -3788129410641, -28911211885287, -215294306827434]],
   [[0, 0, -36, -864, -20046, -310029, -3969790, -42694728, -395585127, -3212078094, -23141495048, -149423883127, -871835863660, -4628033460634, -22480575334446, -100416595267271],
    [0, 0, 0, 0, 0, 0, -46656, -3359232, -158560416, -5591430000, -161585120592, -3985141909392, -86238936056628, -1668056428018476, -29232303225987330, -468975480835874661]],
   [[0, 0, -144, -8640, -599232, -27627324, -1108223488, -37415722794, -1104570830844, -28836404127876, -674787219042044, -14292948182742325, -276327621052372712, -4910084124944278666, -80665061495870305860, -1231479071975570104135]]]

private theorem table122_ok : check [1, -1, -1] table122 5 15 = true := by
  decide +kernel

/-- At the empty word the certificate covers both full degrees. -/
theorem empty_identity : B ([] : List 𝔽) = -(A ([] : List 𝔽))^4 := by
  have ha := square_prefix (square_prefix (A_coeff table_ok))
  have hb := B_coeff table_ok
  ext k
  rw [coeff_neg]
  by_cases hk : k ≤ 8
  · have he : ∀ i : Fin 9, ((entry table 2 0 i - entry table 1 0 i : ℤ) : 𝔽) =
        -((conv (conv (entry table 1 0) (entry table 1 0))
          (conv (entry table 1 0) (entry table 1 0)) i : ℤ) : 𝔽) := by decide +kernel
    rw [show 4 = 2*2 by rfl, pow_mul]
    exact (hb k hk).trans ((he ⟨k, Nat.lt_succ_of_le hk⟩).trans (congrArg Neg.neg (ha k hk).symm))
  · rw [coeff_eq_zero_of_natDegree_lt, coeff_eq_zero_of_natDegree_lt, neg_zero]
    · rw [natDegree_pow, (A_top _).1]
      exact Nat.lt_of_not_ge hk
    · rw [(B_top _).1]
      exact Nat.lt_of_not_ge hk

private theorem signed_prefix {w : List ℤ} {t : Table} {n : ℕ}
    (h : check w t (w.length + 2) n = true) :
    ∀ k ≤ n, (B (word w) + A (word w)^2).coeff k =
      ((entry t (w.length+2) 0 k - entry t (w.length+1) 0 k +
        conv (entry t (w.length+1) 0) (entry t (w.length+1) 0) k : ℤ) : 𝔽) := by
  intro k hk
  rw [coeff_add, B_coeff h k hk, square_prefix (A_coeff h) k hk, Int.cast_add]

theorem witness_121 :
    First (A ([1,2,1] : List 𝔽)) 6 (-1) ∧ First (B [1,2,1]) 12 (-1) ∧
      First (B [1,2,1] + A [1,2,1]^2) 14 1 := by
  have ha := first_of_prefix (A_coeff table121_ok) 6 (-1) (by decide) (by decide)
    (by decide +kernel) (by decide +kernel)
  have hb := first_of_prefix (B_coeff table121_ok) 12 (-1) (by decide) (by decide)
    (by decide +kernel) (by decide +kernel)
  have hc := first_of_prefix (signed_prefix table121_ok) 14 1 le_rfl one_ne_zero
    (by decide +kernel) (by decide +kernel)
  exact ⟨⟨ha.1.ge, ha.2, by decide⟩, ⟨hb.1.ge, hb.2, by decide⟩,
    ⟨hc.1.ge, hc.2, one_ne_zero⟩⟩

theorem witness_122 :
    First (A ([1,2,2] : List 𝔽)) 6 (-1) ∧ First (B [1,2,2]) 12 (-1) ∧
      First (B [1,2,2] + A [1,2,2]^2) 15 1 := by
  have ha := first_of_prefix (A_coeff table122_ok) 6 (-1) (by decide) (by decide)
    (by decide +kernel) (by decide +kernel)
  have hb := first_of_prefix (B_coeff table122_ok) 12 (-1) (by decide) (by decide)
    (by decide +kernel) (by decide +kernel)
  have hc := first_of_prefix (signed_prefix table122_ok) 15 1 le_rfl one_ne_zero
    (by decide +kernel) (by decide +kernel)
  exact ⟨⟨ha.1.ge, ha.2, by decide⟩, ⟨hb.1.ge, hb.2, by decide⟩,
    ⟨hc.1.ge, hc.2, one_ne_zero⟩⟩

/-- The normalized excess is independent of the choice of matching sign. -/
def wordExcess (w : List 𝔽) (a b : ℕ) : ℕ∞ :=
  excess (unitPart (A w) (depth w) (lowSign w))
    (unitPart (B w) (secondDepth w) (secondSign w)) a b

theorem word_order {w : List 𝔽} {a b : ℕ} {s : 𝔽}
    (ht : b * secondDepth w = a * depth w)
    (hs : s * lowSign w ^ a = secondSign w ^ b) :
    (residual (A w) (B w) a b s).trailingDegree =
      ↑(a * depth w) + wordExcess w a b :=
  order_normalized (depth_first w) (second_first w) ht hs

private theorem read_excess {w : List 𝔽} {j : ℕ}
    (ha : First (A w) 6 (-1)) (hb : First (B w) 12 (-1))
    (hc : First (B w + A w^2) (12+j) 1) : wordExcess w 2 1 = j := by
  obtain ⟨hd,hα⟩ := ha.depth_sign
  obtain ⟨he,hβ⟩ := hb.second_sign
  have h := word_order (w := w) (a := 2) (b := 1) (s := -1)
    (by rw [hd,he]) (by rw [hα,hβ]; decide)
  rw [residual, pow_one, map_neg, map_one, neg_mul, one_mul, sub_neg_eq_add,
    hc.order, hd, ENat.coe_add] at h
  exact ENat.add_right_injective_of_ne_top (ENat.coe_ne_top 12) h.symm

theorem different_excess :
    wordExcess [1,2,1] 2 1 = 2 ∧ wordExcess [1,2,2] 2 1 = 3 :=
  ⟨read_excess witness_121.1 witness_121.2.1 witness_121.2.2,
   read_excess witness_122.1 witness_122.2.1 witness_122.2.2⟩

end WittCarryAtlas.Binomial

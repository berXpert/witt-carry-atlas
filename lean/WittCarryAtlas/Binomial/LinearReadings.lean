import Mathlib.Algebra.Module.LinearMap.Basic
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.ZMod.Basic

/-! # KJ6: fixed ternary readings with supplied keys -/
namespace WittCarryAtlas.Binomial.LinearReadings

abbrev Trit := ZMod 3
abbrev Pack (r : ℕ) := Fin r → Trit

variable {Row Key Answer V : Type*} [AddCommGroup V] [Module Trit V]
variable (key : Row → Key) (label : Row → Answer) (feature : Row → V)
variable {r : ℕ}

/-- The same linear map is applied across keys. Only the decoder sees the key. -/
def Decodes (L : V →ₗ[Trit] Pack r) : Prop :=
  ∃ D : Key → Pack r → Answer, ∀ x, D (key x) (L (feature x)) = label x

def Forbidden (d : V) : Prop :=
  ∃ x y, key x = key y ∧ label x ≠ label y ∧ feature x - feature y = d

/-- A row pair obstructs precisely the maps killing its feature difference. -/
theorem kernel [Nonempty Answer] (L : V →ₗ[Trit] Pack r) :
    Decodes key label feature L ↔ ∀ d, Forbidden key label feature d → L d ≠ 0 := by
  constructor
  · rintro ⟨D, hD⟩ _ ⟨x, y, hk, ha, rfl⟩ hz
    rw [map_sub, sub_eq_zero] at hz
    exact ha (by rw [← hD x, ← hD y, hk, hz])
  · intro h
    classical
    let matchRow (k : Key) (p : Pack r) (x : Row) := key x = k ∧ L (feature x) = p
    refine ⟨fun k p => if hw : ∃ x, matchRow k p x then label hw.choose
      else Classical.choice ‹Nonempty Answer›, ?_⟩
    intro x
    have hw : ∃ y, matchRow (key x) (L (feature x)) y := ⟨x, rfl, rfl⟩
    dsimp only
    rw [dif_pos hw]
    by_contra hn
    exact h _ ⟨hw.choose, x, hw.choose_spec.1, hn, rfl⟩
      (by rw [map_sub, hw.choose_spec.2, sub_self])

/-- The vertices can be synthetic. Each pair may use a different key. -/
def Clique {ι : Type*} (p : ι → V) : Prop :=
  ∀ i j, i ≠ j → Forbidden key label feature (p i - p j)

variable {key label feature} {ι : Type*} {p : ι → V} {L : V →ₗ[Trit] Pack r}

theorem injective [Nonempty Answer] (hc : Clique key label feature p)
    (hL : Decodes key label feature L) : Function.Injective (fun i => L (p i)) := by
  intro i j he
  by_contra hn
  exact (kernel key label feature L).mp hL _ (hc i j hn)
    (by rw [map_sub, sub_eq_zero]; exact he)

theorem capacity [Nonempty Answer] [Fintype ι] (hc : Clique key label feature p)
    (hL : Decodes key label feature L) : Fintype.card ι ≤ 3^r := by
  have h := Fintype.card_le_of_injective _ (injective hc hL)
  simpa [Pack, Trit, Fintype.card_fun, ZMod.card] using h


theorem clique28 [Nonempty Answer] {points : Fin 28 → V}
    (hc : Clique key label feature points)
    (hL : Decodes key label feature L) : 4 ≤ r := by
  have h := capacity hc hL
  rw [Fintype.card_fin] at h
  by_contra! hr
  have := Nat.pow_le_pow_right (by decide : 0 < 3) (show r ≤ 3 by omega)
  omega

/-- Each projective line of a five-coordinate slice hits a forbidden direction. -/
def Blocks (key : Row → Key) (label : Row → Answer) (feature : Row → V)
    (embed : Pack 5 →ₗ[Trit] V) : Prop :=
  ∀ x y : Pack 5, x ≠ 0 → y ≠ 0 → x ≠ y → x ≠ -y →
    Forbidden key label feature (embed x) ∨ Forbidden key label feature (embed y) ∨
    Forbidden key label feature (embed (x+y)) ∨ Forbidden key label feature (embed (x-y))

/-- A single extra coordinate separates the residual kernel. -/
theorem extra [Nonempty Answer] {embed : Pack 5 →ₗ[Trit] V}
    (hb : Blocks key label feature embed) (hL : Decodes key label feature L) :
    ∃ j : Fin 5, Function.Injective (fun x : Pack 5 => (L (embed x), x j)) := by
  by_cases h : ∃ y, y ≠ 0 ∧ L (embed y) = 0
  · obtain ⟨y, hy, hky⟩ := h
    obtain ⟨j, hj⟩ : ∃ j, y j ≠ 0 := by
      by_contra! h
      exact hy (funext h)
    refine ⟨j, ?_⟩
    intro a b he
    obtain ⟨ha, hc⟩ := Prod.mk.inj he
    by_contra hn
    have hx : a-b ≠ 0 := sub_ne_zero.mpr hn
    have hkx : L (embed (a-b)) = 0 := by rw [map_sub, map_sub, ha, sub_self]
    have hz : (a-b) j = 0 := sub_eq_zero.mpr hc
    have hd : a-b ≠ y := by
      intro h
      exact hj (h ▸ hz)
    have ho : a-b ≠ -y := by
      intro h
      rw [h, Pi.neg_apply, neg_eq_zero] at hz
      exact hj hz
    have ok := (kernel key label feature L).mp hL
    rcases hb _ _ hx hy hd ho with h|h|h|h
    · exact ok _ h hkx
    · exact ok _ h hky
    · exact ok _ h (by rw [map_add, map_add, hkx, hky, add_zero])
    · exact ok _ h (by rw [map_sub, map_sub, hkx, hky, sub_zero])
  · refine ⟨0, ?_⟩
    intro a b he
    have ha := (Prod.mk.inj he).1
    by_contra hn
    exact h ⟨a-b, sub_ne_zero.mpr hn, by rw [map_sub, map_sub, ha, sub_self]⟩

theorem line_bound [Nonempty Answer] {embed : Pack 5 →ₗ[Trit] V}
    (hb : Blocks key label feature embed) (hL : Decodes key label feature L) : 4 ≤ r := by
  obtain ⟨j, hj⟩ := extra hb hL
  have hc := Fintype.card_le_of_injective _ hj
  simp only [Pack, Trit, Fintype.card_prod, Fintype.card_fun, Fintype.card_fin, ZMod.card] at hc
  by_contra! hr
  have := Nat.pow_le_pow_right (by decide : 0 < 3) (show r ≤ 3 by omega)
  omega

end WittCarryAtlas.Binomial.LinearReadings

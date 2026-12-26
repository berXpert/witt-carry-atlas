import WittCarryAtlas.Descent16.Series

/-! Conditional leading coefficient and the two possible repetitions. -/
namespace WittCarryAtlas.Descent16

variable {a f x j u : Series} {m : Nat} {b : F}

structure Stem (a f : Series) (m : Nat) : Prop where
  pos : 0 < m
  first : Order a m
  second : Order f (2*m)

/-- Residual equalities only through the indicated precisions. -/
def Approx (g r : Series) (d : Nat) := ∀ i ≤ d, g i = r i

theorem Head.transfer {g r : Series} {d : Nat} {c : F} (h : Head r d c)
    (e : Approx g r d) : Head g d c :=
  ⟨fun i hi => (e i (by omega)).trans (h.1 i hi),(e d (by omega)).trans h.2⟩

theorem Order.head {g : Series} {d : Nat} (h : Order g d) : Head g d (g d) :=
  ⟨h.1,rfl⟩

structure Window (a f x j u : Series) (m : Nat) : Prop where
  zero : x = plus a f
  defect : Approx (sub (cube x) j) (mul (mul a f) x) (4*m)
  shifted : Approx u (cube f) (6*m)

def response (x j u : Series) (b : F) :=
  sub (plus u (mul (sq x) (sub (cube x) j))) (scale b (sq j))

theorem delayed (h : Stem a f m) {d : Nat} (hd : Order (sub f (scale b (sq a))) d) :
    2*m ≤ d ∧ (2*m < d ↔ b = f (2*m)) := by
  have e := (h.second.head.sub (h.first.head.sq.scale b)).compare hd
  have he : ∀ x y c : F, x ≠ 0 → (y - c*(x*x) = 0 ↔ c = y) := by decide
  rwa [he _ _ _ h.first.2] at e

theorem leading (h : Stem a f m) (w : Window a f x j u m) (b : F) :
    Head (response x j u b) (6*m) (-(f (2*m))-b) := by
  have hp := h.pos
  have hx : Head x m (a m) := by
    rw [w.zero]
    exact h.first.head.perturb (fun i hi => h.second.1 i (by omega))
  have ha := (h.first.head.mul h.second.head).mul hx
  rw [show m+2*m+m = 4*m by omega] at ha
  have he := ha.transfer w.defect
  have hj : Head j (3*m) (a m) := by
    apply hx.cube.transfer
    intro i hi
    have hh := he.1 i (by omega)
    exact (show ∀ r s : F, r-s = 0 → s = r by decide) _ _ hh
  have hu := h.second.head.cube
  rw [show 3*(2*m) = 6*m by omega] at hu
  have ht := hx.sq.mul he
  rw [show 2*m+4*m = 6*m by omega] at ht
  have hj2 := hj.sq.scale b
  rw [show 2*(3*m) = 6*m by omega] at hj2
  have e := ((hu.transfer w.shifted).plus ht).sub hj2
  have field : ∀ r s c : F, r ≠ 0 →
      s + r*r*(r*s*r) - c*(r*r) = -s-c := by decide
  rw [field _ _ _ h.first.2] at e
  exact e

theorem repeated (h : Stem a f m) (w : Window a f x j u m)
    {A : Series} {d : Nat} (ha : Approx A (response x j u b) (6*m))
    (hd : Order A d) :
    6*m ≤ d ∧ (6*m < d ↔ b = -(f (2*m))) := by
  have e := ((leading h w b).transfer ha).compare hd
  rw [(show ∀ r s : F, -r-s = 0 ↔ s = -r by decide) _ _] at e
  exact e

theorem unique_sign (h : Stem a f m) (w : Window a f x j u m)
    {A : F → Series} {d e : F → Nat}
    (ha : ∀ c, c ≠ 0 → Approx (A c) (response x j u c) (6*m))
    (hd : ∀ c, c ≠ 0 → Order (A c) (d c))
    (hb : ∀ c, c ≠ 0 → e c = 6*m) :
    e (-(f (2*m))) < d (-(f (2*m))) ∧ d (f (2*m)) = e (f (2*m)) ∧
      ∀ c, c ≠ 0 → (e c < d c ↔ c = -(f (2*m))) := by
  have run (c : F) (hc : c ≠ 0) : e c ≤ d c ∧ (e c < d c ↔ c = -(f (2*m))) := by
    rw [hb c hc]
    exact repeated h w (ha c hc) (hd c hc)
  have hf := h.second.2
  obtain ⟨hn,ne⟩ := (show ∀ c : F, c ≠ 0 → -c ≠ 0 ∧ c ≠ -c by decide) _ hf
  refine ⟨(run _ hn).2.mpr rfl,?_,fun c hc => (run c hc).2⟩
  exact Nat.le_antisymm (Nat.le_of_not_lt (fun e => ne ((run _ hf).2.mp e))) (run _ hf).1

end WittCarryAtlas.Descent16

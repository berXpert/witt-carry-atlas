import Std

/-! Exact single-word decoding for arbitrary observation fibers. -/
namespace WittCarryAtlas.Fiber16

variable {W O P A B : Type}

/-- Existence of one decoder on the entire observation type. -/
def Recovers (obs : W → O) (label : W → A) : Prop :=
  ∃ decode : O → A, ∀ w, decode (obs w) = label w

def Refines (fine : W → P) (coarse : W → O) : Prop :=
  ∀ x y, fine x = fine y → coarse x = coarse y

theorem fibers [Inhabited A] {obs : W → O} {label : W → A} :
    Recovers obs label ↔ Refines obs label := by
  constructor
  · rintro ⟨d,h⟩ x y e
    exact (h x).symm.trans ((congrArg d e).trans (h y))
  · intro h
    classical
    refine ⟨fun o => if t : ∃ w, obs w = o then label t.choose else default,?_⟩
    intro w
    have t : ∃ u, obs u = obs w := ⟨w,rfl⟩
    simp only [dif_pos t]
    exact h _ _ t.choose_spec

theorem collision {obs : W → O} {label : W → A} {x y : W}
    (h : obs x = obs y) (e : label x ≠ label y) : ¬Recovers obs label := by
  rintro ⟨d,hd⟩
  exact e ((hd x).symm.trans ((congrArg d h).trans (hd y)))

theorem Recovers.mono [Inhabited A] {fine : W → P} {coarse : W → O} {label : W → A}
    (h : Recovers coarse label) (refineObs : Refines fine coarse) : Recovers fine label :=
  fibers.mpr fun x y e => fibers.mp h x y (refineObs x y e)

theorem Recovers.map {obs : W → O} {label : W → A}
    (h : Recovers obs label) (f : A → B) : Recovers obs (f ∘ label) := by
  obtain ⟨d,hd⟩ := h
  exact ⟨f ∘ d,fun w => congrArg f (hd w)⟩

/-- Precision N retains the entries indexed by 0 through N-1. -/
def trunc (stream : W → Nat → O) (N : Nat) (w : W) : Fin N → O :=
  fun i => stream w i.val

theorem nested {m n : Nat} (stream : W → Nat → O) (h : m ≤ n) :
    Refines (trunc stream n) (trunc stream m) := by
  intro x y e
  funext i
  exact congrFun e ⟨i.val,Nat.lt_of_lt_of_le i.isLt h⟩

theorem sharp [Inhabited A] {stream : W → Nat → O} {label : W → A}
    {n : Nat} (good : Refines (trunc stream (n+1)) label)
    {x y : W} (same : trunc stream n x = trunc stream n y) (bad : label x ≠ label y)
    (k : Nat) : Recovers (trunc stream k) label ↔ n < k := by
  constructor
  · intro h
    apply Nat.lt_of_not_le
    intro hk
    exact collision same bad (h.mono (nested stream hk))
  · intro h
    exact (fibers.mpr good).mono (nested stream h)

end WittCarryAtlas.Fiber16

import WittCarryAtlas.Ternary.FirstException

/-! # Relational coverage at an inclusive cutoff and the first-order test -/
noncomputable section
open Polynomial

namespace WittCarryAtlas.Ternary
open Witt
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial (ZMod 3)
variable {w : List 𝔽} {a b c u v : 𝔽} {s n h : ℕ}

abbrev cappedPair (K : ℕ) (w : List 𝔽) :=
  (min (depth w) (K+1), min (secondDepth w) (K+1))

theorem overflow_iff (K r : ℕ) : min r (K+1) = K+1 ↔ K < r := by omega

theorem exact_of_capped {K r : ℕ} (h : min r (K+1) ≤ K) : min r (K+1) = r := by omega

/-- The vertices are 0 through size-1 with root 0. No injectivity, minimality
or reachability of unused vertices is required. -/
def Covers (K size : ℕ) (label : ℕ → ℕ × ℕ) (next : ℕ → ℕ → ℕ) :=
  ∃ R : List 𝔽 → ℕ → Prop, R [] 0 ∧
    (∀ w i, R w i → i < size ∧ label i = cappedPair K w) ∧
    ∀ w i, R w i → ∀ b : 𝔽, R (w++[b]) (next i b.val)

variable {K size : ℕ} {label : ℕ → ℕ × ℕ} {next : ℕ → ℕ → ℕ}

/-- A vertex may represent an arbitrary collection of machine states. -/
theorem simulation_covers {α : Type} (sim : List 𝔽 → α → Prop) (rep : α → ℕ → Prop)
    (step : α → ℕ → α) (read : α → ℕ × ℕ)
    (root : ∃ s, sim [] s ∧ rep s 0)
    (update : ∀ w s, sim w s → ∀ b : 𝔽, sim (w++[b]) (step s b.val))
    (output : ∀ w s, sim w s → read s = cappedPair K w)
    (vertices : ∀ s i, rep s i → i < size ∧ label i = read s)
    (edges : ∀ s i, rep s i → ∀ b < 3, rep (step s b) (next i b)) :
    Covers K size label next := by
  refine ⟨fun w i => ∃ s, sim w s ∧ rep s i,root,?_,?_⟩
  · rintro w i ⟨s,hs,hi⟩
    exact ⟨(vertices s i hi).1,(vertices s i hi).2.trans (output w s hs)⟩
  · rintro w i ⟨s,hs,hi⟩ b
    exact ⟨_,update w s hs b,edges s i hi _ b.val_lt⟩

private theorem reachable {R : List 𝔽 → ℕ → Prop} (h₀ : R [] 0)
    (hs : ∀ w i, R w i → ∀ b : 𝔽, R (w++[b]) (next i b.val))
    (w : List 𝔽) : ∃ i, R w i := by
  induction w using List.reverseRec with
  | nil => exact ⟨_,h₀⟩
  | append_singleton w b ih =>
    obtain ⟨i,hi⟩ := ih
    exact ⟨_,hs _ _ hi b⟩

theorem Covers.word (hc : Covers K size label next) (w : List 𝔽) :
    ∃ i < size, label i = cappedPair K w := by
  obtain ⟨R,h₀,hl,hs⟩ := hc
  obtain ⟨i,hi⟩ := reachable h₀ hs w
  exact ⟨i,hl w i hi⟩

/-- All eligible even source labels are tested. An overflow after the
zero cannot certify the strict comparison. -/
def edgePass (K bound p d t : ℕ) : Bool :=
  if 0 < p ∧ p < bound ∧ p % 2 = 0 ∧ d = min (3*p) (K+1)
  then decide (t ≤ K ∧ 2*t < 9*p)
  else true

def Screens (K size bound : ℕ) (label : ℕ → ℕ × ℕ) (next : ℕ → ℕ → ℕ) :=
  ∀ i < size, ∀ b : ℕ, 0 < b → b < 3 →
    edgePass K bound (label i).1 (label (next i b)).1 (label (next (next i b) 0)).1 = true

variable {bound : ℕ}

theorem Covers.lower (hc : Covers K size label next) (ht : Screens K size bound label next)
    (hb : 2 ∣ bound) (hk : bound-2 ≤ K) (hf : firstExceptional w) :
    3*bound ≤ depth w := by
  obtain ⟨p,b,rfl,_,_,_,hx,hp,hd,_,hz⟩ := hf.shape
  by_contra! hn
  have hk' : depth p ≤ K := by omega
  have hpos := depth_pos p
  obtain ⟨R,h₀,hl,hs⟩ := hc
  obtain ⟨i,hi⟩ := reachable h₀ hs p
  have hv := hs p i hi b
  have hu := hs _ _ hv 0
  rw [ZMod.val_zero] at hu
  have h := ht i (hl _ _ hi).1 b.val (Nat.pos_of_ne_zero (by
    simpa using hx.1)) b.val_lt
  rw [(hl _ _ hi).2,(hl _ _ hv).2,(hl _ _ hu).2] at h
  dsimp only [cappedPair,edgePass] at h
  rw [if_pos (by omega),decide_eq_true_eq] at h
  omega

theorem Covers.six (hc : Covers K size label next) (ht : Screens K size bound label next)
    (hb : 2 ∣ bound) (hk : bound-2 ≤ K)
    (hl : secondDepth w < 2*depth w) (he : secondDepth w ≤ 9*bound) :
    6 ∣ secondDepth w :=
  six_through (h := 3*bound) (fun _ hf => hc.lower ht hb hk hf) hl (by omega)

end WittCarryAtlas.Ternary

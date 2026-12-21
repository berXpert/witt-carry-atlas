import WittCarryAtlas.Ratios.Reachability

/-! # Local descent budgets

Within G n x describes a successful backward path of at most n moves.
A switch costs one move, just like an affine inverse. Endpoints and
rewriting the same rational with a different denominator cost nothing.
-/
namespace WittCarryAtlas.Ratios.Descent

variable {P : ℚ → Prop} {x y : ℚ} {h i : ℕ} {e : Bool} {a b : ℤ}
set_option maxHeartbeats 1000000

variable {G : ℚ → Prop} {m n : ℕ}

def Move (x y : ℚ) :=
  (Switch x ∧ y = 27/x) ∨ (Central y ∧ ∃ e h, allowed e h ∧ x = forward e h y)

def Within (G : ℚ → Prop) : ℕ → ℚ → Prop
  | 0, x => G x
  | n+1, x => G x ∨ ∃ y, Move x y ∧ Within G n y

def End (x : ℚ) := x = 6 ∨ x = 16/3
def Exit (b : ℤ) (x : ℚ) := End x ∨
  ∃ (c : ℤ) (i : ℕ) (a : ℤ), 0 < c ∧ c < b ∧ x = frac a (c*2^i)

theorem done_in (hg : G x) (n : ℕ) : Within G n x := by
  cases n with
  | zero => exact hg
  | succ => exact Or.inl hg

theorem Within.step (hy : Within G n y) (hm : Move x y) : Within G (n+1) x :=
  Or.inr ⟨y,hm,hy⟩

theorem Within.mono (hx : Within G n x) (hl : n ≤ m) : Within G m x := by
  induction n generalizing x m with
  | zero => exact done_in hx m
  | succ n ih =>
    cases m with
    | zero => omega
    | succ m =>
      rw [Within] at hx
      rcases hx with hg|⟨y,hm,hy⟩
      · exact done_in hg _
      exact (ih hy (by omega)).step hm

theorem Within.closure (hx : Within G n x) (hp : Closed P) (hg : ∀ z, G z → P z) :
    P x := by
  induction n generalizing x with
  | zero => exact hg x hx
  | succ n ih =>
    rw [Within] at hx
    rcases hx with h|⟨y,hm,hy⟩
    · exact hg _ h
    have := ih hy
    rcases hm with ⟨hs,rfl⟩|⟨hc,e,h,he,heq⟩
    · exact hp.2.2 _ hs this
    rw [heq]
    exact hp.2.1 _ _ _ he hc this

theorem next_move (hx : Central x) (ht : ¬End x) :
    ∃ e h, allowed e h ∧ Central (back e h x) ∧ (0 < h → Switch x) := by
  have hl := hx.1
  have hu := lt_of_le_of_ne hx.2 (fun h => ht (.inl h))
  have hd : x ≠ 16/3 := fun h => ht (.inr h)
  rcases lt_or_gt_of_ne hd with he|he
  · obtain ⟨h,ha,hb,hc⟩ := doubling (by linarith : 0 < 16-3*x) (by linarith)
    refine ⟨false,h,.inl rfl,?_,fun hh => ⟨?_,hu⟩⟩
    · norm_num [Central,back,offset]; constructor <;> linarith
    have := hc 0 hh
    rw [pow_zero] at this
    linarith
  · obtain ⟨h,ha,hb,_⟩ := doubling (by linarith : 0 < 18-3*x) (by linarith)
    have hh : 0 < h := by
      by_contra! hz
      rw [show h = 0 by omega,pow_zero] at ha
      linarith
    refine ⟨true,h,.inr hh,?_,fun _ => ⟨by linarith,hu⟩⟩
    norm_num [Central,back,offset]; constructor <;> linarith

theorem num_move (hb : 0 < b) (ha : allowed e h)
    (hc : Central (back e h (frac a b))) :
    Central (frac (num e h a b) b) ∧ Move (frac a b) (frac (num e h a b) b) := by
  rw [num_step hb]
  exact ⟨hc,.inr ⟨hc,e,h,ha,(inverse _ _ _).symm⟩⟩

/-- One increasing phase costs at most twice the supplied denominator. -/
theorem increasing_phase (hb : 0 < b) {Q : ℤ → Prop}
    (step : ∀ z, Q z → Central (frac z b) → Within G n (frac z b) ∨
      ∃ t, z < t ∧ Q t ∧ Central (frac t b) ∧ Move (frac z b) (frac t b))
    (ha : Q a) (hx : Central (frac a b)) : Within G (n+2*b.toNat) (frac a b) := by
  have bounds (z) (hz : Central (frac z b)) := frac_bounds (P := fun _ => False) hb
    (a := z) ⟨hz,id⟩
  have hh := bounds a hx
  suffices ∀ k : ℕ, ∀ z, Q z → Central (frac z b) → 6*b ≤ z+k →
      Within G (n+k) (frac z b) from this _ a ha hx (by omega)
  intro k
  induction k with
  | zero =>
    intro z hz hc hk
    rcases step z hz hc with ht|⟨t,ht,_,hy,_⟩
    · exact ht
    have := bounds t hy
    omega
  | succ k ih =>
    intro z hz hc hk
    rcases step z hz hc with ht|⟨t,ht,hq,hy,hm⟩
    · exact ht.mono (by omega)
    exact (ih t hq hy (by omega)).step hm

end WittCarryAtlas.Ratios.Descent

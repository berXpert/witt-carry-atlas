import WittCarryAtlas.Binomial.Reverse41

/-! # Recognizing shifted ratios on the signed graph -/
noncomputable section
open Polynomial
namespace WittCarryAtlas.Binomial.Reverse42
open Reverse40 Reverse41
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial 𝔽

/-- The midpoint is recorded as an actual nonzero vector.
The offset direction is fixed and a is its surviving scalar. -/
structure Signed where
  z : 𝔽
  u : 𝔽
  v : 𝔽
  a : 𝔽
  mid : u ≠ 0 ∨ v ≠ 0
  live : a ≠ 0

def label (s t : Signed) := s.z-t.z

structure Edge (s t : Signed) : Prop where
  unit : label s t ≠ 0
  second : t.v = s.v + label s t * s.u
  first : t.u = (1+label s t)*s.u + e t.z*t.v
  offset : t.a = mult (label s t) (e t.z)*s.a

theorem dest (s t : Signed) : t.z = s.z - label s t := by
  rw [label,sub_sub_cancel]

def Head (s : Signed) (R : 𝒫) := R.coeff 0 = 0 ∧ R.coeff 1 = r s.z

/-- R is read modulo X^(j+2). The polynomials are arbitrary representatives. -/
def Accept (start : Signed → Prop) : ℕ → Signed → 𝒫 → Prop
  | 0, s, R => start s ∧ Head s R
  | j+1, t, Y => ∃ s R, Edge s t ∧ Accept start j s R ∧
      Step (j+3) (label s t) t.z R Y

variable {j k d : ℕ} {s t : Signed} {R Y A B U V : 𝒫} {start : Signed → Prop}

theorem Accept.head (h : Accept start j t Y) : Head t Y := by
  induction j generalizing t Y with
  | zero => exact h.2
  | succ j ih =>
    obtain ⟨s,R,he,ha,hs⟩ := h
    have hR := ih ha
    obtain ⟨a,b,_⟩ := read (by omega) he.unit (dest s t) hR.1 hR.2 hs
    exact ⟨a,b⟩

/-- Closure and projection of actual words require only the existence
of affine constants, which may vary between realizations. -/
def Update (s t : Signed) (A B U V : 𝒫) := ∃ c f : 𝔽,
  U = stepX (label s t) (e t.z) c A B ∧ V = stepY (label s t) f A B

structure Model (d : ℕ) where
  pool : ℕ → Signed → 𝒫 → 𝒫 → Prop
  entry : ∀ {s A B}, pool 0 s A B → Entry d A B
  project : ∀ {i t U V}, pool (i+1) t U V →
    ∃ s A B, pool i s A B ∧ Edge s t ∧ Update s t A B U V
  extend : ∀ {i s t A B}, pool i s A B → Edge s t →
    ∃ U V, pool (i+1) t U V ∧ Update s t A B U V

variable (M : Model d)

def support (k : ℕ) (s : Signed) := ∃ A B, M.pool k s A B

theorem Model.entry_at (h : M.pool k s A B) : Entry (d+k) A B := by
  induction k generalizing s A B with
  | zero => exact M.entry h
  | succ k ih =>
    obtain ⟨s',U,V,hp,he,c,f,rfl,rfl⟩ := M.project h
    exact ((ih hp).next he.unit _ _ _).toEntry

theorem Model.stable (hk : 0 < k) (h : M.pool k s A B) : Stable (d+k) s.z A B := by
  cases k with
  | zero => omega
  | succ k =>
    obtain ⟨s',U,V,hp,he,c,f,rfl,rfl⟩ := M.project h
    exact (M.entry_at hp).next he.unit _ _ _

theorem ratio_start (hd : 3 ≤ d) (h : Stable d s.z A B) :
    Head s (ratio d A B) := by
  apply ratio_head (by omega : 2 ≤ d) h.unit _ _ h.ratio_spec
  · rw [coeff_reflect,revAt_le (by omega),Nat.sub_zero]
    exact h.low _ le_rfl
  · rw [coeff_reflect,revAt_le (by omega),coeff_reflect,revAt_le (by omega),Nat.sub_zero]
    exact h.adj

theorem transfer (h : Stable d s.z A B)
    (he : Edge s t) (hu : Update s t A B U V) (hj : j ≤ d) :
    Step j (label s t) t.z (ratio d A B) (ratio (d+1) U V) := by
  obtain ⟨c,f,rfl,rfl⟩ := hu
  have hn := (h.toEntry.next he.unit t.z c f).ratio_spec
  have rev (m : ℕ) (P : 𝒫) : Rev m P (reflect m P) := by
    intro i hi
    rw [coeff_reflect,revAt_le hi]
  obtain ⟨hx,hy⟩ := windows (label s t) (e t.z) c f (h.high (d+1) (by omega))
    (h.low (d+1) (by omega)) (rev _ _) (rev _ _) (rev _ _) (rev _ _)
  apply dvd_trans (pow_dvd_pow X hj)
  apply of_windows h.unit hx hy h.ratio_spec
  rw [mul_comm,← neg_sub]
  exact dvd_neg.mpr (dvd_trans (pow_dvd_pow X (by omega)) hn)

def Realizes (k j : ℕ) (t : Signed) (Y : 𝒫) :=
  ∃ U V, M.pool (k+j) t U V ∧ X^(j+2) ∣ Y-ratio (d+(k+j)) U V

private theorem equal_heads (h : Head s R) (g : Head s Y) : X^2 ∣ R-Y := by
  rw [X_pow_dvd_iff]
  intro i hi
  rw [coeff_sub,sub_eq_zero]
  rcases (show i=0 ∨ i=1 by omega) with rfl | rfl
  · rw [h.1,g.1]
  · rw [h.2,g.2]

private theorem replace_output {n : ℕ} {p w : 𝔽} (h : Step n p w R A) (hy : X^n ∣ Y-A) :
    Step n p w R Y := by
  rw [Step,show residual p w R Y = residual p w R A + den p w R*(Y-A) by
    unfold residual; ring]
  exact dvd_add h (dvd_mul_of_dvd_right hy _)

theorem recognition (hk : 0 < k) (hd : 3 ≤ d+k)
    (hs : ∀ s, start s ↔ support M k s) :
    Accept start j t Y ↔ Realizes M k j t Y := by
  induction j generalizing t Y with
  | zero =>
    constructor
    · rintro ⟨ht,hy⟩
      obtain ⟨U,V,h⟩ := (hs t).mp ht
      exact ⟨U,V,h,equal_heads hy (ratio_start hd (M.stable hk h))⟩
    · rintro ⟨U,V,h,hy⟩
      have a := ratio_start (s := t) hd (M.stable hk h)
      have eq (i : ℕ) (hi : i < 2) : Y.coeff i = (ratio (d+k) U V).coeff i :=
        sub_eq_zero.mp (by rw [← coeff_sub]; exact X_pow_dvd_iff.mp hy i hi)
      exact ⟨(hs t).mpr ⟨U,V,h⟩,(eq 0 (by omega)).trans a.1,(eq 1 (by omega)).trans a.2⟩
  | succ j ih =>
    constructor
    · rintro ⟨s,R,he,ha,hstep⟩
      obtain ⟨A,B,hp,hr⟩ := ih.mp ha
      obtain ⟨U,V,hn,hu⟩ := M.extend hp he
      have h := M.stable (by omega) hp
      have hR := ratio_start (s := s) (by omega) h
      have hw := transfer h he hu (by omega : j+3 ≤ d+(k+j))
      refine ⟨U,V,hn,?_⟩
      exact (single_reverse (by omega : 2 ≤ j+2)
        he.unit (dest s t) ha.head.1 ha.head.2 hstep
        he.unit (dest s t) hR.1 hR.2 hw).mpr ⟨rfl,rfl,hr⟩
    · rintro ⟨U,V,hn,hy⟩
      rw [Nat.add_succ] at hn
      obtain ⟨s,A,B,hp,he,hu⟩ := M.project hn
      refine ⟨s,ratio (d+(k+j)) A B,he,ih.mpr ⟨A,B,hp,by simp⟩,?_⟩
      exact replace_output (transfer (M.stable (by omega) hp) he hu (by omega)) hy

inductive Walk : ℕ → Signed → Signed → Prop where
  | nil (s : Signed) : Walk 0 s s
  | snoc {n : ℕ} {s t u : Signed} : Walk n s t → Edge t u → Walk (n+1) s u

theorem follow {n : ℕ} (hs : support M k s) (path : Walk n s t) :
    support M (k+n) t := by
  induction path with
  | nil => exact hs
  | snoc h he ih =>
    obtain ⟨A,B,ha⟩ := ih hs
    obtain ⟨U,V,hp,_⟩ := M.extend ha he
    exact ⟨U,V,hp⟩

theorem full_support (seed : ∃ s, support M 0 s)
    (graph : ∀ s t, Walk 17 s t) (hk : 17 ≤ k) : support M k t := by
  obtain ⟨s,h⟩ := seed
  induction k, hk using Nat.le_induction generalizing t with
  | base => exact follow M h (graph s t)
  | succ k hk ih =>
    have last : Walk (16+1) s t := graph s t
    have incoming : ∃ a, Edge a t := by
      cases last with
      | snoc _ he => exact ⟨_,he⟩
    obtain ⟨v,he⟩ := incoming
    obtain ⟨A,B,ha⟩ := (show support M k v from ih)
    obtain ⟨U,V,hp,_⟩ := M.extend ha he
    exact ⟨U,V,hp⟩

theorem universal (hd : 2 ≤ d) (seed : ∃ s, support M 0 s)
    (graph : ∀ s t, Walk 17 s t) (hk : 17 ≤ k) :
    Accept (fun _ => True) j t Y ↔ Realizes M k j t Y :=
  recognition M (by omega) (by omega) (fun _ => iff_of_true trivial (full_support M seed graph hk))

end WittCarryAtlas.Binomial.Reverse42

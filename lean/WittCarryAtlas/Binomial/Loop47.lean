import WittCarryAtlas.Binomial.Reverse45

/-! # Two signed loops that agree on every low input -/
noncomputable section
namespace WittCarryAtlas.Binomial.Loop47
open Reverse40 Reverse42 Reverse45 Polynomial
local notation "𝔽" => ZMod 3
local notation "𝒫" => Polynomial 𝔽
abbrev Col := 𝒫 × 𝒫

/-- Slot one has degree zero. -/
def slots (m : ℕ) (v : Col) : Low m := fun i => (v.1.coeff i.val,v.2.coeff i.val)

def pair (p w : 𝔽) (v : Col) : Col :=
  (v.1 + (C (p-e w*w) + X*(C (mult p (e w))*v.1 + C (e w)*v.2)),
    v.2 + C p*v.1)

theorem slots_pair (m : ℕ) (p w : 𝔽) (v : Col) :
    slots m (pair p w v) = advance p w (slots m v) := by
  funext i
  rcases i with ⟨_|i,h⟩ <;> simp [slots,pair,advance,shift,coeff_X_mul,coeff_C_mul]

def loop (p : 𝔽) := pair p p ∘ pair (-p) (-p)
def bridge := pair 1 (-1) ∘ pair (-1) 0 ∘ pair 1 (-1) ∘ pair 1 0

def pulse (p : 𝔽) (c : 𝒫) (v : Col) : Col :=
  let t := c*(v.1+C p*v.2)
  (v.1+(-C p-X)*t,v.2+t)

theorem loop_eq (p : 𝔽) (hp : p ≠ 0) (v : Col) :
    loop p v = pulse p X v := by
  have hsq : C p*C p = (1 : 𝒫) := by
    rw [← map_mul, (show ∀ x : 𝔽, x ≠ 0 → x*x = 1 by decide) p hp,map_one]
  have hm : ∀ x : 𝔽, mult x 1 = -x := by decide
  have h2 : (2 : 𝒫) = -1 := by
    simpa using congrArg (C : 𝔽 →+* 𝒫) (show (2 : 𝔽) = -1 by decide)
  simp only [loop,Function.comp_apply,pair,pulse,e,if_neg hp,if_neg (neg_ne_zero.mpr hp),
    one_mul,sub_self,map_zero,zero_add,hm,neg_neg,map_neg,map_one]
  apply Prod.ext
  · apply sub_eq_zero.mp
    calc
      _ = (X*v.2-X^2*v.1)*(C p*C p-1) + X*v.2*(2 - (-1)) := by ring
      _ = 0 := by rw [hsq,h2]; ring
  · apply sub_eq_zero.mp
    calc
      _ = X*v.1*(C p*C p-1) := by ring
      _ = 0 := by rw [hsq]; ring

theorem pulse_comp (p : 𝔽) (a b : 𝒫) (v : Col) :
    pulse p a (pulse p b v) = pulse p (b+a*(1-X*b)) v := by
  apply Prod.ext <;> dsimp [pulse] <;> ring

theorem pulse_cube (p : 𝔽) (c : 𝒫) (v : Col) :
    pulse p c (pulse p c (pulse p c v)) = pulse p (X^2*c^3) v := by
  have h3 : (3 : 𝒫) = 0 := by simpa using CharP.cast_eq_zero 𝒫 3
  rw [pulse_comp,pulse_comp]
  congr 1
  apply sub_eq_zero.mp
  calc
    _ = (c-X*c^2)*3 := by ring
    _ = 0 := by rw [h3,mul_zero]

theorem power (r : ℕ) (p : 𝔽) (hp : p ≠ 0) (v : Col) :
    (loop p)^[3^r] v = pulse p (X^(2*3^r-1)) v := by
  induction r generalizing v with
  | zero => simpa using loop_eq p hp v
  | succ r ih =>
    have hpos : 0 < 3^r := Nat.pow_pos (by decide)
    rw [show 3^(r+1) = 3^r+(3^r+3^r) by rw [pow_succ]; omega,
      Function.iterate_add_apply,Function.iterate_add_apply,ih,ih,ih,pulse_cube,
      ← pow_mul,← pow_add]
    congr 2
    omega

theorem fixed (r m : ℕ) (hm : m < 2*3^r) (p : 𝔽) (hp : p ≠ 0) (v : Col) :
    slots m ((loop p)^[3^r] v) = slots m v := by
  rw [power r p hp]
  funext i
  have hi : ¬ 2*3^r-1 ≤ i.val := by omega
  simp only [slots,pulse,mul_left_comm (-C p-X) (X^(2*3^r-1)),coeff_add,
    coeff_X_pow_mul',if_neg hi,add_zero]

theorem collision (r m : ℕ) (hm : m < 2*3^r) (v : Col) :
    slots m (bridge ((loop 1)^[3^r] v)) = slots m ((loop (-1))^[3^r] (bridge v)) := by
  rw [fixed r m hm (-1) (by decide)]
  simp only [bridge,Function.comp_apply,slots_pair,fixed r m hm 1 one_ne_zero]

/-- A certificate records signed endpoints, first labels and the polynomial action. -/
inductive Runs : Signed → Signed → List 𝔽 → (Col → Col) → Prop where
  | nil (s) : Runs s s [] id
  | step {s t p w} : Edge s t → label s t = p → t.z = w → Runs s t [p] (pair p w)
  | join {s t u l k f g} : Runs s t l f → Runs t u k g → Runs s u (l++k) (g ∘ f)

def atSign (z u v : 𝔽) (h : u ≠ 0 ∨ v ≠ 0) (b : Bool) : Signed :=
  ⟨z,u,v,if b then -1 else 1,h,by split <;> decide⟩

def left := atSign 1 (-1) 1 (by decide)
def right := atSign (-1) 1 1 (by decide)

theorem run_left (b : Bool) : Runs (left b) (left (!b)) [-1,1] (loop 1) := by
  apply Runs.join (t := atSign (-1) (-1) (-1) (by decide) b) (l := [-1]) (k := [1])
    (f := pair (-1) (-1)) (g := pair 1 1)
  all_goals apply Runs.step
  all_goals first | (constructor <;> cases b <;> decide) | (cases b <;> decide)

theorem run_right (b : Bool) : Runs (right b) (right (!b)) [1,-1] (loop (-1)) := by
  unfold loop
  rw [neg_neg]
  apply Runs.join (t := atSign 1 1 (-1) (by decide) (!b)) (l := [1]) (k := [-1])
    (f := pair 1 1) (g := pair (-1) (-1))
  all_goals apply Runs.step
  all_goals first | (constructor <;> cases b <;> decide) | (cases b <;> decide)

theorem run_bridge (b : Bool) : Runs (left b) (right (!b)) [1,1,-1,1] bridge := by
  apply Runs.join (t := atSign 0 0 1 (by decide) b) (l := [1,1,-1]) (k := [1])
    (f := pair (-1) 0 ∘ pair 1 (-1) ∘ pair 1 0) (g := pair 1 (-1))
  · apply Runs.join (t := atSign (-1) 0 1 (by decide) (!b)) (l := [1,1]) (k := [-1])
      (f := pair 1 (-1) ∘ pair 1 0) (g := pair (-1) 0)
    · apply Runs.join (t := atSign 0 1 0 (by decide) b) (l := [1]) (k := [1])
        (f := pair 1 0) (g := pair 1 (-1))
      all_goals apply Runs.step
      all_goals first | (constructor <;> cases b <;> decide) | (cases b <;> decide)
    · apply Runs.step
      all_goals first | (constructor <;> cases b <;> decide) | (cases b <;> decide)
  · apply Runs.step
    all_goals constructor <;> cases b <;> decide

def repeatLabels (l : List 𝔽) : ℕ → List 𝔽
  | 0 => []
  | n+1 => l ++ repeatLabels l n

theorem run_many (s : Bool → Signed) (l : List 𝔽) (f : Col → Col)
    (h : ∀ b, Runs (s b) (s (!b)) l f) (n : ℕ) (b : Bool) :
    Runs (s b) (s (Bool.not^[n] b)) (repeatLabels l n) (f^[n]) := by
  induction n generalizing b with
  | zero => exact Runs.nil _
  | succ n ih => exact (h b).join (ih (!b))

theorem signed (n : ℕ) (b : Bool) :
    Runs (left b) (right (!(Bool.not^[n] b))) (repeatLabels [-1,1] n ++ [1,1,-1,1])
      (bridge ∘ (loop 1)^[n]) ∧
    Runs (left b) (right (!(Bool.not^[n] b))) ([1,1,-1,1] ++ repeatLabels [1,-1] n)
      ((loop (-1))^[n] ∘ bridge) := by
  refine ⟨(run_many _ _ _ run_left n b).join (run_bridge _),?_⟩
  rw [← Function.iterate_succ_apply' Bool.not n b,Function.iterate_succ_apply]
  exact (run_bridge b).join (run_many _ _ _ run_right n (!b))

theorem label_lengths (n : ℕ) (p : 𝔽) : (repeatLabels [-p,p] n).length = 2*n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [repeatLabels,List.length_append,ih,List.length_cons,List.length_nil]; omega

theorem distinct (n : ℕ) (hn : 0 < n) :
    repeatLabels [-1,1] n ++ [1,1,-1,1] ≠ [1,1,-1,1] ++ repeatLabels [1,-1] n := by
  cases n with
  | zero => omega
  | succ n =>
    intro he
    have h := congrArg List.head? he
    exact (show (-1 : 𝔽) ≠ 1 by decide) (Option.some.inj h)

theorem slots_surjective (m : ℕ) : Function.Surjective (slots m) := by
  intro v
  refine ⟨(∑ i : Fin m, C (v i).1 * X^i.val, ∑ i : Fin m, C (v i).2 * X^i.val), ?_⟩
  funext i
  simp [slots,finsetSum_coeff,Fin.val_inj]

/-- Even a restricted family of common probes cannot distinguish these paths.
The availability of such probes is supplied separately. -/
theorem access {ι : Type} (r m : ℕ) (hm : m < 2*3^r) (probes : ι → Col) :
    (fun i => slots m (bridge ((loop 1)^[3^r] (probes i)))) =
    (fun i => slots m ((loop (-1))^[3^r] (bridge (probes i)))) :=
  funext fun _ => collision r m hm _

end WittCarryAtlas.Binomial.Loop47

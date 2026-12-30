import WittCarryAtlas.High16.HighThreshold

/-! The short numerical window at a tie ending in two units. -/
noncomputable section
namespace WittCarryAtlas.High16
open Witt Ternary
open Transport (win win_append cap lim)
local notation "𝔽" => ZMod 3
variable {w z y : List 𝔽} {a b c : 𝔽}

def shortPrefix (z : List 𝔽) :=
  ∃ y c, z = y++[c] ∧ c ≠ (0 : 𝔽) ∧ ¬unitEnd y

theorem before_tie (hu : unitEnd w) (hb : b ≠ 0) (ht : tied (w++[b])) :
    2*depth (w++[b]) = 3*depth w ∧ 2*secondDepth w = 3*depth w := by
  unfold tied at ht
  rcases lt_or_ge (2*secondDepth w) (3*depth w) with hl|hl
  · have := (hu.regular.below_three_halves hb hl).2
    omega
  have he := (hu.regular.reset hb hl).1
  have hp := depth_pos w
  have hh := unit_depth_ge (w:=w) hb
  omega

theorem two_before (hz : unitEnd z) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) :
    depth (z++[a]++[b]) = 3*depth z ∧ 2*depth z ≤ secondDepth z := by
  obtain ⟨hx,hy⟩ := before_tie ⟨z,a,ha,rfl⟩ hb ht
  have hp := depth_pos (z++[a])
  rcases lt_or_ge (2*secondDepth z) (3*depth z) with hl|hl
  · have := (hz.regular.below_three_halves ha hl).2
    omega
  have he := (hz.regular.reset ha hl).1
  by_cases hh : secondDepth z < 2*depth z
  · have := depth_below ha hh
    omega
  · omega

private theorem middle_bound {p q : ℕ} (mode : Mode z p q)
    (hw : clear (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) :
    depth (z++[a]++[b]) ≤ p := by
  have hza := clear_prefix hw
  have h1 := (mode.unit_step ha (hza z a [] (by simp))).2
  have uz : unitEnd (z++[a]) := ⟨z,a,ha,rfl⟩
  have h2 := ((Mode.unit uz).unit_step hb (hw (z++[a]) b [] (by simp))).1
  unfold tied at ht
  omega

/-- In an ordinary window only the middle digit can lower the cutoff below 6m. -/
theorem ordinary_bound (hw : clear (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    min (6*depth (z++[a]++[b])) (21*depth z) ≤ win (z++[a]++[b]) 0 := by
  have hx := (before_tie ⟨z,a,ha,rfl⟩ hb ht).1
  obtain ⟨p,q,mode,_⟩ := scales (clear_prefix (clear_prefix hw))
  have hm := middle_bound mode hw ha hb ht
  have hp := mode.bounds.1
  have h2 : 6*depth (z++[a]++[b]) ≤ win z 2 := by
    rcases z.eq_nil_or_concat with rfl|⟨y,c,hz⟩
    · rw [initial_depth] at hp
      change _ ≤ 27
      omega
    rw [List.concat_eq_append] at hz
    subst z
    have hc := clear_prefix (clear_prefix hw)
    obtain ⟨r,s,prev,_,_,_,h3,_⟩ := scales (clear_prefix hc)
    rw [win_append]
    by_cases hu : c = 0
    · subst c
      obtain ⟨p',q',step,hp',_,hcap,_⟩ := prev.zero_step
      have hbound := middle_bound step hw ha hb ht
      change _ ≤ min (win y 3) (27*depth y)
      omega
    · have uy : unitEnd y := by
        by_contra hh
        exact hn ⟨y,c,rfl,hu,hh⟩
      have uz : unitEnd (y++[c]) := ⟨y,c,hu,rfl⟩
      obtain ⟨hm',he⟩ := two_before uz ha hb ht
      have hg := (prev.unit_step hu (hc y c [] (by simp))).1
      rw [cap,if_neg hu]
      change _ ≤ min (win y 3) (27*depth y)
      rcases lt_or_ge (2*secondDepth y) (3*depth y) with hl|hl
      · have := (uy.regular.below_three_halves hu hl).1
        omega
      · have := (uy.regular.reset hu hl).1
        omega
  rw [win_append,win_append,cap,if_neg ha,cap,if_neg hb]
  change _ ≤ min (min (win z 2) (21*depth z)) (9*depth (z++[a]))
  omega

theorem ordinary_window (hw : clear (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    5*depth (z++[a]++[b]) < win (z++[a]++[b]) 0 := by
  obtain ⟨p,q,mode,_⟩ := scales (clear_prefix (clear_prefix hw))
  have hm := middle_bound mode hw ha hb ht
  have hp := mode.bounds.1
  have hd := depth_pos (z++[a]++[b])
  have := ordinary_bound hw ha hb ht hn
  omega

theorem ordinary_safe_window (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) :
    6*depth (z++[a]++[b]) ≤ win (z++[a]++[b]) 0 := by
  have := ordinary_bound (clear_of_safe hs) ha hb ht hn
  by_cases hu : unitEnd z
  · have := (two_before hu ha hb ht).1
    omega
  · have hz : Safe z := hs.prefix.prefix
    have hd := (depth_high (hz.high hu) ha).1
    have hx := (before_tie ⟨z,a,ha,rfl⟩ hb ht).1
    omega

theorem short_window (hs : Safe (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hz : shortPrefix z) :
    2*win (z++[a]++[b]) 0 = 9*depth (z++[a]++[b]) := by
  obtain ⟨y,c,rfl,hc,hn⟩ := hz
  have hlo := (safe_cutoffs hs ht).1
  have h := (two_before ⟨y,c,hc,rfl⟩ ha hb ht).1
  have hy : Safe y := hs.prefix.prefix.prefix
  have hd := (depth_high (hy.high hn) hc).1
  rw [win_append,win_append,win_append,cap,if_neg hc]
  change 2*min (min (min (win y 3) (27*depth y)) _) _ = _
  rw [win_append,win_append,win_append,cap,if_neg hc] at hlo
  change _ ≤ 2*min (min (min (win y 3) (27*depth y)) _) _ at hlo
  omega

theorem ordinary_high (hw : clear (z++[a]++[b])) (ha : a ≠ 0) (hb : b ≠ 0)
    (ht : tied (z++[a]++[b])) (hn : ¬shortPrefix z) (hh : highStem (z++[a]++[b])) :
    3*depth (z++[a]++[b]) ≤ delay (z++[a]++[b]) := by
  by_contra! hk
  have h0 := ordinary_window hw ha hb ht hn
  have h := tie_of_clear hw ⟨_,b,hb,rfl⟩ ht
  have := high_window h hh hk
  omega

end WittCarryAtlas.High16

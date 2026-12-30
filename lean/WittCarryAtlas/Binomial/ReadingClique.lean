import WittCarryAtlas.Binomial.LinearReadings

/-! # KJ6: the five-coordinate clique used by the independent review -/
namespace WittCarryAtlas.Binomial.LinearReadings

/-- Five trits printed in decimal columns, in offset order 111,114,116,117,119. -/
def vertices : List ℕ :=
  [0, 11112, 22221, 221, 22112, 11000, 21200,
   1021, 1212, 21121, 20212, 2012, 10121, 12100,
   12021, 2200, 10012, 20100, 12012, 2221, 22100,
   1200, 11021, 21112, 20001, 10210, 12212, 2121]

def directions : List ℕ :=
  [12, 100, 102, 112, 121, 122, 1000, 1001,
   1012, 1021, 1100, 1110, 1111, 1112, 1120, 1200,
   1201, 1202, 1212, 1221, 1222, 10000, 10002, 10012,
   10021, 10022, 10100, 10112, 10121, 10200, 10210, 10212,
   10220, 10221, 11000, 11010, 11012, 11020, 11021, 11022,
   11100, 11112, 11121, 11122, 11200, 11201, 11202, 11211,
   11221, 12001, 12010, 12011, 12012, 12021, 12100, 12112,
   12120, 12121, 12200, 12202, 12212, 12220, 12221, 12222]

def vertex (i : Fin 28) (k : Fin 5) : Trit :=
  ((vertices[i.val]! / 10^(4-k.val) % 10 : ℕ) : Trit)

def code (x : Pack 5) : ℕ :=
  (x 0).val * 10000 + (x 1).val * 1000 + (x 2).val * 100 + (x 3).val * 10 + (x 4).val

set_option maxHeartbeats 4000000 in
theorem differences : ∀ i j : Fin 28, i ≠ j →
    code (vertex i - vertex j) ∈ directions ∨ code (vertex j - vertex i) ∈ directions := by
  decide +kernel

variable {Row Key Answer V : Type*} [AddCommGroup V] [Module Trit V]
variable {key : Row → Key} {label : Row → Answer} {feature : Row → V}

theorem reviewed_clique (embed : Pack 5 →ₗ[Trit] V)
    (hf : ∀ x, code x ∈ directions → Forbidden key label feature (embed x)) :
    Clique key label feature (fun i => embed (vertex i)) := by
  intro i j hij
  rw [← map_sub]
  rcases differences i j hij with hp|hn
  · exact hf _ hp
  · obtain ⟨a, b, hk, ha, he⟩ := hf _ hn
    refine ⟨b, a, hk.symm, ha.symm, ?_⟩
    rw [← neg_sub, he, ← map_neg, neg_sub]

/-- The two external checks are conflict realization on the slice and avoidance
of all conflicts by the proposed four-row matrix. -/
theorem sharp [Nonempty Answer] (embed : Pack 5 →ₗ[Trit] V)
    (hf : ∀ x, code x ∈ directions → Forbidden key label feature (embed x))
    (M : V →ₗ[Trit] Pack 4) (hm : ∀ d, Forbidden key label feature d → M d ≠ 0) :
    Decodes key label feature M ∧
      ∀ r (L : V →ₗ[Trit] Pack r), Decodes key label feature L → 4 ≤ r :=
  ⟨(kernel key label feature M).mpr hm, fun _ _ h => clique28 (reviewed_clique embed hf) h⟩

end WittCarryAtlas.Binomial.LinearReadings

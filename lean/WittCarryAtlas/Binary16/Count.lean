import WittCarryAtlas.Binary16.Tree

namespace WittCarryAtlas.Binary16
open First16 (Word mirror Reverses)
open Witt

theorem many {w : Word} {a : ZMod 3} {d m n : ℕ}
    (h : Seed w a d m) (g : Seed (mirror w) (-a) d n)
    (hne : m ≠ n) (k : ℕ) :
    ∃ targets : Finset Word, targets.card = 2^k ∧
      ∀ v ∈ targets, v.length = w.length + 2*k ∧ ¬Reverses v ∧
        HasOrder (A v) (3^k*d) ∧ HasOrder (B v) (2*(3^k*d)) := by
  classical
  let f := fun b : Fin k → Bool => path w a (List.ofFn b)
  have hi : Function.Injective f :=
    fun _ _ e => List.ofFn_injective ((path_injective w h.unit) e)
  refine ⟨Finset.univ.image f, ?_, ?_⟩
  · rw [Finset.card_image_of_injective _ hi, Finset.card_univ]
    simp
  · intro v hv
    obtain ⟨b,_,rfl⟩ := Finset.mem_image.mp hv
    have hs := h.path_seed (List.ofFn b)
    rw [List.length_ofFn] at hs
    exact ⟨by simp [f,path,code_length], (paired h g hne (List.ofFn b)).1,
      hs.depth, hs.fast.1⟩

end WittCarryAtlas.Binary16

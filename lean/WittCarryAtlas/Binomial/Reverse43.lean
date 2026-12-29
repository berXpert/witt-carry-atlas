import WittCarryAtlas.Binomial.Reverse42

/-! # Kernel-checked 17-step reachability on the signed graph -/
namespace WittCarryAtlas.Binomial.Reverse43
open Reverse40 Reverse42
local notation "𝔽" => ZMod 3
private abbrev Idx := Fin 48

private def z (i : Idx) : 𝔽 := ↑(i.val / 16)
private def u (i : Idx) : 𝔽 := ↑((i.val / 2 % 8 + 1) / 3)
private def v (i : Idx) : 𝔽 := ↑((i.val / 2 % 8 + 1) % 3)
private def a (i : Idx) : 𝔽 := ↑(i.val % 2 + 1)

private def vertex (i : Idx) : Signed :=
  ⟨z i,u i,v i,a i,
    (show ∀ j : Idx, u j ≠ 0 ∨ v j ≠ 0 by decide +kernel) i,
    (show ∀ j : Idx, a j ≠ 0 by decide +kernel) i⟩

private def index (w f g c : 𝔽) : Idx :=
  ⟨(16*w.val + 2*(3*f.val + g.val - 1) + (c.val - 1)) % 48, Nat.mod_lt _ (by decide)⟩

private theorem covers (s : Signed) : ∃ i, vertex i = s := by
  rcases s with ⟨w,f,g,c,hm,hc⟩
  have h : ∀ w f g c : 𝔽, (f ≠ 0 ∨ g ≠ 0) → c ≠ 0 →
      let i := index w f g c
      z i = w ∧ u i = f ∧ v i = g ∧ a i = c := by decide +kernel
  obtain ⟨h1,h2,h3,h4⟩ := h w f g c hm hc
  refine ⟨index w f g c,?_⟩
  simp only [vertex,h1,h2,h3,h4]

-- BEGIN rows.py
private def left (i : Idx) : Idx :=
  ([39, 38, 47, 46, 33, 32, 41, 40, 43, 42, 35, 34, 37, 36, 45, 44, 0, 1, 2, 3, 12, 13, 14, 15, 10, 11, 8, 9, 4, 5, 6, 7, 23, 22, 31, 30, 17, 16, 25, 24, 27, 26, 19, 18, 21, 20, 29, 28] : List Idx).getD i.val 0
private def right (i : Idx) : Idx :=
  ([22, 23, 30, 31, 30, 31, 41, 40, 22, 23, 22, 23, 30, 31, 45, 44, 38, 39, 46, 47, 46, 47, 14, 15, 38, 39, 38, 39, 46, 47, 6, 7, 1, 0, 3, 2, 3, 2, 25, 24, 1, 0, 1, 0, 3, 2, 29, 28] : List Idx).getD i.val 0
private def row (i : Idx) : ℕ :=
  ([
    0xfffffffffffffffffffffffffffffff7fffffbfffffdffffffeffff8fdfff7cff7f6dffffad7ffd4ceffebc7fbc1e977c1e276e049ffd24bf6401091c2409011847ca02471800040c08040005804000802500004204000000400000001004000008000400000000000000001,
    0xfffffffffffffffffffffffffffffffbfffff7fffffeffffffdffff4fefffbcffbf9effff5ebffe8cdffd7cbf7c2d6bbc2d1b9d086ffe187f9802062c180602248bc5018b2400080c0408000a408000401a00008108000000800000002008000004000800000000000000002,
    0xfffffffffffffffffffffffffffffffdffffffeffff7fffffbfffff2dffff3dfffd9fdffe7edf7f1ecfff2edf3e45eedd8c8eb50dc6f61ce63d0850460c005844c930a819340400080c000400161000264000001420000000010000010000040800040000000000000000004,
    0xfffffffffffffffffffffffffffffffeffffffdffffbfffff7fffff1effff3efffe6feffdbdefbf2dcfff1def3d8addee4c4d7a0ec9f92cd93e04a0890c00a488c6305426380800040c000800292000198000002810000000020000020000080400080000000000000000008,
    0xfffffffffffffffffffffffffffffffcffffffcffff7fffffbfffff4cffffbcfffc5fdf7cbebf7f1cdfff2eff7c015f3c2c3f511dc7de2ac73d10074e0e070045c45c8084350500420c000500504200005004001028000404000000000400041000240000000000000000010,
    0xfffffffffffffffffffffffffffffffcffffffcffffbfffff7fffff8cffff7cfffcafefbc7d7fbf2cefff1dffbc02af3c1c3fa22ecbed15cb3e200b8d0d0b008ac8ac40483a0a00810c000a00a0810000a008002014000808000000000800082000180000000000000000020,
    0xfffffffffffffffffffffffffffffffdffffffeffffffffffffffffcdfffffcfffd3ffffe3f7fff0cffff3cfffc178f7c3e9f271ccfcf06cf3c014e0c0c0e110dc0c608c03d0000420c000044c0108000340400000c000400100000004000001020000000000000000000040,
    0xfffffffffffffffffffffffffffffffeffffffdffffffffffffffffcefffffcfffe3ffffd3fbfff0cffff3cfffc2b4fbc3d6f1b2ccfcf09cf3c028d0c0c0d220ec0c904c03e0000810c000088c0204000380800000c000800200000008000002010000000000000000000080,
    0xfffffffffffffffffffffffffffffffbfffff7fffffffffffffffff6fefffbdffbfdfffffdeefff4edfffbcbf7e4df9bdac19fd1c5ffa3e7f5c08161c282648158f74229f2500054e04050001460800061104004608000400004000000044001080000400000000000000100,
    0xfffffffffffffffffffffffffffffff7fffffbfffffffffffffffff9fdfff7eff7fefffffeddfff8defff7c7fbd8ef67e5c26fe2caff53dbfac04292c1419842a4fb8116f1a000a8d080a0002890400092208008904000800008000000088002040000800000000000000200,
    0xfffffffffffffffffffffffffffffff3fffff3fffffdffffffeffff1fcfff3eff3f5dffdf8eeffd4dcffebcff3d0dd1ce0cc17d44df7aac3f7444c01cac00341417500e274400141c20044001011020010100044a00040000040000040004004000800400000000000000400,
    0xfffffffffffffffffffffffffffffff3fffff3fffffeffffffdffff2fcfff3dff3faeffef4ddffe8ecffd7cff3e0ee2cd0cc2be88efb55c3fb888c02c5c0038282ba00d1b8800282c10088002022010020200088500080000080000080008008000400800000000000000800,
    0xfffffffffffffffffffffffffffffffeffffffdffffffffffffffff9effff7efffe7ffffdbfbfff1defff3eefbd1b5fee1e4f5b4dcdffa8dd3d05884a0c88254cd6d284667c0440142c001404910008016400041824040000001000000010044002040000000000000001000,
    0xfffffffffffffffffffffffffffffffdffffffeffffffffffffffff6dffffbdfffdbffffe7f7fff2edfff3ddf7e27afdd2d8fa78eceff54ee3e0a44850c441a8ce9e14899bc0880281c002808620004029800082418080000002000000020088001080000000000000002000,
    0xfffffffffffffffffffffffffffffff7fffffbfffffffffffffffff3fdfff3fff7fcfffffecdfff0fcfff3cff3f4cf6df8c66fc4ccf34bc3f3c0c910c0c016c001f38243f4000001c20000010074002070000040c00040001000000000100004200000000000000000004000,
    0xfffffffffffffffffffffffffffffffbfffff7fffffffffffffffff3fefff3fffbfcfffffdcefff0fcfff3cff3f8cf9ef4c99fc8ccf387c3f3c0c620c0c029c002f34183f8000002c100000200b80010b0000080c00080002000000000200008100000000000000000008000,
    0xfffffffffffffffffffffffffffffffffffffffffffeffffffdffff6fffffbdffffdefffffe7ffe9edffd7eaf7e2dbffd2dbfed096dfe344d991a47ea1a471a048ccd088c240588400488250840c204401800400008001004800008002400000004000000001000000010000,
    0xfffffffffffffffffffffffffffffffffffffffffffdffffffeffff9fffff7effffedfffffdbffd6deffebd5fbd1e7ffe1e7fde069efd388e66258bd5258b25084cce044c180a448008441a0480c108802400800004002008400004001800000008000000002000000020000,
    0xfffffffffffffffffffffffffffffffffffffffffffbfffff7fffff9fffff7effff7fefffbfdfbf6defff9dafbd8fdefe5cee7f0e59f72c195e44e9b9a819b40c06381c260c08161400264800093420190000010800010000060800060000000400000000004000000040000,
    0xfffffffffffffffffffffffffffffffffffffffffff7fffffbfffff6fffffbdffffbfdfff7fef7f9edfff6e5f7e4fedfdacddbf0da6fb1c26ad88d6765426780c09342c190c04292800198400063810260000020400020000090400090000000800000000008000000080000,
    0xfffffffffffffffffffffffffffffffffffffffffffbfffff7fffff7fffffbfbfff7fefffbfefbf3f5fff1f6f5fcfddffe8dd7f0f89fb2c992f4cf6db8466fc0c46343c261c0c910408016c000d38241d0000001800000010064002060000000400000001000000000100000,
    0xfffffffffffffffffffffffffffffffffffffffffff7fffffbfffffbfffff7f7fffbfdfff7fdf7f3fafff2f9fafcfeeffd4eebf0f46f71c661f8cf9e74899fc0c89383c192c0c620804029c000e34182e0000002400000020098001090000000800000002000000000200000,
    0xfffffffffffffffffff7fffffbfffffffffffffffff3fdfff3fff7fcfffffecdfff0fcfff3cff3f4cf6df8c66fc4ccf34bc3f3c0c910c0c016c001f38243f4000001c20000010074002070000040c00040001000000000100004200000000000000000004000000000400000,
    0xfffffffffffffffffffbfffff7fffffffffffffffff3fefff3fffbfcfffffdcefff0fcfff3cff3f8cf9ef4c99fc8ccf387c3f3c0c620c0c029c002f34183f8000002c100000200b80010b0000080c00080002000000000200008100000000000000000008000000000800000,
    0xfffffffffffffffffffffffffffffffffffffffffffffffffffffff5fffffbeefffdffffffeffff8dddff7ccd7d6dfffaad3ffd4cecfebc4cbc1617701e2746049cdd208c640109102409010844ca00441800040008040004804000802400000004000000400000001000000,
    0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffafffff7ddfffeffffffdffff4eeeffbccebe9efff55e3ffe8cdcfd7c8c7c292bb02d1b89086cee104c980206201806020488c500882400080004080008408000401800000008000000800000002000000,
    0xfffffffffffffffffffffffffffffffffffffffffffeffffffdffffdffffffeefffdefffffebffecdfdfdfc9dfd3d7ffa3f7fdd087efe386ed8178f743a9f27048dcf048d24014e08040e110c40c608401c00004008000044801080002400000004000000100000004000000,
    0xfffffffffffffffffffffffffffffffffffffffffffdffffffeffffeffffffddfffedfffffd7ffdcefefefc6efe3ebff53fbfee04bdfd349de42b4fb8356f1b084ecf084e18028d04080d220c80c904802c00008004000088402040001800000008000000200000008000000,
    0xfffffffffffffffffffffffffffffffffffffffffffffffffffffff5fffffbebfff7fffffbfffff2d5fff3d3f5d9fdffe6acf7f1e0fff2e1f0e45e4dd8084b50d06721c260d08504600005804093028190404000800000400061000260000000400000000010000010000000,
    0xfffffffffffffffffffffffffffffffffffffffffffffffffffffffafffff7d7fffbfffff7fffff1eafff3e3fae6feffd95cfbf2d0fff1d2f0d8ad8ee40487a0e09b12c190e04a0890000a408063014260808000400000800092000190000000800000000020000020000000,
    0xfffffffffffffffffffdffffffeffffffffffffffffcdfffffcfffd3ffffe3f7fff0cffff3cfffc178f7c3e9f271ccfcf06cf3c014e0c0c0e110dc0c608c03d0000420c000044c0108000340400000c000400100000004000001020000000000000000000040000040000000,
    0xfffffffffffffffffffeffffffdffffffffffffffffcefffffcfffe3ffffd3fbfff0cffff3cfffc2b4fbc3d6f1b2ccfcf09cf3c028d0c0c0d220ec0c904c03e0000810c000088c0204000380800000c000800200000008000002010000000000000000000080000080000000,
    0xfffffffffffffffffffffffffffffffffffffffffffcffffffcffff9fffff7effff8cffff7cbffcadefbc7d3fbd0c6ffe1c7f9c022f3c183f82248bed118b24200b8c050b000a488c00481a02008108000200808100002008000004000808000000000800002000100000000,
    0xfffffffffffffffffffffffffffffffffffffffffffcffffffcffff6fffffbdffff4cffffbc7ffc5edf7cbe3f7e0c9ffd2cbf6c011f3c243f411847de22471810074c0a070005844c00842501004204000100404200001004000008000404000000000400001000200000000,
    0xfffffffffffffffffffffffffffffffffffffffffff3fffff3fffff6fffffbdffff2fcfff3def3faedfef4dcf7e0ecdfd2cdd3e0ee0c90cc0be88c6b15c263888c0244c00380829200c198800202810008000022010020000080400080000080000080000008000400000000,
    0xfffffffffffffffffffffffffffffffffffffffffff3fffff3fffff9fffff7effff1fcfff3edf3f5defdf8ecfbd0dcefe1cee3d0dd0c60cc07d44c972ac193444c0188c00340416100c264400101420004000011020010000040800040000040000040000004000800000000,
    0xfffffffffffffffffffffffffffffffffffffffffff9fffff7effffeffffffdffff6defffbdffbd9efffe5e7ffe0edffd3cdf7e25abdd2d8ba588cefe546e380a44840c441a04a9e10899a400802814002008420004021800080408080000002000000020008001000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff6fffffbdffffdffffffeffff9edfff7eff7e6dfffdadbffd0deffe3cefbd1a57ee1e475a44cdfda89d340588480c88250856d204665800401428001004810008012400040804040000001000000010004002000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffafffff7ddfffeffffffdffff4eeeffbccebe9efff55e3ffe8cdcfd7c8c7c292bb02d1b89086cee104c980206201806020488c500882400080004080008408000401800000008000000800000002000000004000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff5fffffbeefffdffffffeffff8dddff7ccd7d6dfffaad3ffd4cecfebc4cbc1617701e2746049cdd208c640109102409010844ca00441800040008040004804000802400000004000000400000001000000008000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffeffffffdffffffffffffffffcefffffcfffe3ffffd3fbfff0cffff3cfffc2b4fbc3d6f1b2ccfcf09cf3c028d0c0c0d220ec0c904c03e0000810c000088c0204000380800000c000800200000008000002010000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffdffffffeffffffffffffffffcdfffffcfffd3ffffe3f7fff0cffff3cfffc178f7c3e9f271ccfcf06cf3c014e0c0c0e110dc0c608c03d0000420c000044c0108000340400000c000400100000004000001020000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff6fffffbdffffbfffff7fffff9edfff7eff7e6feffdaddfbf0defff1c7fbd8ad67e5c267a2c8bf52d9b2c04292c0419840a46b810661a00028508020000890400092008000804000800008000000080002040000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff9fffff7effff7fffffbfffff6defffbdffbd9fdffe5eef7f0edfff2cbf7e45e9bdac19b51c47fa1e671c08161c08264805897420992500014a04010000460800061004000408000400004000000040001080000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffbfffff7fffffffffffffffff3fefff3fffbfcfffffdcefff0fcfff3cff3f8cf9ef4c99fc8ccf387c3f3c0c620c0c029c002f34183f8000002c100000200b80010b0000080c00080002000000000200008100000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff7fffffbfffffffffffffffff3fdfff3fff7fcfffffecdfff0fcfff3cff3f4cf6df8c66fc4ccf34bc3f3c0c910c0c016c001f38243f4000001c20000010074002070000040c00040001000000000100004200000000000,
    0xfffffffffffffffffffffffffffffffffffffffffffafffff7d7fffbfffff7fffff1eafff3e3fae6feffd95cfbf2d0fff1d2f0d8ad8ee40487a0e09b12c190e04a0890000a408063014260808000400000800092000190000000800000000020000020000000400000000000,
    0xfffffffffffffffffffffffffffffffffffffffffff5fffffbebfff7fffffbfffff2d5fff3d3f5d9fdffe6acf7f1e0fff2e1f0e45e4dd8084b50d06721c260d08504600005804093028190404000800000400061000260000000400000000010000010000000800000000000] : List ℕ).getD i.val 0
-- END rows.py

private def legal (i j : Idx) : Prop :=
  let p := z i - z j
  p ≠ 0 ∧ v j = v i + p*u i ∧ u j = (1+p)*u i + e (z j)*v j ∧
    a j = mult p (e (z j))*a i

private instance (i j : Idx) : Decidable (legal i j) := by unfold legal; infer_instance

private theorem edge_of {i j : Idx} (h : legal i j) : Edge (vertex i) (vertex j) :=
  ⟨h.1,h.2.1,h.2.2.1,h.2.2.2⟩

set_option maxHeartbeats 1000000 in
private theorem legal_all : ∀ i : Idx, legal i (left i) ∧ legal i (right i) := by
  decide +kernel

set_option maxHeartbeats 1000000 in
private theorem checked : ∀ i : Idx,
    row i % 2^48 = 2^i.val ∧
    row i >>> 48 = (row (left i) ||| row (right i)) % 2^(48*17) ∧
    row i >>> (48*17) = 2^48-1 := by
  decide +kernel

private theorem prepend {s t w : Signed} {n : ℕ} (e : Edge s t) (h : Walk n t w) :
    Walk (n+1) s w := by
  induction h with
  | nil => exact Walk.snoc (.nil _) e
  | snoc _ f ih => exact Walk.snoc (ih e) f

private theorem sound (i j : Idx) (n : ℕ) (hn : n ≤ 17)
    (h : (row i).testBit (48*n+j.val) = true) : Walk n (vertex i) (vertex j) := by
  induction n generalizing i with
  | zero =>
    have e := congrArg (fun m : ℕ => m.testBit j.val) (checked i).1
    simp only [Nat.mul_zero,zero_add] at h
    simp only [Nat.testBit_mod_two_pow,decide_eq_true j.isLt,Bool.true_and,h,
      Nat.testBit_two_pow] at e
    have hi : i = j := Fin.ext (of_decide_eq_true e.symm)
    subst j
    exact .nil _
  | succ n ih =>
    have e := congrArg (fun m : ℕ => m.testBit (48*n+j.val)) (checked i).2.1
    have he : 48*n+j.val < 48*17 := by omega
    simp only [Nat.testBit_shiftRight,Nat.testBit_mod_two_pow,decide_eq_true he,
      Bool.true_and,Nat.testBit_or] at e
    rw [show 48*(n+1)+j.val = 48+(48*n+j.val) by omega,e,Bool.or_eq_true] at h
    rcases h with h | h
    · exact prepend (edge_of (legal_all i).1) (ih _ (by omega) h)
    · exact prepend (edge_of (legal_all i).2) (ih _ (by omega) h)

theorem graph (s t : Signed) : Walk 17 s t := by
  obtain ⟨i,rfl⟩ := covers s
  obtain ⟨j,rfl⟩ := covers t
  apply sound i j 17 le_rfl
  rw [← Nat.testBit_shiftRight,(checked i).2.2,Nat.testBit_two_pow_sub_one]
  exact decide_eq_true j.isLt

theorem recognition {d k j : ℕ} {t : Signed} {Y : Polynomial 𝔽}
    (M : Model d) (hd : 2 ≤ d) (seed : ∃ s, support M 0 s) (hk : 17 ≤ k) :
    Accept (fun _ => True) j t Y ↔ Realizes M k j t Y :=
  universal M hd seed graph hk

end WittCarryAtlas.Binomial.Reverse43

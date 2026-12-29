/-- only the remainder of n matters -/
theorem lift (a b c m : Nat) (hm : 0 < m) (h : ∀ r, r < m → (r ^ a + c * r ^ b) % m = 0) (n : Nat) : (n ^ a + c * n ^ b) % m = 0 := by
  have := h (n % m) (Nat.mod_lt _ hm); simpa [Nat.add_mod, Nat.mul_mod, Nat.pow_mod] using this
theorem t_2_2_1_1 : ∀ n : Nat, (n ^ 2 + 1 * n ^ 1) % 2 = 0 := lift 2 1 1 2 (by decide) (by decide +kernel)
theorem t_6_3_1_5 : ∀ n : Nat, (n ^ 3 + 5 * n ^ 1) % 6 = 0 := lift 3 1 5 6 (by decide) (by decide +kernel)
theorem t_2_3_2_1 : ∀ n : Nat, (n ^ 3 + 1 * n ^ 2) % 2 = 0 := lift 3 2 1 2 (by decide) (by decide +kernel)
theorem t_2_4_1_1 : ∀ n : Nat, (n ^ 4 + 1 * n ^ 1) % 2 = 0 := lift 4 1 1 2 (by decide) (by decide +kernel)
theorem t_12_4_2_11 : ∀ n : Nat, (n ^ 4 + 11 * n ^ 2) % 12 = 0 := lift 4 2 11 12 (by decide) (by decide +kernel)
theorem t_2_4_3_1 : ∀ n : Nat, (n ^ 4 + 1 * n ^ 3) % 2 = 0 := lift 4 3 1 2 (by decide) (by decide +kernel)
theorem t_30_5_1_29 : ∀ n : Nat, (n ^ 5 + 29 * n ^ 1) % 30 = 0 := lift 5 1 29 30 (by decide) (by decide +kernel)
theorem t_2_5_2_1 : ∀ n : Nat, (n ^ 5 + 1 * n ^ 2) % 2 = 0 := lift 5 2 1 2 (by decide) (by decide +kernel)
theorem t_24_5_3_23 : ∀ n : Nat, (n ^ 5 + 23 * n ^ 3) % 24 = 0 := lift 5 3 23 24 (by decide) (by decide +kernel)
theorem t_2_5_4_1 : ∀ n : Nat, (n ^ 5 + 1 * n ^ 4) % 2 = 0 := lift 5 4 1 2 (by decide) (by decide +kernel)
theorem t_2_6_1_1 : ∀ n : Nat, (n ^ 6 + 1 * n ^ 1) % 2 = 0 := lift 6 1 1 2 (by decide) (by decide +kernel)
theorem t_60_6_2_59 : ∀ n : Nat, (n ^ 6 + 59 * n ^ 2) % 60 = 0 := lift 6 2 59 60 (by decide) (by decide +kernel)
theorem t_2_6_3_1 : ∀ n : Nat, (n ^ 6 + 1 * n ^ 3) % 2 = 0 := lift 6 3 1 2 (by decide) (by decide +kernel)
theorem t_24_6_4_23 : ∀ n : Nat, (n ^ 6 + 23 * n ^ 4) % 24 = 0 := lift 6 4 23 24 (by decide) (by decide +kernel)
theorem t_2_6_5_1 : ∀ n : Nat, (n ^ 6 + 1 * n ^ 5) % 2 = 0 := lift 6 5 1 2 (by decide) (by decide +kernel)
theorem t_42_7_1_41 : ∀ n : Nat, (n ^ 7 + 41 * n ^ 1) % 42 = 0 := lift 7 1 41 42 (by decide) (by decide +kernel)
theorem t_2_7_2_1 : ∀ n : Nat, (n ^ 7 + 1 * n ^ 2) % 2 = 0 := lift 7 2 1 2 (by decide) (by decide +kernel)
theorem t_120_7_3_119 : ∀ n : Nat, (n ^ 7 + 119 * n ^ 3) % 120 = 0 := lift 7 3 119 120 (by decide) (by decide +kernel)
theorem t_2_7_4_1 : ∀ n : Nat, (n ^ 7 + 1 * n ^ 4) % 2 = 0 := lift 7 4 1 2 (by decide) (by decide +kernel)
theorem t_24_7_5_23 : ∀ n : Nat, (n ^ 7 + 23 * n ^ 5) % 24 = 0 := lift 7 5 23 24 (by decide) (by decide +kernel)
theorem t_2_7_6_1 : ∀ n : Nat, (n ^ 7 + 1 * n ^ 6) % 2 = 0 := lift 7 6 1 2 (by decide) (by decide +kernel)
theorem t_2_8_1_1 : ∀ n : Nat, (n ^ 8 + 1 * n ^ 1) % 2 = 0 := lift 8 1 1 2 (by decide) (by decide +kernel)
theorem t_252_8_2_251 : ∀ n : Nat, (n ^ 8 + 251 * n ^ 2) % 252 = 0 := lift 8 2 251 252 (by decide) (by decide +kernel)
theorem t_2_8_3_1 : ∀ n : Nat, (n ^ 8 + 1 * n ^ 3) % 2 = 0 := lift 8 3 1 2 (by decide) (by decide +kernel)
theorem t_240_8_4_239 : ∀ n : Nat, (n ^ 8 + 239 * n ^ 4) % 240 = 0 := lift 8 4 239 240 (by decide) (by decide +kernel)
theorem t_2_8_5_1 : ∀ n : Nat, (n ^ 8 + 1 * n ^ 5) % 2 = 0 := lift 8 5 1 2 (by decide) (by decide +kernel)
theorem t_24_8_6_23 : ∀ n : Nat, (n ^ 8 + 23 * n ^ 6) % 24 = 0 := lift 8 6 23 24 (by decide) (by decide +kernel)
theorem t_2_8_7_1 : ∀ n : Nat, (n ^ 8 + 1 * n ^ 7) % 2 = 0 := lift 8 7 1 2 (by decide) (by decide +kernel)
theorem t_30_9_1_29 : ∀ n : Nat, (n ^ 9 + 29 * n ^ 1) % 30 = 0 := lift 9 1 29 30 (by decide) (by decide +kernel)
theorem t_2_9_2_1 : ∀ n : Nat, (n ^ 9 + 1 * n ^ 2) % 2 = 0 := lift 9 2 1 2 (by decide) (by decide +kernel)
theorem t_72_9_3_71 : ∀ n : Nat, (n ^ 9 + 71 * n ^ 3) % 72 = 0 := lift 9 3 71 72 (by decide) (by decide +kernel)
theorem t_168_9_3_167 : ∀ n : Nat, (n ^ 9 + 167 * n ^ 3) % 168 = 0 := lift 9 3 167 168 (by decide) (by decide +kernel)
theorem t_252_9_3_251 : ∀ n : Nat, (n ^ 9 + 251 * n ^ 3) % 252 = 0 := lift 9 3 251 252 (by decide) (by decide +kernel)
theorem t_2_9_4_1 : ∀ n : Nat, (n ^ 9 + 1 * n ^ 4) % 2 = 0 := lift 9 4 1 2 (by decide) (by decide +kernel)
theorem t_240_9_5_239 : ∀ n : Nat, (n ^ 9 + 239 * n ^ 5) % 240 = 0 := lift 9 5 239 240 (by decide) (by decide +kernel)
theorem t_2_9_6_1 : ∀ n : Nat, (n ^ 9 + 1 * n ^ 6) % 2 = 0 := lift 9 6 1 2 (by decide) (by decide +kernel)
theorem t_24_9_7_23 : ∀ n : Nat, (n ^ 9 + 23 * n ^ 7) % 24 = 0 := lift 9 7 23 24 (by decide) (by decide +kernel)
theorem t_2_9_8_1 : ∀ n : Nat, (n ^ 9 + 1 * n ^ 8) % 2 = 0 := lift 9 8 1 2 (by decide) (by decide +kernel)
theorem t_2_10_1_1 : ∀ n : Nat, (n ^ 10 + 1 * n ^ 1) % 2 = 0 := lift 10 1 1 2 (by decide) (by decide +kernel)
theorem t_60_10_2_59 : ∀ n : Nat, (n ^ 10 + 59 * n ^ 2) % 60 = 0 := lift 10 2 59 60 (by decide) (by decide +kernel)
theorem t_2_10_3_1 : ∀ n : Nat, (n ^ 10 + 1 * n ^ 3) % 2 = 0 := lift 10 3 1 2 (by decide) (by decide +kernel)
theorem t_72_10_4_71 : ∀ n : Nat, (n ^ 10 + 71 * n ^ 4) % 72 = 0 := lift 10 4 71 72 (by decide) (by decide +kernel)
theorem t_168_10_4_167 : ∀ n : Nat, (n ^ 10 + 167 * n ^ 4) % 168 = 0 := lift 10 4 167 168 (by decide) (by decide +kernel)
theorem t_252_10_4_251 : ∀ n : Nat, (n ^ 10 + 251 * n ^ 4) % 252 = 0 := lift 10 4 251 252 (by decide) (by decide +kernel)
theorem t_2_10_5_1 : ∀ n : Nat, (n ^ 10 + 1 * n ^ 5) % 2 = 0 := lift 10 5 1 2 (by decide) (by decide +kernel)
theorem t_240_10_6_239 : ∀ n : Nat, (n ^ 10 + 239 * n ^ 6) % 240 = 0 := lift 10 6 239 240 (by decide) (by decide +kernel)
theorem t_2_10_7_1 : ∀ n : Nat, (n ^ 10 + 1 * n ^ 7) % 2 = 0 := lift 10 7 1 2 (by decide) (by decide +kernel)
theorem t_24_10_8_23 : ∀ n : Nat, (n ^ 10 + 23 * n ^ 8) % 24 = 0 := lift 10 8 23 24 (by decide) (by decide +kernel)
theorem t_2_10_9_1 : ∀ n : Nat, (n ^ 10 + 1 * n ^ 9) % 2 = 0 := lift 10 9 1 2 (by decide) (by decide +kernel)
theorem t_66_11_1_65 : ∀ n : Nat, (n ^ 11 + 65 * n ^ 1) % 66 = 0 := lift 11 1 65 66 (by decide) (by decide +kernel)
theorem t_2_11_2_1 : ∀ n : Nat, (n ^ 11 + 1 * n ^ 2) % 2 = 0 := lift 11 2 1 2 (by decide) (by decide +kernel)
theorem t_120_11_3_119 : ∀ n : Nat, (n ^ 11 + 119 * n ^ 3) % 120 = 0 := lift 11 3 119 120 (by decide) (by decide +kernel)
theorem t_2_11_4_1 : ∀ n : Nat, (n ^ 11 + 1 * n ^ 4) % 2 = 0 := lift 11 4 1 2 (by decide) (by decide +kernel)
theorem t_72_11_5_71 : ∀ n : Nat, (n ^ 11 + 71 * n ^ 5) % 72 = 0 := lift 11 5 71 72 (by decide) (by decide +kernel)
theorem t_168_11_5_167 : ∀ n : Nat, (n ^ 11 + 167 * n ^ 5) % 168 = 0 := lift 11 5 167 168 (by decide) (by decide +kernel)
theorem t_252_11_5_251 : ∀ n : Nat, (n ^ 11 + 251 * n ^ 5) % 252 = 0 := lift 11 5 251 252 (by decide) (by decide +kernel)
theorem t_2_11_6_1 : ∀ n : Nat, (n ^ 11 + 1 * n ^ 6) % 2 = 0 := lift 11 6 1 2 (by decide) (by decide +kernel)
theorem t_240_11_7_239 : ∀ n : Nat, (n ^ 11 + 239 * n ^ 7) % 240 = 0 := lift 11 7 239 240 (by decide) (by decide +kernel)
theorem t_2_11_8_1 : ∀ n : Nat, (n ^ 11 + 1 * n ^ 8) % 2 = 0 := lift 11 8 1 2 (by decide) (by decide +kernel)
theorem t_24_11_9_23 : ∀ n : Nat, (n ^ 11 + 23 * n ^ 9) % 24 = 0 := lift 11 9 23 24 (by decide) (by decide +kernel)
theorem t_2_11_10_1 : ∀ n : Nat, (n ^ 11 + 1 * n ^ 10) % 2 = 0 := lift 11 10 1 2 (by decide) (by decide +kernel)
theorem t_2_12_1_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 1) % 2 = 0 := lift 12 1 1 2 (by decide) (by decide +kernel)
theorem t_132_12_2_131 : ∀ n : Nat, (n ^ 12 + 131 * n ^ 2) % 132 = 0 := lift 12 2 131 132 (by decide) (by decide +kernel)
theorem t_2_12_3_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 3) % 2 = 0 := lift 12 3 1 2 (by decide) (by decide +kernel)
theorem t_240_12_4_239 : ∀ n : Nat, (n ^ 12 + 239 * n ^ 4) % 240 = 0 := lift 12 4 239 240 (by decide) (by decide +kernel)
theorem t_2_12_5_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 5) % 2 = 0 := lift 12 5 1 2 (by decide) (by decide +kernel)
theorem t_72_12_6_71 : ∀ n : Nat, (n ^ 12 + 71 * n ^ 6) % 72 = 0 := lift 12 6 71 72 (by decide) (by decide +kernel)
theorem t_168_12_6_167 : ∀ n : Nat, (n ^ 12 + 167 * n ^ 6) % 168 = 0 := lift 12 6 167 168 (by decide) (by decide +kernel)
theorem t_252_12_6_251 : ∀ n : Nat, (n ^ 12 + 251 * n ^ 6) % 252 = 0 := lift 12 6 251 252 (by decide) (by decide +kernel)
theorem t_2_12_7_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 7) % 2 = 0 := lift 12 7 1 2 (by decide) (by decide +kernel)
theorem t_240_12_8_239 : ∀ n : Nat, (n ^ 12 + 239 * n ^ 8) % 240 = 0 := lift 12 8 239 240 (by decide) (by decide +kernel)
theorem t_2_12_9_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 9) % 2 = 0 := lift 12 9 1 2 (by decide) (by decide +kernel)
theorem t_24_12_10_23 : ∀ n : Nat, (n ^ 12 + 23 * n ^ 10) % 24 = 0 := lift 12 10 23 24 (by decide) (by decide +kernel)
theorem t_2_12_11_1 : ∀ n : Nat, (n ^ 12 + 1 * n ^ 11) % 2 = 0 := lift 12 11 1 2 (by decide) (by decide +kernel)
theorem t_182_13_1_181 : ∀ n : Nat, (n ^ 13 + 181 * n ^ 1) % 182 = 0 := lift 13 1 181 182 (by decide) (by decide +kernel)
theorem t_210_13_1_209 : ∀ n : Nat, (n ^ 13 + 209 * n ^ 1) % 210 = 0 := lift 13 1 209 210 (by decide) (by decide +kernel)
theorem t_273_13_1_272 : ∀ n : Nat, (n ^ 13 + 272 * n ^ 1) % 273 = 0 := lift 13 1 272 273 (by decide) (by decide +kernel)
theorem t_390_13_1_389 : ∀ n : Nat, (n ^ 13 + 389 * n ^ 1) % 390 = 0 := lift 13 1 389 390 (by decide) (by decide +kernel)
theorem t_2_13_2_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 2) % 2 = 0 := lift 13 2 1 2 (by decide) (by decide +kernel)
theorem t_264_13_3_263 : ∀ n : Nat, (n ^ 13 + 263 * n ^ 3) % 264 = 0 := lift 13 3 263 264 (by decide) (by decide +kernel)
theorem t_2_13_4_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 4) % 2 = 0 := lift 13 4 1 2 (by decide) (by decide +kernel)
theorem t_96_13_5_95 : ∀ n : Nat, (n ^ 13 + 95 * n ^ 5) % 96 = 0 := lift 13 5 95 96 (by decide) (by decide +kernel)
theorem t_160_13_5_159 : ∀ n : Nat, (n ^ 13 + 159 * n ^ 5) % 160 = 0 := lift 13 5 159 160 (by decide) (by decide +kernel)
theorem t_240_13_5_239 : ∀ n : Nat, (n ^ 13 + 239 * n ^ 5) % 240 = 0 := lift 13 5 239 240 (by decide) (by decide +kernel)
theorem t_2_13_6_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 6) % 2 = 0 := lift 13 6 1 2 (by decide) (by decide +kernel)
theorem t_72_13_7_71 : ∀ n : Nat, (n ^ 13 + 71 * n ^ 7) % 72 = 0 := lift 13 7 71 72 (by decide) (by decide +kernel)
theorem t_168_13_7_167 : ∀ n : Nat, (n ^ 13 + 167 * n ^ 7) % 168 = 0 := lift 13 7 167 168 (by decide) (by decide +kernel)
theorem t_252_13_7_251 : ∀ n : Nat, (n ^ 13 + 251 * n ^ 7) % 252 = 0 := lift 13 7 251 252 (by decide) (by decide +kernel)
theorem t_2_13_8_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 8) % 2 = 0 := lift 13 8 1 2 (by decide) (by decide +kernel)
theorem t_240_13_9_239 : ∀ n : Nat, (n ^ 13 + 239 * n ^ 9) % 240 = 0 := lift 13 9 239 240 (by decide) (by decide +kernel)
theorem t_2_13_10_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 10) % 2 = 0 := lift 13 10 1 2 (by decide) (by decide +kernel)
theorem t_24_13_11_23 : ∀ n : Nat, (n ^ 13 + 23 * n ^ 11) % 24 = 0 := lift 13 11 23 24 (by decide) (by decide +kernel)
theorem t_2_13_12_1 : ∀ n : Nat, (n ^ 13 + 1 * n ^ 12) % 2 = 0 := lift 13 12 1 2 (by decide) (by decide +kernel)
#print axioms t_2_2_1_1
#print axioms t_6_3_1_5
#print axioms t_2_3_2_1
#print axioms t_2_4_1_1
#print axioms t_12_4_2_11
#print axioms t_2_4_3_1
#print axioms t_30_5_1_29
#print axioms t_2_5_2_1
#print axioms t_24_5_3_23
#print axioms t_2_5_4_1
#print axioms t_2_6_1_1
#print axioms t_60_6_2_59
#print axioms t_2_6_3_1
#print axioms t_24_6_4_23
#print axioms t_2_6_5_1
#print axioms t_42_7_1_41
#print axioms t_2_7_2_1
#print axioms t_120_7_3_119
#print axioms t_2_7_4_1
#print axioms t_24_7_5_23
#print axioms t_2_7_6_1
#print axioms t_2_8_1_1
#print axioms t_252_8_2_251
#print axioms t_2_8_3_1
#print axioms t_240_8_4_239
#print axioms t_2_8_5_1
#print axioms t_24_8_6_23
#print axioms t_2_8_7_1
#print axioms t_30_9_1_29
#print axioms t_2_9_2_1
#print axioms t_72_9_3_71
#print axioms t_168_9_3_167
#print axioms t_252_9_3_251
#print axioms t_2_9_4_1
#print axioms t_240_9_5_239
#print axioms t_2_9_6_1
#print axioms t_24_9_7_23
#print axioms t_2_9_8_1
#print axioms t_2_10_1_1
#print axioms t_60_10_2_59
#print axioms t_2_10_3_1
#print axioms t_72_10_4_71
#print axioms t_168_10_4_167
#print axioms t_252_10_4_251
#print axioms t_2_10_5_1
#print axioms t_240_10_6_239
#print axioms t_2_10_7_1
#print axioms t_24_10_8_23
#print axioms t_2_10_9_1
#print axioms t_66_11_1_65
#print axioms t_2_11_2_1
#print axioms t_120_11_3_119
#print axioms t_2_11_4_1
#print axioms t_72_11_5_71
#print axioms t_168_11_5_167
#print axioms t_252_11_5_251
#print axioms t_2_11_6_1
#print axioms t_240_11_7_239
#print axioms t_2_11_8_1
#print axioms t_24_11_9_23
#print axioms t_2_11_10_1
#print axioms t_2_12_1_1
#print axioms t_132_12_2_131
#print axioms t_2_12_3_1
#print axioms t_240_12_4_239
#print axioms t_2_12_5_1
#print axioms t_72_12_6_71
#print axioms t_168_12_6_167
#print axioms t_252_12_6_251
#print axioms t_2_12_7_1
#print axioms t_240_12_8_239
#print axioms t_2_12_9_1
#print axioms t_24_12_10_23
#print axioms t_2_12_11_1
#print axioms t_182_13_1_181
#print axioms t_210_13_1_209
#print axioms t_273_13_1_272
#print axioms t_390_13_1_389
#print axioms t_2_13_2_1
#print axioms t_264_13_3_263
#print axioms t_2_13_4_1
#print axioms t_96_13_5_95
#print axioms t_160_13_5_159
#print axioms t_240_13_5_239
#print axioms t_2_13_6_1
#print axioms t_72_13_7_71
#print axioms t_168_13_7_167
#print axioms t_252_13_7_251
#print axioms t_2_13_8_1
#print axioms t_240_13_9_239
#print axioms t_2_13_10_1
#print axioms t_24_13_11_23
#print axioms t_2_13_12_1

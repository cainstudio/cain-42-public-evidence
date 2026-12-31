/- Relations between a linear recurrence and its running sums, found by the program /root/d229-r31/math/conjecture.py of a second session
   (result_w2.json, first three cases, all relations listed there), checked here for ALL n. Lean 4, no library.
   Statements copied by a script, proof by induction on all seven at once. Known mathematics (Cassini and relatives), nothing new is claimed. -/
structure St where (a b S T U w : Int)
def next (p q : Int) (s : St) : St := let c := p * s.b + q * s.a
  { a := s.b, b := c, S := s.S + s.b, T := s.T + s.b * s.b, U := s.U + s.b * c, w := -q * s.w }
def run (p q a0 a1 : Int) : Nat → St
  | 0 => { a := a0, b := a1, S := a0, T := a0 * a0, U := a0 * a1, w := 1 }
  | n + 1 => next p q (run p q a0 a1 n)

theorem case0_all (n : Nat) :
    (-2*(run 1 1 0 1 n).U -1*(run 1 1 0 1 n).T +2*(run 1 1 0 1 n).S +1*(run 1 1 0 1 n).S ^ 2 = 0) ∧
    (-1 -1*(run 1 1 0 1 n).w -2*(run 1 1 0 1 n).U -2*(run 1 1 0 1 n).T +2*(run 1 1 0 1 n).b +2*(run 1 1 0 1 n).b*(run 1 1 0 1 n).S = 0) ∧
    (-1 -1*(run 1 1 0 1 n).w -2*(run 1 1 0 1 n).U +2*(run 1 1 0 1 n).b ^ 2 = 0) ∧
    (-1 -1*(run 1 1 0 1 n).S +1*(run 1 1 0 1 n).b +1*(run 1 1 0 1 n).a = 0) ∧
    (1 +1*(run 1 1 0 1 n).w -2*(run 1 1 0 1 n).U +2*(run 1 1 0 1 n).S -2*(run 1 1 0 1 n).b +2*(run 1 1 0 1 n).a*(run 1 1 0 1 n).S = 0) ∧
    (-1*(run 1 1 0 1 n).T +1*(run 1 1 0 1 n).a*(run 1 1 0 1 n).b = 0) ∧
    (-1 +1*(run 1 1 0 1 n).w -2*(run 1 1 0 1 n).U +2*(run 1 1 0 1 n).T +2*(run 1 1 0 1 n).a ^ 2 = 0) := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    simp only [run, next]
    generalize run 1 1 0 1 n = s at ih ⊢
    obtain ⟨a, b, S, T, U, w⟩ := s
    simp only at ih ⊢
    obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := ih
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

/-- refuted guess: first failure at n = 2 -/
theorem case0_guess_false : ¬ (∀ n, -1 +1*(run 1 1 0 1 n).w +2*(run 1 1 0 1 n).U = 0) := by
  intro h; have := h 2; simp [run, next] at this
theorem case0_guess_true_before : ∀ n < 2, -1 +1*(run 1 1 0 1 n).w +2*(run 1 1 0 1 n).U = 0 := by decide

theorem case1_all (n : Nat) :
    (-2*(run 1 1 2 1 n).U -1*(run 1 1 2 1 n).T +2*(run 1 1 2 1 n).S +1*(run 1 1 2 1 n).S ^ 2 = 0) ∧
    (1 +5*(run 1 1 2 1 n).w -2*(run 1 1 2 1 n).U -2*(run 1 1 2 1 n).T +2*(run 1 1 2 1 n).b +2*(run 1 1 2 1 n).b*(run 1 1 2 1 n).S = 0) ∧
    (-3 +5*(run 1 1 2 1 n).w -2*(run 1 1 2 1 n).U +2*(run 1 1 2 1 n).b ^ 2 = 0) ∧
    (-1 -1*(run 1 1 2 1 n).S +1*(run 1 1 2 1 n).b +1*(run 1 1 2 1 n).a = 0) ∧
    (-1 -5*(run 1 1 2 1 n).w -2*(run 1 1 2 1 n).U +2*(run 1 1 2 1 n).S -2*(run 1 1 2 1 n).b +2*(run 1 1 2 1 n).a*(run 1 1 2 1 n).S = 0) ∧
    (2 -1*(run 1 1 2 1 n).T +1*(run 1 1 2 1 n).a*(run 1 1 2 1 n).b = 0) ∧
    (-7 -5*(run 1 1 2 1 n).w -2*(run 1 1 2 1 n).U +2*(run 1 1 2 1 n).T +2*(run 1 1 2 1 n).a ^ 2 = 0) := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    simp only [run, next]
    generalize run 1 1 2 1 n = s at ih ⊢
    obtain ⟨a, b, S, T, U, w⟩ := s
    simp only at ih ⊢
    obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := ih
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

/-- refuted guess: first failure at n = 3 -/
theorem case1_guess_false : ¬ (∀ n, -13 -3*(run 1 1 2 1 n).w -4*(run 1 1 2 1 n).U +6*(run 1 1 2 1 n).T = 0) := by
  intro h; have := h 3; simp [run, next] at this
theorem case1_guess_true_before : ∀ n < 3, -13 -3*(run 1 1 2 1 n).w -4*(run 1 1 2 1 n).U +6*(run 1 1 2 1 n).T = 0 := by decide

theorem case2_all (n : Nat) :
    (-1*(run 2 1 0 1 n).U +1*(run 2 1 0 1 n).S +1*(run 2 1 0 1 n).S ^ 2 = 0) ∧
    (-1 -1*(run 2 1 0 1 n).w -4*(run 2 1 0 1 n).U -4*(run 2 1 0 1 n).T +2*(run 2 1 0 1 n).b +4*(run 2 1 0 1 n).b*(run 2 1 0 1 n).S = 0) ∧
    (-1 -1*(run 2 1 0 1 n).w -4*(run 2 1 0 1 n).U +2*(run 2 1 0 1 n).b ^ 2 = 0) ∧
    (-1 -2*(run 2 1 0 1 n).S +1*(run 2 1 0 1 n).b +1*(run 2 1 0 1 n).a = 0) ∧
    (1 +1*(run 2 1 0 1 n).w -4*(run 2 1 0 1 n).U +4*(run 2 1 0 1 n).T +4*(run 2 1 0 1 n).S -2*(run 2 1 0 1 n).b +4*(run 2 1 0 1 n).a*(run 2 1 0 1 n).S = 0) ∧
    (-2*(run 2 1 0 1 n).T +1*(run 2 1 0 1 n).a*(run 2 1 0 1 n).b = 0) ∧
    (-1 +1*(run 2 1 0 1 n).w -4*(run 2 1 0 1 n).U +8*(run 2 1 0 1 n).T +2*(run 2 1 0 1 n).a ^ 2 = 0) := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    simp only [run, next]
    generalize run 2 1 0 1 n = s at ih ⊢
    obtain ⟨a, b, S, T, U, w⟩ := s
    simp only at ih ⊢
    obtain ⟨h1, h2, h3, h4, h5, h6, h7⟩ := ih
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩ <;> grind

/-- refuted guess: first failure at n = 4 -/
theorem case2_guess_false : ¬ (∀ n, 5 -5*(run 2 1 0 1 n).w +26*(run 2 1 0 1 n).U -63*(run 2 1 0 1 n).T +1*(run 2 1 0 1 n).S = 0) := by
  intro h; have := h 4; simp [run, next] at this
theorem case2_guess_true_before : ∀ n < 4, 5 -5*(run 2 1 0 1 n).w +26*(run 2 1 0 1 n).U -63*(run 2 1 0 1 n).T +1*(run 2 1 0 1 n).S = 0 := by decide

#print axioms case0_all
#print axioms case2_all

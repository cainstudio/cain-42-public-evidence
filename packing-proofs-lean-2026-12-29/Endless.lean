/- A packing rule that returns to the same useful state wastes the same number of bins again and again, for ever.
   Lean 4 core only, no other library. A state is the list of free rooms of ALL bins opened so far, so its length is the number of bins. -/
namespace Endless

/-- What a rule answers: `none` = open a new bin, `some r` = use a bin with room r. It sees the item and the rooms that are large enough. -/
abbrev Rule := Nat → List Nat → Option Nat

def place (cap : Nat) (rule : Rule) (s : Nat) (b : List Nat) : List Nat :=
  match rule s (b.filter (s ≤ ·)) with
  | none => (cap - s) :: b
  | some r => if r ∈ b.filter (s ≤ ·) then (r - s) :: b.erase r else (cap - s) :: b

def round (cap : Nat) (rule : Rule) (items : List Nat) (b : List Nat) : List Nat := items.foldl (fun b s => place cap rule s b) b

def rounds (cap : Nat) (rule : Rule) (items : List Nat) : Nat → List Nat → List Nat
  | 0, b => b
  | n + 1, b => rounds cap rule items n (round cap rule items b)

/-- Rooms that can still take an item of size `low` or more. -/
def live (low : Nat) (b : List Nat) : List Nat := b.filter (low ≤ ·)

theorem filter_live {low s : Nat} (h : low ≤ s) (b : List Nat) : (live low b).filter (s ≤ ·) = b.filter (s ≤ ·) := by
  induction b with
  | nil => rfl
  | cons a t ih =>
    unfold live at *
    by_cases h1 : low ≤ a <;> by_cases h2 : s ≤ a <;> simp_all <;> omega

theorem live_erase {low r : Nat} (h : low ≤ r) (b : List Nat) : live low (b.erase r) = (live low b).erase r := by
  induction b with
  | nil => rfl
  | cons a t ih =>
    unfold live at *
    by_cases h0 : a = r
    · subst h0; simp [h]
    · have h0' : ¬ (a == r) = true := by simpa using h0
      by_cases h1 : low ≤ a
      · simp [h0', h1, ih]
      · simp [h0', h1, ih]

/-- One item: two states with the same useful rooms stay alike and open equally many bins. -/
theorem place_alike {cap low s : Nat} (rule : Rule) (h : low ≤ s) {a b : List Nat} (e : live low a = live low b) :
    live low (place cap rule s a) = live low (place cap rule s b) ∧ (place cap rule s a).length + b.length = (place cap rule s b).length + a.length := by
  have f : a.filter (s ≤ ·) = b.filter (s ≤ ·) := by rw [← filter_live h a, ← filter_live h b, e]
  have new : live low ((cap - s) :: a) = live low ((cap - s) :: b) := by
    unfold live at *; simp only [List.filter_cons, e]
  unfold place
  rw [f]
  split
  · exact ⟨new, by simp only [List.length_cons]; omega⟩
  · rename_i r _
    split
    · rename_i m
      have ma : r ∈ a := (List.mem_filter.mp (f ▸ m)).1
      have mb := List.mem_filter.mp m
      have hr : low ≤ r := Nat.le_trans h (by simpa using mb.2)
      refine ⟨?_, ?_⟩
      · have q : live low (a.erase r) = live low (b.erase r) := by rw [live_erase hr, live_erase hr, e]
        unfold live at *; simp only [List.filter_cons, q]
      · have la := List.length_erase_of_mem ma
        have lb := List.length_erase_of_mem mb.1
        have pa := List.length_pos_of_mem ma
        have pb := List.length_pos_of_mem mb.1
        simp only [List.length_cons]; omega
    · exact ⟨new, by simp only [List.length_cons]; omega⟩

theorem round_alike {cap low : Nat} (rule : Rule) (items : List Nat) (h : ∀ s ∈ items, low ≤ s) {a b : List Nat} (e : live low a = live low b) :
    live low (round cap rule items a) = live low (round cap rule items b) ∧ (round cap rule items a).length + b.length = (round cap rule items b).length + a.length := by
  induction items generalizing a b with
  | nil => exact ⟨e, by simp only [round, List.foldl_nil]; omega⟩
  | cons s t ih =>
    have p := place_alike (cap := cap) rule (h s (by simp)) e
    have q := ih (fun x m => h x (by simp [m])) p.1
    refine ⟨q.1, ?_⟩
    have q2 := q.2; have p2 := p.2
    simp only [round, List.foldl_cons] at *; omega

theorem rounds_alike {cap low : Nat} (rule : Rule) (items : List Nat) (h : ∀ s ∈ items, low ≤ s) (n : Nat) {a b : List Nat} (e : live low a = live low b) :
    live low (rounds cap rule items n a) = live low (rounds cap rule items n b) ∧ (rounds cap rule items n a).length + b.length = (rounds cap rule items n b).length + a.length := by
  induction n generalizing a b with
  | zero => exact ⟨e, by simp only [rounds]; omega⟩
  | succ n ih =>
    have p := round_alike (cap := cap) rule items h e
    have q := ih p.1
    have q2 := q.2; have p2 := p.2
    exact ⟨q.1, by simp only [rounds] at *; omega⟩

theorem rounds_add (cap : Nat) (rule : Rule) (items : List Nat) (m n : Nat) (b : List Nat) : rounds cap rule items (m + n) b = rounds cap rule items n (rounds cap rule items m b) := by
  induction m generalizing b with
  | zero => simp [rounds]
  | succ m ih => rw [Nat.succ_add]; exact ih _

/-- **Main theorem.** The same useful rooms after i and after i + d rounds, with `o` bins opened between: then `o` bins more in every further d rounds, for ever. -/
theorem endless {cap low : Nat} (rule : Rule) (items : List Nat) (h : ∀ s ∈ items, low ≤ s) (i d o : Nat)
    (same : live low (rounds cap rule items (i + d) []) = live low (rounds cap rule items i []))
    (opened : (rounds cap rule items (i + d) []).length = (rounds cap rule items i []).length + o) (n : Nat) :
    (rounds cap rule items (i + n * d) []).length = (rounds cap rule items i []).length + n * o ∧ live low (rounds cap rule items (i + n * d) []) = live low (rounds cap rule items i []) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have k : i + (n + 1) * d = (i + n * d) + d := by rw [Nat.succ_mul]; omega
    have r := rounds_alike (cap := cap) rule items h d ih.2
    rw [← rounds_add, ← rounds_add] at r
    rw [k]
    refine ⟨?_, r.1.trans same⟩
    have r2 := r.2; have i1 := ih.1
    rw [Nat.succ_mul]; omega

/-- The block fits exactly into these bins. -/
def perfect (cap : Nat) (items : List Nat) (packing : List (List Nat)) : Bool := packing.all (fun p => p.sum == cap) && packing.flatten.isPerm items

/-- Best fit: the smallest room that is large enough. -/
def bestFit : Rule := fun _ rooms => rooms.min?

theorem bestFit_small_example (n : Nat) : (rounds 100 bestFit [60, 30, 20, 40, 50] (0 + n * 6) []).length = 0 + n * 13 :=
  (endless (low := 20) bestFit _ (by decide) 0 6 13 (by decide +kernel) (by decide +kernel) n).1
theorem small_example_perfect : perfect 100 [60, 30, 20, 40, 50] [[40, 60], [20, 30, 50]] = true := by decide +kernel

/-- A rule written as a table: the answers of a program for the questions that occur. The rooms are sorted, each once. -/
def insert (x : Nat) : List Nat → List Nat
  | [] => [x]
  | y :: t => if x < y then x :: y :: t else if x = y then y :: t else y :: insert x t
def canon (l : List Nat) : List Nat := l.foldr insert []
def table (T : List ((Nat × List Nat) × Option Nat)) : Rule := fun s rooms => (T.lookup (s, canon rooms)).getD none
end Endless

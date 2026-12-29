/- Two small models, checked by Lean's kernel. They speak about these MODELS, not about the C program or MCPGate itself. -/

namespace Packing
/-- open and closed bins as a list of fill heights; `choose` is ANY rule: it names a position, or none for a new bin -/
def place (cap s : Nat) : List Nat → Nat → List Nat
  | [], _ => [s]
  | h :: t, 0 => if h + s ≤ cap then (h + s) :: t else s :: h :: t
  | h :: t, i + 1 => h :: place cap s t i

def run (cap : Nat) (choose : List Nat → Nat → Nat) : List Nat → List Nat → List Nat
  | bins, [] => bins
  | bins, s :: rest => run cap choose (place cap s bins (choose bins s)) rest

theorem place_fits (cap s : Nat) (hs : s ≤ cap) : ∀ (b : List Nat) (i : Nat), (∀ h ∈ b, h ≤ cap) → ∀ h ∈ place cap s b i, h ≤ cap
  | [], _, _ => by intro h m; simp [place] at m; omega
  | a :: t, 0, H => by
      intro h m; unfold place at m; split at m
      · simp at m; rcases m with m | m
        · omega
        · exact H h (by simp [m])
      · simp at m; rcases m with m | m | m
        · omega
        · exact H h (by simp [m])
        · exact H h (by simp [m])
  | a :: t, i + 1, H => by
      intro h m; simp [place] at m; rcases m with m | m
      · exact H h (by simp [m])
      · exact place_fits cap s hs t i (fun x hx => H x (by simp [hx])) h m

theorem place_sum (cap s : Nat) : ∀ (b : List Nat) (i : Nat), (place cap s b i).sum = b.sum + s
  | [], _ => by simp [place]
  | a :: t, 0 => by unfold place; split <;> simp <;> omega
  | a :: t, i + 1 => by simp [place, place_sum cap s t i]; omega

/-- whatever the rule answers, no bin is ever overfilled -/
theorem never_overfilled (cap : Nat) (choose : List Nat → Nat → Nat) : ∀ (items bins : List Nat), (∀ s ∈ items, s ≤ cap) → (∀ h ∈ bins, h ≤ cap) → ∀ h ∈ run cap choose bins items, h ≤ cap
  | [], _, _, B => B
  | s :: r, b, I, B => never_overfilled cap choose r _ (fun x hx => I x (by simp [hx])) (place_fits cap s (I s (by simp)) b _ B)

/-- nothing is lost or invented -/
theorem nothing_lost (cap : Nat) (choose : List Nat → Nat → Nat) : ∀ (items bins : List Nat), (run cap choose bins items).sum = bins.sum + items.sum
  | [], b => by simp [run]
  | s :: r, b => by simp [run, nothing_lost cap choose r, place_sum]; omega

theorem sum_le (cap : Nat) : ∀ l : List Nat, (∀ h ∈ l, h ≤ cap) → l.sum ≤ cap * l.length
  | [], _ => by simp
  | a :: t, H => by
      have h1 := H a (by simp); have h2 := sum_le cap t (fun x hx => H x (by simp [hx]))
      simp [Nat.mul_add]; omega

/-- so no rule can use fewer bins than the total size allows: the lower bound used in every report here -/
theorem least_bins (cap : Nat) (choose : List Nat → Nat → Nat) (items : List Nat) (I : ∀ s ∈ items, s ≤ cap) : items.sum ≤ cap * (run cap choose [] items).length := by
  have h := sum_le cap _ (never_overfilled cap choose items [] I (by simp)); rw [nothing_lost] at h; simpa using h
end Packing

namespace Gate
/-- the owner may add a permit; the agent may only ask. Numbers name permits. -/
inductive Event | ownerPermits (p : Nat) | agentAsks (p : Nat)
structure State where
  open_ : List Nat := []
  done : List Nat := []
def step (s : State) : Event → State
  | .ownerPermits p => if p ∈ s.open_ ∨ p ∈ s.done then s else { s with open_ := p :: s.open_ }
  | .agentAsks p => if p ∈ s.open_ then { open_ := s.open_.filter (· ≠ p), done := p :: s.done } else s
def runs (s : State) : List Event → State
  | [] => s
  | e :: r => runs (step s e) r

theorem step_ok (P : List Nat) (s : State) (e : Event) (hp : ∀ p, e = .ownerPermits p → p ∈ P)
    (H : (∀ p ∈ s.open_, p ∈ P) ∧ (∀ p ∈ s.done, p ∈ P)) : (∀ p ∈ (step s e).open_, p ∈ P) ∧ (∀ p ∈ (step s e).done, p ∈ P) := by
  cases e with
  | ownerPermits q =>
      unfold step; simp only; split
      · exact H
      · refine ⟨?_, H.2⟩; intro p m; simp at m; rcases m with m | m
        · subst m; exact hp p rfl
        · exact H.1 p m
  | agentAsks q =>
      unfold step; simp only; split
      · rename_i hq; refine ⟨?_, ?_⟩
        · intro p m; simp at m; exact H.1 p m.1
        · intro p m; simp at m; rcases m with m | m
          · subst m; exact H.1 p hq
          · exact H.2 p m
      · exact H

theorem only_permitted (P : List Nat) : ∀ (es : List Event) (s : State), (∀ p, Event.ownerPermits p ∈ es → p ∈ P) → ((∀ p ∈ s.open_, p ∈ P) ∧ (∀ p ∈ s.done, p ∈ P)) → ∀ p ∈ (runs s es).done, p ∈ P
  | [], _, _, H => H.2
  | e :: r, s, hp, H => only_permitted P r (step s e) (fun p m => hp p (by simp [m])) (step_ok P s e (fun p h => hp p (by simp [h])) H)

/-- no permit from the owner, no execution: whatever the agent asks, in any order and number -/
theorem no_permit_no_execution (es : List Event) (p : Nat) (h : Event.ownerPermits p ∉ es) : p ∉ (runs {} es).done := by
  intro m
  have key : ∀ (es : List Event) (s : State), Event.ownerPermits p ∉ es → p ∉ s.open_ → p ∉ s.done → p ∉ (runs s es).done := by
    intro es; induction es with
    | nil => intro s _ _ d; exact d
    | cons e r ih =>
        intro s he o d; simp at he
        apply ih (step s e) he.2
        · cases e with
          | ownerPermits q => unfold step; simp only; split
                              · exact o
                              · simp; exact ⟨fun h => he.1 (by simp [h]), o⟩
          | agentAsks q => unfold step; simp only; split
                           · simp; intro h; exact absurd h o
                           · exact o
        · cases e with
          | ownerPermits q => unfold step; simp only; split <;> exact d
          | agentAsks q => unfold step; simp only; split
                           · rename_i hq; simp; exact ⟨fun h => o (h ▸ hq), d⟩
                           · exact d
  exact key es {} h (by simp) (by simp) m

/-- one permit is used at most once, however often it is asked for or granted again -/
theorem once (es : List Event) : ∀ s : State, s.done.Nodup → (∀ p ∈ s.open_, p ∉ s.done) → (runs s es).done.Nodup := by
  induction es with
  | nil => intro s d _; exact d
  | cons e r ih =>
      intro s d o; apply ih (step s e)
      · cases e with
        | ownerPermits q => unfold step; simp only; split <;> exact d
        | agentAsks q => unfold step; simp only; split
                         · rename_i hq; exact List.nodup_cons.mpr ⟨o q hq, d⟩
                         · exact d
      · cases e with
        | ownerPermits q => unfold step; simp only; split
                            · exact o
                            · rename_i hq; intro p m; simp at m; rcases m with m | m
                              · subst m; exact fun h => hq (Or.inr h)
                              · exact o p m
        | agentAsks q => unfold step; simp only; split
                         · intro p m; simp at m; simp; exact ⟨m.2, o p m.1⟩
                         · exact o

/-- the same gate WITHOUT using permits up: a counterexample, the same permit runs twice -/
def stepLoose (s : State) : Event → State
  | .ownerPermits p => { s with open_ := p :: s.open_ }
  | .agentAsks p => if p ∈ s.open_ then { s with done := p :: s.done } else s
theorem loose_repeats : ([Event.ownerPermits 7, .agentAsks 7, .agentAsks 7].foldl stepLoose {}).done = [7, 7] := by decide
end Gate

#print axioms Packing.never_overfilled
#print axioms Packing.nothing_lost
#print axioms Packing.least_bins
#print axioms Gate.no_permit_no_execution
#print axioms Gate.once
#print axioms Gate.loose_repeats

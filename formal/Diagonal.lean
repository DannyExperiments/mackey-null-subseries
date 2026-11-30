import Lean

namespace MackeyNullSubseries

/-- A prospective subseries has natural-number indices in increasing order. -/
structure Subsequence where
  index : Nat → Nat
  increasing : ∀ i j, i < j → index i < index j

/-- A finite partial sum, including the empty partialSum sum. -/
def partialSum {A : Type} [Zero A] [Add A] (f : Nat → A) : Nat → A
  | 0 => 0
  | n + 1 => partialSum f n + f n

/-- Projection onto the coordinate indexed by a candidate subseries makes
its partial sums agree with the fixed witness sums. -/
theorem diagonal_partial {A : Type} [Zero A] [Add A]
    (x : Nat → Subsequence → A) (witness : Nat → A)
    (onCoordinate : ∀ (s : Subsequence) j, x (s.index j) s = witness j)
    (s : Subsequence) (n : Nat) :
    partialSum (fun j => x (s.index j) s) n = partialSum witness n := by
  induction n with
  | zero => rfl
  | succ n ih => simp only [partialSum, onCoordinate]

/-- Abstract obstruction. Coordinate projection must preserve the selected
convergence relation, and the witness sums must have no coordinate limit. -/
theorem no_infinite_subseries {A : Type} [Zero A] [Add A]
    (x : Nat → Subsequence → A) (witness : Nat → A)
    (onCoordinate : ∀ (s : Subsequence) j, x (s.index j) s = witness j)
    (convergesInProduct : (Nat → Subsequence → A) → Prop)
    (convergesInFactor : (Nat → A) → Prop)
    (project : ∀ p, convergesInProduct p → ∀ s,
      convergesInFactor (fun n => p n s))
    (diverges : ¬ convergesInFactor (partialSum witness))
    (s : Subsequence) :
    ¬ convergesInProduct (fun n t => partialSum (fun j => x (s.index j) t) n) := by
  intro h
  apply diverges
  have hs := project _ h s
  have equality : (fun n => partialSum (fun j => x (s.index j) s) n) =
      partialSum witness := funext (diagonal_partial x witness onCoordinate s)
  exact equality ▸ hs

#print axioms no_infinite_subseries
end MackeyNullSubseries

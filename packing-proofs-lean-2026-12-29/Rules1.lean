import Endless
namespace Endless
set_option maxRecDepth 100000
def t_weibull_0 : List ((Nat × List Nat) × Option Nat) := [((21, []), none), ((35, [79]), some 79), ((51, []), none), ((33, [44, 49]), some 44), ((32, [49]), some 49), ((28, []), none), ((21, [72]), some 72), ((35, [51]), some 51), ((33, [49]), some 49), ((32, []), none), ((28, [68]), some 68), ((21, [40]), some 40), ((35, []), none), ((51, [65]), some 65), ((33, []), none), ((32, [67]), some 67), ((28, [35]), some 35)]
/-- weibull 0: 7 bins in every 3 rounds, 6 would be enough. -/
theorem weibull_0 (n : Nat) : (rounds 100 (table t_weibull_0) [21, 35, 51, 33, 32, 28] (0 + n * 3) []).length = (rounds 100 (table t_weibull_0) [21, 35, 51, 33, 32, 28] 0 []).length + n * 7 :=
  (endless (low := 21) _ _ (by decide) 0 3 7 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_0_waste : 7 > 3 * 2 ∧ perfect 100 [21, 35, 51, 33, 32, 28] [[51, 21, 28], [33, 35, 32]] = true ∧ 2 = 2 := by decide +kernel
#print axioms weibull_0
#print axioms weibull_0_waste
def t_uniform_4 : List ((Nat × List Nat) × Option Nat) := [((74, []), none), ((35, [76]), some 76), ((31, [41]), none), ((30, [41, 119]), some 119), ((76, [89]), some 89), ((51, []), none), ((25, [41, 99]), some 99), ((68, [74]), some 74), ((60, []), none), ((74, [90]), some 90), ((35, [41]), some 41), ((31, []), none), ((30, [119]), some 119), ((25, [99]), some 99), ((35, []), none), ((31, [115]), some 115), ((30, [84]), some 84), ((76, []), none), ((51, [54, 74]), some 54), ((25, [74]), some 74), ((68, []), none), ((60, [82]), none), ((74, [82, 90]), some 82), ((35, [49, 90]), some 90), ((31, [49, 55]), some 55), ((30, [49]), some 49), ((51, [74]), some 74), ((25, []), none), ((68, [125]), some 125), ((35, [57]), some 57)]
/-- uniform 4: 10 bins in every 3 rounds, 9 would be enough. -/
theorem uniform_4 (n : Nat) : (rounds 150 (table t_uniform_4) [74, 35, 31, 30, 76, 51, 25, 68, 60] (2 + n * 3) []).length = (rounds 150 (table t_uniform_4) [74, 35, 31, 30, 76, 51, 25, 68, 60] 2 []).length + n * 10 :=
  (endless (low := 25) _ _ (by decide) 2 3 10 (by decide +kernel) (by decide +kernel) n).1
theorem uniform_4_waste : 10 > 3 * 3 ∧ perfect 150 [74, 35, 31, 30, 76, 51, 25, 68, 60] [[74, 76], [68, 31, 51], [60, 25, 35, 30]] = true ∧ 3 = 3 := by decide +kernel
#print axioms uniform_4
#print axioms uniform_4_waste
def t_weibull_9 : List ((Nat × List Nat) × Option Nat) := [((34, []), none), ((46, [66]), some 66), ((28, []), none), ((54, [72]), some 72), ((52, []), none), ((53, []), none), ((24, [47, 48]), some 47), ((46, [48]), some 48), ((47, []), none), ((30, [53]), some 53), ((48, []), none), ((38, [52]), some 52)]
/-- weibull 9: 6 bins in every 1 rounds, 5 would be enough. -/
theorem weibull_9 (n : Nat) : (rounds 100 (table t_weibull_9) [34, 46, 28, 54, 52, 53, 24, 46, 47, 30, 48, 38] (0 + n * 1) []).length = (rounds 100 (table t_weibull_9) [34, 46, 28, 54, 52, 53, 24, 46, 47, 30, 48, 38] 0 []).length + n * 6 :=
  (endless (low := 24) _ _ (by decide) 0 1 6 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_9_waste : 6 > 1 * 5 ∧ perfect 100 [34, 46, 28, 54, 52, 53, 24, 46, 47, 30, 48, 38] [[52, 48], [47, 53], [38, 28, 34], [54, 46], [46, 30, 24]] = true ∧ 5 = 5 := by decide +kernel
#print axioms weibull_9
#print axioms weibull_9_waste
def t_weibull_13 : List ((Nat × List Nat) × Option Nat) := [((29, []), none), ((52, [71]), some 71), ((45, []), none), ((26, [55]), some 55), ((61, []), none), ((40, []), none), ((55, [60]), some 60), ((31, [39]), none), ((48, [69]), none), ((26, [29, 39, 52, 69]), some 29), ((48, [52, 69]), some 52), ((39, [39, 69]), some 39), ((29, [69]), some 69), ((52, []), none), ((45, [48]), some 48), ((26, [40]), none), ((61, [74]), some 74), ((40, [40]), some 40), ((55, []), none), ((31, [45]), none), ((26, [45, 52, 69]), some 69), ((48, [52]), some 52), ((39, [43, 45]), some 43), ((29, [45]), none), ((45, [45]), some 45), ((26, []), none), ((31, []), none), ((26, [52, 69]), some 69), ((39, [43]), some 43)]
/-- weibull 13: 16 bins in every 3 rounds, 15 would be enough. -/
theorem weibull_13 (n : Nat) : (rounds 100 (table t_weibull_13) [29, 52, 45, 26, 61, 40, 55, 31, 48, 26, 48, 39] (0 + n * 3) []).length = (rounds 100 (table t_weibull_13) [29, 52, 45, 26, 61, 40, 55, 31, 48, 26, 48, 39] 0 []).length + n * 16 :=
  (endless (low := 26) _ _ (by decide) 0 3 16 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_13_waste : 16 > 3 * 5 ∧ perfect 100 [29, 52, 45, 26, 61, 40, 55, 31, 48, 26, 48, 39] [[26, 48, 26], [39, 61], [45, 55], [52, 48], [40, 29, 31]] = true ∧ 5 = 5 := by decide +kernel
#print axioms weibull_13
#print axioms weibull_13_waste
def t_uniform_16 : List ((Nat × List Nat) × Option Nat) := [((59, []), none), ((36, [91]), some 91), ((69, []), none), ((55, [55, 81]), some 55), ((81, [81]), some 81), ((61, []), none), ((91, []), none), ((53, [59, 89]), some 59), ((95, []), none), ((59, [89]), some 89), ((36, [55]), some 55), ((55, [81]), some 81), ((81, []), none), ((61, [69]), some 69), ((53, [59]), some 59), ((36, [55, 91]), some 55), ((69, [91]), some 91), ((55, []), none), ((81, [95]), some 95)]
/-- uniform 16: 9 bins in every 2 rounds, 8 would be enough. -/
theorem uniform_16 (n : Nat) : (rounds 150 (table t_uniform_16) [59, 36, 69, 55, 81, 61, 91, 53, 95] (1 + n * 2) []).length = (rounds 150 (table t_uniform_16) [59, 36, 69, 55, 81, 61, 91, 53, 95] 1 []).length + n * 9 :=
  (endless (low := 36) _ _ (by decide) 1 2 9 (by decide +kernel) (by decide +kernel) n).1
theorem uniform_16_waste : 9 > 2 * 4 ∧ perfect 150 [59, 36, 69, 55, 81, 61, 91, 53, 95] [[59, 91], [95, 55], [53, 36, 61], [81, 69]] = true ∧ 4 = 4 := by decide +kernel
#print axioms uniform_16
#print axioms uniform_16_waste
def t_weibull_20 : List ((Nat × List Nat) × Option Nat) := [((40, []), none), ((38, [60]), some 60), ((42, []), none), ((58, [58]), some 58), ((56, []), none), ((21, [22, 44]), some 22), ((28, [44]), some 44), ((26, []), none), ((62, [74]), some 74), ((22, []), none), ((22, [78]), none), ((60, [78]), some 78), ((25, [78]), none), ((40, [75, 78]), some 75), ((38, [78]), some 78), ((21, [35, 40, 44]), some 35), ((28, [40, 44]), some 40), ((26, [44]), some 44), ((62, []), none), ((22, [38]), some 38), ((25, []), none), ((40, [75]), some 75), ((38, []), none), ((42, [62]), some 62), ((58, []), none), ((21, [35, 42, 44]), some 35), ((28, [42, 44]), some 42)]
/-- weibull 20: 6 bins in every 1 rounds, 5 would be enough. -/
theorem weibull_20 (n : Nat) : (rounds 100 (table t_weibull_20) [40, 38, 42, 58, 56, 21, 28, 26, 62, 22, 22, 60, 25] (2 + n * 1) []).length = (rounds 100 (table t_weibull_20) [40, 38, 42, 58, 56, 21, 28, 26, 62, 22, 22, 60, 25] 2 []).length + n * 6 :=
  (endless (low := 21) _ _ (by decide) 2 1 6 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_20_waste : 6 > 1 * 5 ∧ perfect 100 [40, 38, 42, 58, 56, 21, 28, 26, 62, 22, 22, 60, 25] [[58, 42], [22, 56, 22], [60, 40], [25, 26, 28, 21], [62, 38]] = true ∧ 5 = 5 := by decide +kernel
#print axioms weibull_20
#print axioms weibull_20_waste
def t_weibull_23 : List ((Nat × List Nat) × Option Nat) := [((29, []), none), ((48, [71]), some 71), ((37, []), none), ((34, [63]), some 63), ((25, [29]), some 29), ((27, []), none), ((29, [73]), some 73), ((48, []), none), ((37, [44, 52]), some 44), ((34, [52]), some 52), ((25, []), none), ((27, [75]), some 75), ((29, [48]), some 48), ((37, [52]), some 52), ((34, []), none), ((25, [66]), some 66), ((27, [41]), some 41)]
/-- weibull 23: 7 bins in every 3 rounds, 6 would be enough. -/
theorem weibull_23 (n : Nat) : (rounds 100 (table t_weibull_23) [29, 48, 37, 34, 25, 27] (0 + n * 3) []).length = (rounds 100 (table t_weibull_23) [29, 48, 37, 34, 25, 27] 0 []).length + n * 7 :=
  (endless (low := 25) _ _ (by decide) 0 3 7 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_23_waste : 7 > 3 * 2 ∧ perfect 100 [29, 48, 37, 34, 25, 27] [[34, 37, 29], [27, 25, 48]] = true ∧ 2 = 2 := by decide +kernel
#print axioms weibull_23
#print axioms weibull_23_waste
def t_weibull_26 : List ((Nat × List Nat) × Option Nat) := [((30, []), none), ((32, [70]), none), ((38, [68, 70]), some 68), ((42, [70]), some 70), ((58, []), none), ((30, [30, 42]), some 30), ((32, [42]), none), ((38, [42, 68]), some 42), ((42, [68]), some 68), ((30, [42]), none), ((32, [42, 70]), none), ((38, [42, 68, 70]), some 42), ((42, [68, 70]), some 68), ((58, [70]), some 70)]
/-- weibull 26: 7 bins in every 3 rounds, 6 would be enough. -/
theorem weibull_26 (n : Nat) : (rounds 100 (table t_weibull_26) [30, 32, 38, 42, 58] (0 + n * 3) []).length = (rounds 100 (table t_weibull_26) [30, 32, 38, 42, 58] 0 []).length + n * 7 :=
  (endless (low := 30) _ _ (by decide) 0 3 7 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_26_waste : 7 > 3 * 2 ∧ perfect 100 [30, 32, 38, 42, 58] [[58, 42], [32, 30, 38]] = true ∧ 2 = 2 := by decide +kernel
#print axioms weibull_26
#print axioms weibull_26_waste
def t_weibull_29 : List ((Nat × List Nat) × Option Nat) := [((48, []), none), ((45, [52]), some 52), ((37, []), none), ((42, [63]), some 63), ((32, []), none), ((50, [68]), some 68), ((50, []), none), ((21, [21, 50]), some 21), ((34, [50]), some 50), ((20, []), none), ((21, [80]), none), ((48, [79, 80]), none), ((45, [52, 79, 80]), some 52), ((37, [79, 80]), none), ((42, [63, 79, 80]), some 63), ((32, [79, 80]), none), ((50, [68, 79, 80]), some 68), ((50, [79, 80]), some 79), ((21, [21, 29, 80]), some 21), ((34, [80]), none), ((20, [29, 66, 80]), some 29), ((21, [66, 80]), none), ((48, [66, 79, 80]), some 66), ((45, [79, 80]), none), ((37, [55, 79, 80]), some 55), ((42, [79, 80]), none), ((32, [58, 79, 80]), some 58), ((50, [80]), some 80), ((21, [26, 29, 30]), some 26), ((34, []), none), ((20, [29, 30, 66]), some 29), ((21, [30, 66]), some 30), ((48, [66]), some 66), ((45, []), none), ((37, [55]), some 55), ((42, []), none), ((32, [58]), some 58), ((50, [50]), some 50), ((21, [26]), some 26), ((20, [66]), none)]
/-- weibull 29: 9 bins in every 2 rounds, 8 would be enough. -/
theorem weibull_29 (n : Nat) : (rounds 100 (table t_weibull_29) [48, 45, 37, 42, 32, 50, 50, 21, 34, 20, 21] (3 + n * 2) []).length = (rounds 100 (table t_weibull_29) [48, 45, 37, 42, 32, 50, 50, 21, 34, 20, 21] 3 []).length + n * 9 :=
  (endless (low := 20) _ _ (by decide) 3 2 9 (by decide +kernel) (by decide +kernel) n).1
theorem weibull_29_waste : 9 > 2 * 4 ∧ perfect 100 [48, 45, 37, 42, 32, 50, 50, 21, 34, 20, 21] [[50, 50], [21, 37, 42], [34, 21, 45], [48, 32, 20]] = true ∧ 4 = 4 := by decide +kernel
#print axioms weibull_29
#print axioms weibull_29_waste
end Endless

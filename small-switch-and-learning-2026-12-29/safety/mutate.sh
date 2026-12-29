#!/bin/bash
# Lean must accept Safety.lean and refuse every damaged version of it. LEAN=/path/to/lean bash mutate.sh
cd "$(dirname "$0")"; L=${LEAN:-lean}; O=$(mktemp -d)
"$L" Safety.lean > "$O/ok" 2>&1 && ! grep -q "error\|sorry" "$O/ok" && echo "original accepted: $(grep -c 'axioms' "$O/ok") statements"
try() { python3 -I - "$O/$1.lean" "$3" "$4" <<'P'
import sys
s=open("Safety.lean").read(); assert s.count(sys.argv[2])>=1, "nothing to damage"; open(sys.argv[1],"w").write(s.replace(sys.argv[2],sys.argv[3],1))
P
"$L" "$O/$1.lean" > "$O/$1.txt" 2>&1 && ! grep -q sorry "$O/$1.txt" && echo "PROBLEM, accepted: $2" || echo "refused: $2"; }
try a "bins may be overfilled (room not checked)" "if h + s ≤ cap then" "if h ≤ cap then"
try b "an item disappears" "| [], _ => [s]" "| [], _ => []"
try c "the agent runs without a permit" "| .agentAsks p => if p ∈ s.open_ then { open_ := s.open_.filter" "| .agentAsks p => if True then { open_ := s.open_.filter"
try d "a permit is not used up" "s.open_.filter (· ≠ p)" "s.open_"
try e "a used permit may be granted again" "if p ∈ s.open_ ∨ p ∈ s.done then s" "if p ∈ s.open_ then s"
try f "a proof left open with sorry" "  | [], b => by simp [run]" "  | [], b => by sorry"
rm -r "$O"

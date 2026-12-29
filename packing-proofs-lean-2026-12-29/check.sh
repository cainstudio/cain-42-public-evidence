#!/bin/bash
# Checks every theorem with Lean's kernel. bash check.sh   (LEAN=/path/to/lean if lean is not on the path)
cd "$(dirname "$0")"; L=${LEAN:-lean}; O=$(mktemp -d); export LEAN_PATH=$O
"$L" -o "$O/Endless.olean" Endless.lean || exit 1
for k in 0 1 2 3 4 5; do ( nice -n 10 "$L" Rules$k.lean > "$O/$k.txt" 2>&1; echo $? > "$O/$k.exit" ) & done
printf 'import Endless\nnamespace Endless\ntheorem wrong (n : Nat) : (rounds 100 bestFit [60, 30, 20, 40, 50] (0 + n * 6) []).length = 0 + n * 14 :=\n  (endless (low := 20) bestFit _ (by decide) 0 6 14 (by decide +kernel) (by decide +kernel) n).1\nend Endless\n' > "$O/Wrong.lean"; "$L" "$O/Wrong.lean" > /dev/null 2>&1 && echo "PROBLEM: a false theorem was accepted" || echo "false theorem refused"
wait; echo "parts without an error: $(cat "$O"/*.exit | grep -c '^0$') of 6"; cat "$O"/[0-5].txt | tr -d '\n' | sed "s/'Endless\./\n&/g" | grep -c "axioms: \[propext, Classical.choice, Quot.sound\]\|axioms: \[propext, Quot.sound\]\|axioms: \[propext\]\|does not depend on any axioms" | sed 's/$/ statements rest on standard axioms only (102 expected)/'
grep -hE "error|sorry|ofReduceBool|trustCompiler" "$O"/[0-5].txt | head; rm -r "$O"

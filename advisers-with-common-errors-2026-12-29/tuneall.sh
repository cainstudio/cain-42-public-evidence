#!/bin/bash
# tunes every method with the same number of runs; two at a time. Usage: tuneall.sh SEED TRIES
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
printf '%s\n' "same knowledge" "chooses+damped" "S4 common errors" "S5 uses sureness" "corrected sureness" "learns untold" "regression" "S3 chooses" "S1 asks back" "textbook+subject" "S2 weighs all" "best so far" |
 xargs -d '\n' -P 2 -I{} nice -n 15 python advisers.py tune {} $1 $2 | python3 -c "
import sys,json;d={}
for l in sys.stdin:d.update(json.loads(l))
assert len(d)==12;json.dump(d,open('tuned.json','w'),indent=1,sort_keys=True)"

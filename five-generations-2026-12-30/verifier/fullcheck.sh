#!/bin/bash
# fullcheck.sh RUN PUBKEY_SHA SEAL_SHA PARTS : re-measures EVERYTHING, split by world, PARTS processes side by side
cd "$(dirname "$0")"; rm -f full_*.txt
for i in $(seq 0 $(($4-1))); do nice -n 10 python3 -B verify157.py "$1" 999999 "$2" "$3" $i/$4 > full_$i.txt 2>&1 & done; wait; cat full_*.txt

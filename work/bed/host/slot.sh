#!/bin/bash
# Runs a command as soon as one of the machine-pair slots is free (this computer can carry 3 pairs at once). Usage: slot.sh COMMAND ARGS...
# Everybody who starts a pair must go through this. Waiting is normal.
L=${SLOTS:-/tmp/slots}; mkdir -p "$L"
while true; do
  N=$(cat "$L/count" 2>/dev/null || echo 3)
  for i in $(seq 1 "$N"); do
    exec 9>"$L/slot$i"
    if flock -n 9; then "$@"; r=$?; flock -u 9; exit $r; fi
  done
  sleep 3
done

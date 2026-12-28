#!/bin/bash
# Usage: run_in_container.sh DISKS SCRIPT ARGS...   One locked-down container: no network, no extra rights, not privileged.
D=$(realpath "${1:?}"); shift; HERE=$(cd "$(dirname "$0")/.." && pwd)
exec docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --memory 3500m --tmpfs /run/pair:size=2g -v "$D:/bed:ro" -v "$HERE:/src:ro" ${CONTENDER_DIR:+-v "$(realpath "$CONTENDER_DIR"):/contender:ro"} ${KINDS_DIR:+-v "$(realpath "$KINDS_DIR"):/kinds:ro"} -e PYTHONUNBUFFERED=1 bed-qemu python3 "/src/host/$1" "${@:2}"

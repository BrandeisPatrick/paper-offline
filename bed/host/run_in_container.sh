#!/bin/bash
# Usage: run_in_container.sh DISKS SCRIPT ARGS...   One locked-down container: no network, no extra rights, not privileged.
D=$(realpath "${1:?}"); shift; HERE=$(cd "$(dirname "$0")/.." && pwd)
exec docker run --rm --network none --cap-drop ALL --security-opt no-new-privileges --memory 3g --tmpfs /run/pair:size=2g -v "$D:/bed:ro" -v "$HERE:/src:ro" bed-qemu python3 "/src/host/$1" "${@:2}"

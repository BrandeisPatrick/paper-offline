#!/bin/bash
# Usage: build_airlink.sh DEBS    Compiles airlink.c into a static program next to it. DEBS holds the Ubuntu 26.04 packages of gcc and libc6-dev. No network is used.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); DEBS=$(realpath "${1:?folder with the .deb files}")
docker image inspect bed-cc >/dev/null 2>&1 || printf 'FROM ubuntu:26.04\nCOPY . /debs\nRUN dpkg -i --force-depends /debs/*.deb >/dev/null && dpkg --configure -a && gcc --version\n' | docker build --network none -q -t bed-cc -f - "$DEBS"
docker run --rm --network none --cap-drop ALL --user "$(id -u):$(id -g)" -v "$HERE:/w" bed-cc gcc -O2 -static -s -Wall -Wextra -Wno-unused-result -Wno-sign-compare -o /w/airlink /w/airlink.c
ls -la "$HERE/airlink"

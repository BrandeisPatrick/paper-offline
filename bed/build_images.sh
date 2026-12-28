#!/bin/bash
# Usage: build_images.sh OUTDIR    Writes laptop.qcow2, server.qcow2, world.qcow2, vmlinuz. No network is used, nothing is deleted.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$(realpath -m "${1:?give an output folder}"); mkdir -p "$OUT/pki"
if [ ! -f "$OUT/pki/server.crt" ]; then ( cd "$OUT/pki"
  openssl req -x509 -newkey rsa:2048 -nodes -days 7300 -subj "/CN=Test Bed Root (made up)" -keyout ca.key -out ca.crt
  openssl req -newkey rsa:2048 -nodes -subj "/CN=api.bigmodel.test" -keyout server.key -out server.csr
  printf 'subjectAltName=DNS:api.bigmodel.test,DNS:www.example.com\nbasicConstraints=CA:FALSE\n' > ext
  openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial -days 7300 -extfile ext -out server.crt ) 2>/dev/null; fi
CTX=$(mktemp -d "$OUT/ctx.XXXXXX"); mkdir "$CTX/pki" "$CTX/src"; cp "$OUT"/pki/{ca.crt,server.crt,server.key} "$CTX/pki/"; cp -r "$HERE/target" "$HERE/world" "$CTX/src/"
docker build --network none --progress plain -f "$HERE/Dockerfile.images" -o "type=local,dest=$OUT" "$CTX" > "$OUT/build.log" 2>&1 || { tail -20 "$OUT/build.log"; exit 1; }
grep -E "resolv.conf ->|awk ->" "$OUT/build.log" || true; ls -la "$OUT"

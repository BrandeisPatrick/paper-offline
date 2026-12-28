#!/bin/bash
# Usage: build_images.sh OUTDIR    Writes laptop.qcow2, server.qcow2, world.qcow2, vmlinuz. No network is used, nothing is deleted.
set -euo pipefail
HERE=$(cd "$(dirname "$0")" && pwd); OUT=$(realpath -m "${1:?give an output folder}"); mkdir -p "$OUT/pki"
if [ ! -f "$OUT/pki/server.crt" ]; then   # made with the newer openssl of the guest image, because the dates must fit the machines' fixed clock (December 28, 2026), whenever the disks are built
  printf 'subjectAltName=DNS:api.bigmodel.test,DNS:www.example.com,DNS:www.example.org,DNS:ubuntu.com,DNS:archive.ubuntu.com,DNS:security.ubuntu.com,DNS:deb.debian.org,DNS:ntp.ubuntu.com,IP:1.1.1.1,IP:8.8.8.8,IP:9.9.9.9,DNS:1.ntp.ubuntu.com,DNS:2.ntp.ubuntu.com,DNS:3.ntp.ubuntu.com,DNS:4.ntp.ubuntu.com,DNS:ntp-bootstrap.ubuntu.com,DNS:connectivity-check.ubuntu.com,DNS:dns.google,DNS:one.one.one.one,DNS:dns.quad9.net\nbasicConstraints=CA:FALSE\nkeyUsage=critical,digitalSignature,keyEncipherment\nextendedKeyUsage=serverAuth\nsubjectKeyIdentifier=hash\nauthorityKeyIdentifier=keyid\n' > "$OUT/pki/ext"
  docker run --rm --network none -v "$OUT/pki:/pki" -w /pki bed-guest sh -ec 'D="-not_before 20260101000000Z -not_after 20460101000000Z"
    openssl req -x509 -newkey rsa:2048 -nodes $D -subj "/CN=Test Bed Root (made up)" -addext "keyUsage=critical,keyCertSign,cRLSign" -keyout ca.key -out ca.crt
    openssl req -newkey rsa:2048 -nodes -subj "/CN=api.bigmodel.test" -keyout server.key -out server.csr
    openssl x509 -req -in server.csr -CA ca.crt -CAkey ca.key -CAcreateserial $D -extfile ext -out server.crt' 2>/dev/null
fi
CTX=$(mktemp -d "$OUT/ctx.XXXXXX"); mkdir "$CTX/pki" "$CTX/src"; cp "$OUT"/pki/{ca.crt,server.crt,server.key} "$CTX/pki/"; cp -r "$HERE/target" "$HERE/world" "$HERE/wifi" "$HERE/list" "$CTX/src/"
docker build --network none --progress plain -f "$HERE/Dockerfile.images" -o "type=local,dest=$OUT" "$CTX" > "$OUT/build.log" 2>&1 || { tail -20 "$OUT/build.log"; exit 1; }
chmod a+r "$OUT/vmlinuz"; grep -E "resolv.conf ->|awk ->" "$OUT/build.log" || true; ls -la "$OUT"
docker builder prune -f --max-used-space 6GB >/dev/null 2>&1 || true   # each build leaves about 5 GB behind

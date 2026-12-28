# The two base images

`bed-guest` holds the Ubuntu 26.04 system that the emulated machines are made from. `bed-qemu` (Ubuntu 24.04) holds the emulator and Python, and runs the tests. `../build_images.sh` needs both.

1. For each image make a folder with `Dockerfile` (from `Dockerfile.guest` or `Dockerfile.qemu`) and a folder `debs` with the packages from `packages.guest.txt` or `packages.qemu.txt`.
   One way to fetch them, not tested in this form (the original download used the same packages through another route):
   `docker run --rm -v "$PWD/debs:/d" -v "$PWD/packages.guest.txt:/p:ro" ubuntu:26.04 sh -c 'apt-get update && cd /d && apt-get download $(grep -v "^#" /p)'`
   If a version is gone from the archive, leave out `=VERSION` for it and write that down.
2. `docker build --network none -t bed-guest FOLDER_GUEST` and `docker build --network none -t bed-qemu FOLDER_QEMU`.
3. Compile the Wi-Fi link once: `../wifi/build_airlink.sh DEBS_WITH_GCC` (packages: `packages.cc.txt`).
4. For the rival "public script", clone https://github.com/johndoe6345789/automatic_linux_network_repair (MIT licence) at commit c2c238adb2fa58eb1677e09278c2e64d93c951aa and copy
   `src/automatic_linux_network_repair/__init__.py` and `src/automatic_linux_network_repair/eth_repair/` to `../public_script/automatic_linux_network_repair/`. It is run unchanged, the part behind its `--auto` switch.

Faster, if you may use the owner's private data set: its folder `work/` has `bed-qemu.tar` and the three finished disks.

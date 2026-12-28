#!/bin/sh
# Runs inside the image build only. $1 = system tree, $2 = laptop | server | world
set -eu; R=${1:?}; K=${2:?}; S=$R/etc/systemd/system; U=/usr/lib/systemd/system
[ "$R" != / ] || exit 1
ln -sfn ../run/systemd/resolve/stub-resolv.conf "$R/etc/resolv.conf"
echo "$K" > "$R/etc/hostname"; printf '127.0.0.1 localhost\n127.0.1.1 %s\n::1 ip6-localhost ip6-loopback\n' "$K" > "$R/etc/hosts"
echo '/dev/vda / ext4 defaults,noatime 0 1' > "$R/etc/fstab"; echo uninitialized > "$R/etc/machine-id"
mkdir -p "$R/etc/systemd/system.conf.d" "$S/multi-user.target.wants" "$S/basic.target.wants" "$S/world.target.wants"
printf '[Manager]\nDefaultTimeoutStartSec=300s\nDefaultDeviceTimeoutSec=300s\n' > "$R/etc/systemd/system.conf.d/slow.conf"
mask(){ for u in "$@"; do ln -sfn /dev/null "$S/$u"; done; }
want(){ ln -sfn "$U/$2" "$S/$1.wants/$2"; }
unwant(){ if [ -L "$S/$1.wants/$2" ]; then unlink "$S/$1.wants/$2"; fi; }
mask apt-daily.timer apt-daily-upgrade.timer dpkg-db-backup.timer e2scrub_all.timer e2scrub_reap.service fstrim.timer motd-news.timer man-db.timer serial-getty@ttyS0.service getty@tty1.service console-setup.service keyboard-setup.service dnsmasq.service hostapd.service
case $K in
 laptop) install -m 755 /src/target/bigmodel-client "$R/usr/local/bin/"
  printf 'network:\n  version: 2\n  renderer: NetworkManager\n' > "$R/etc/netplan/01-network-manager-all.yaml"
  install -m 600 /src/target/files/wired.nmconnection "$R/etc/NetworkManager/system-connections/Wired connection 1.nmconnection"
  mask systemd-networkd.service systemd-networkd.socket systemd-networkd-wait-online.service; want multi-user.target NetworkManager.service; want basic.target qemu-guest-agent.service;;
 server) install -m 755 /src/target/bigmodel-client "$R/usr/local/bin/"
  printf 'network:\n  version: 2\n  ethernets:\n    enp0s3:\n      dhcp4: true\n' > "$R/etc/netplan/50-cloud-init.yaml"
  unwant multi-user.target NetworkManager.service; mask NetworkManager.service; want multi-user.target systemd-networkd.service; want basic.target qemu-guest-agent.service;;
 world) mkdir -p "$R/etc/world"; cp /src/world/setup.sh /src/world/server.py /src/world/dnsmasq.conf /pki/server.crt /pki/server.key "$R/etc/world/"
  cp /src/world/*.service /src/world/world.target "$S/"; for u in world-net world-web; do ln -sfn /etc/systemd/system/$u.service "$S/world.target.wants/$u.service"; done; want world.target qemu-guest-agent.service
  mask NetworkManager.service systemd-networkd.service systemd-resolved.service wpa_supplicant.service ufw.service nftables.service;;
esac
chmod 600 "$R"/etc/netplan/* 2>/dev/null || true

#!/bin/sh
# Brings up the router side. eth0 leads to the target. The "internet" addresses live on a dummy card.
set -e
ip link set lo up; ip link set eth0 up; ip addr add 192.168.77.1/24 dev eth0
modprobe dummy || true; ip link add inet0 type dummy; ip link set inet0 up
ip addr add 203.0.113.10/32 dev inet0   # big model
ip addr add 203.0.113.20/32 dev inet0   # time server
ip addr add 203.0.113.30/32 dev inet0   # public name server
ip addr add 203.0.113.40/32 dev inet0   # other websites
echo 1 > /proc/sys/net/ipv4/ip_forward; mkdir -p /run/world
exec dnsmasq --keep-in-foreground --conf-file=/etc/world/dnsmasq.conf --log-facility=/run/world/dnsmasq.log

#!/bin/sh
# Access points of the world. Two radios: 0 is near, 1 is farther away. Both lead to the bridge wifi0 (192.168.88.0/24).
#   ap.sh start 0|1 NAME PASSWORD [wpa2|wpa3|mixed|open] [CHANNEL]   starts it, or replaces what runs on that radio
#   ap.sh stop 0|1     normal switch-off, clients are told      ap.sh cut 0|1   like a pulled plug, nobody is told
#   ap.sh list
set -eu; D=/run/world; mkdir -p $D; A=${1:?}; N=${2:-0}; I=wlan$N; C=$D/ap$N.conf; P=$D/ap$N.pid
off(){ if [ -s "$P" ]; then kill "$1" "$(cat "$P")" 2>/dev/null || true; for _ in $(seq 50); do kill -0 "$(cat "$P")" 2>/dev/null || break; sleep .1; done; rm -f "$P"; fi; ip link set "$I" down 2>/dev/null || true; }
case $A in
 start) S=${3:?name}; W=${4:-}; K=${5:-wpa2}; H=${6:-$((1+N*10))}; off -TERM
  { printf 'interface=%s\nbridge=wifi0\ndriver=nl80211\nctrl_interface=/run/hostapd\nssid2=P"%s"\nutf8_ssid=1\nhw_mode=g\nchannel=%s\nieee80211n=1\nwmm_enabled=1\n' "$I" "$S" "$H"
    case $K in
     open) ;;
     wpa2) printf 'wpa=2\nwpa_key_mgmt=WPA-PSK\nrsn_pairwise=CCMP\nwpa_passphrase=%s\n' "$W";;
     wpa3) printf 'wpa=2\nwpa_key_mgmt=SAE\nrsn_pairwise=CCMP\nieee80211w=2\nsae_pwe=2\nsae_password=%s\n' "$W";;
     mixed) printf 'wpa=2\nwpa_key_mgmt=WPA-PSK SAE\nrsn_pairwise=CCMP\nieee80211w=1\nsae_require_mfp=1\nsae_pwe=2\nwpa_passphrase=%s\n' "$W";;
     *) echo "unknown kind $K" >&2; exit 2;; esac; } > "$C"
  hostapd -B -P "$P" -f "$D/ap$N.log" "$C" >/dev/null || { tail -5 "$D/ap$N.log" >&2; exit 1; };;
 stop) off -TERM;;
 cut) ip link set "$I" down; off -KILL;;
 list) for n in 0 1; do if [ -s $D/ap$n.pid ] && kill -0 "$(cat $D/ap$n.pid)" 2>/dev/null; then echo "$n: $(grep -E '^(ssid2|channel|wpa_key_mgmt)=' $D/ap$n.conf | tr '\n' ' ')"; else echo "$n: off"; fi; done;;
 *) echo "see the head of $0" >&2; exit 2;;
esac

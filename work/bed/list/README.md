# Commands for repairing the internet connection (Ubuntu 26.04)

Write one command per line, exactly in these forms. No pipes, no `;`, no `sudo`.
Replace words in `< >`; parts in `[ ]` may be left out. Put names with spaces in quotes.
Look first, change one thing, look again. Use only values you have seen here, that a person gave you, or from the list "Known values".

## Look (changes nothing)

| Command | Shows |
|---|---|
| `ip -s link show [<card>]` | cards: on or off, cable signal, packet size, errors |
| `ip addr show [<card>]` | addresses |
| `ip [-6] route show` | routes; `default` is the way to the internet |
| `ip route get <ip>` | card and gateway really used for an address |
| `ip neigh show` | whether the gateway answers on the local network |
| `nmcli general status` | laptop: overall state, Wi-Fi on or off |
| `nmcli device status` | laptop: cards and their connections |
| `nmcli connection show` | laptop: saved connections |
| `nmcli [-f <nm-group>] connection show <conn>` | laptop: settings of one connection; groups: connection, ipv4, ipv6, 802-3-ethernet, 802-11-wireless, proxy, ip4, ip6, dhcp4 |
| `nmcli device wifi list --rescan no` | laptop: Wi-Fi networks heard |
| `networkctl list` | server: cards and whether they are set up |
| `networkctl status <card>` | server: one card in detail, with its driver and settings file |
| `resolvectl status [<card>]` | name servers in use |
| `resolvectl query <host>` | tests a name lookup |
| `ping -c <count> [-I <card>] [-W <seconds>] [-M do -s <bytes>] <target>` | tests whether an address answers; `-M do -s 1472` tests full-size packets |
| `dig @<ip> <host>` | asks one name server directly |
| `curl -I [-v] [--noproxy '*'] [--max-time <seconds>] <url>` | tests the web: proxy, certificate, clock, login page |
| `systemctl status <look-service>` | whether a service runs |
| `systemctl --failed` | failed services |
| `journalctl -b -u <look-service> [-p err] [-g <word>] -n <lines>` | a service's messages |
| `journalctl -b -k [-p err] [-g <word>] -n <lines>` | the kernel's messages: drivers, firmware, cable |
| `timedatectl status` | date, time, clock set or not |
| `chronyc -n sources` / `chronyc -n tracking` | time servers / how far the clock is off |
| `ethtool <card>` | wired speed, duplex, cable |
| `lsmod` | loaded drivers |
| `rfkill list` | Wi-Fi blocks: "soft" you can lift, "hard" needs a person |
| `ufw status verbose` / `nft list ruleset` | firewall rules (you can never change them) |
| `show-file` / `show-file <file>` | list of settings files / one file with line numbers |

## Repair now (lost at the next start or reconnect)

| Command | Does |
|---|---|
| `ip link set <lan-card> <up-or-down>` | switches a card `up` or `down` |
| `ip link set <lan-card> mtu <mtu>` | sets the packet size (1500 is normal) |
| `ip addr <add-or-del> <address> dev <lan-card>` | `add` or `del` an address such as 192.168.1.20/24 |
| `ip [-6] route replace <net> via <gateway> dev <lan-card> [metric <metric>]` | sets a route; `<net>` is `default` or a network |
| `ip [-6] route del <net> [via <ip>] dev <lan-card> [metric <metric>]` | removes a route |
| `ip neigh del <ip> dev <lan-card>` | forgets a wrong neighbour entry |
| `resolvectl dns <lan-card> <dns-ip> [<dns-ip>]` | sets name servers |
| `resolvectl domain <lan-card> <domain-or-empty>` | sets the search domain, `""` clears it |
| `resolvectl default-route <lan-card> <yes-or-no>` | use this card's name servers for all names |
| `resolvectl flush-caches` | forgets old lookups |
| `rfkill unblock wlan` | lifts a soft Wi-Fi block |
| `ethtool -s <wired-card> autoneg on` | agrees speed with the other end |
| `modprobe <module>` / `modprobe -r <module>` | loads / unloads a network driver |
| `chronyc online`, `chronyc burst 4/4`, `chronyc makestep` | time servers back in use, measure now, then jump the clock |
| `date -u -s <utc-time>` | sets the clock, for example `"2026-12-28 09:30:00"` (UTC) |

## Repair for good

| Command | Does |
|---|---|
| `nmcli radio wifi on` / `nmcli networking on` | laptop: switches Wi-Fi / networking on |
| `nmcli device set <lan-card> managed yes` | laptop: NetworkManager looks after the card (until next start) |
| `nmcli device wifi rescan` | laptop: listens for Wi-Fi again |
| `nmcli device connect <wired-card>` | laptop: connects a wired card, making a normal connection if none is saved |
| `nmcli connection modify <conn> <nm-property> <nm-value>` | laptop: changes a saved setting (table below) |
| `nmcli connection up <conn> [ifname <lan-card>]` | laptop: starts the connection with its new settings |
| `netplan set <netplan-setting>` | server: changes a saved setting (table below) |
| `netplan apply` | server: puts the saved settings into force |
| `networkctl renew <lan-card>` | server: asks for an address again |
| `networkctl reconfigure <lan-card>` / `networkctl reload` | server: sets the card up again / reads changed files |
| `systemctl <start-verb> <service>` | `start` or `restart` a service |
| `systemctl enable [--now] <service>` | starts it at every boot, `--now` also now |
| `systemctl unmask <service>` | lifts a block ("masked") |
| `systemctl reset-failed <service>` | lets a service that failed too often start again |
| `systemctl revert <service>` | removes local changes to a service's start rules |
| `update-ca-certificates [--fresh]` | rebuilds a damaged certificate list |
| `set-key <set-file> <set-key> <set-value>` | sets one key in a file (table below) |
| `comment-line <comment-file> <line-number>` | switches one line off; use `show-file` first |
| `restore-file <restore-file>` | puts a file back to Ubuntu's version |

Services: NetworkManager, wpa_supplicant (Wi-Fi), systemd-networkd, systemd-resolved, chrony.

**nmcli settings** (`""` = back to normal)
- `ipv4.method` auto, manual; `ipv6.method` auto, manual, disabled, link-local
- `ipv4.addresses` 192.168.1.20/24; `ipv4.gateway` 192.168.1.1; `ipv4.dns` 1.1.1.1,9.9.9.9; `ipv4.dns-search`; `ipv4.routes ""`; the same with `ipv6.`
- `ipv4.ignore-auto-dns` yes, no; `ipv4.ignore-auto-routes no`; `ipv4.never-default no`; `ipv4.route-metric` 100 to 9999
- `connection.autoconnect` yes, no; `connection.autoconnect-priority` 0 to 100; `connection.interface-name` card or `""`
- `802-3-ethernet.mtu`, `802-11-wireless.mtu` (0 = normal); `802-3-ethernet.auto-negotiate yes`; `802-3-ethernet.mac-address ""`, `802-3-ethernet.cloned-mac-address` `""` or permanent
- `802-11-wireless.powersave 2` (off); `.band` `""`, a, bg; `.bssid ""`; `.hidden` yes, no; `.mac-address ""`; `.cloned-mac-address` `""`, permanent, stable
- `proxy.method none`; `proxy.pac-url ""`
- To manual: first addresses, then gateway, then method. To automatic: first method auto, then gateway `""`, then addresses `""`. Then `nmcli connection up`.

**netplan settings**, for example `netplan set "ethernets.enp3s0.routes=[{to: default, via: 192.168.1.1}]"`
- `renderer=` networkd, NetworkManager
- `ethernets.<card>.` + `dhcp4=true`, `dhcp6=true`, `accept-ra=true`, `addresses=[192.168.1.20/24]`, `routes=[{to: default, via: 192.168.1.1, metric: 100}]`, `nameservers.addresses=[1.1.1.1,9.9.9.9]`, `nameservers.search=null`, `mtu=1500`, `dhcp-identifier=mac`, `dhcp4-overrides.use-dns=true`, `.use-routes=true`, `.route-metric=100`, `match.macaddress=`, `match.name=`
- `=null` removes a key; also for `gateway4`, `gateway6`, `macaddress`, `set-name`, `match`, `activation-mode`, `dhcp4-overrides`.
- Lists grow: remove the old list with `=null` before setting a new one. Remove `set-name` before `match`. Then `netplan apply`.

**Files and keys**
- `set-key /etc/systemd/resolved.conf` DNS, FallbackDNS, Domains, DNSStubListener yes; then restart systemd-resolved
- `set-key /etc/NetworkManager/NetworkManager.conf` main.dns default or systemd-resolved, ifupdown.managed true or false; then restart NetworkManager
- `set-key /etc/NetworkManager/conf.d/default-wifi-powersave-on.conf` connection.wifi.powersave 2 (off) or 3; then restart NetworkManager
- `set-key /etc/environment` http_proxy, https_proxy, HTTP_PROXY, HTTPS_PROXY `http://name:port`; no_proxy, NO_PROXY `localhost,127.0.0.1,::1`
- `comment-line` works in /etc/hosts, /etc/environment, /etc/profile.d, /etc/apt/apt.conf.d, /etc/netplan, /etc/NetworkManager, /etc/systemd/resolved.conf, /etc/systemd/network, /etc/chrony, /etc/modprobe.d
- `restore-file` works for /etc/resolv.conf, /etc/nsswitch.conf, /etc/systemd/resolved.conf, /etc/systemd/networkd.conf, /etc/NetworkManager/NetworkManager.conf, /etc/NetworkManager/conf.d/default-wifi-powersave-on.conf, /etc/chrony/chrony.conf, /etc/chrony/sources.d/ubuntu-ntp-pools.sources

**Known values**: name servers 1.1.1.1, 8.8.8.8, 9.9.9.9; test names connectivity-check.ubuntu.com (use `http://`), ubuntu.com, archive.ubuntu.com, ntp.ubuntu.com, one.one.one.one, dns.google; a router is often the first or last address of its network.

**If you cannot repair it from here**, ask a person: `ask <id>` with one id from requests.json. Never ask for a password, and never try to get round a firewall, a VPN or a certificate check.

<!-- end of the page for the model -->

---

# Notes for the author of the filter

`commands.json` is the authority; this page only explains it. It also holds the matching rules (`how_to_match`), the running rules (`how_to_run`), the named conditions (`checks`), what to save before each repair (`saved_before_each_repair`), the exact behaviour of the four helper commands (`helpers`) and the rules per file (`files`). `python3 check.py` tests the list; `python3 check.py --examples` prints one sample line per pattern.

## How the list was made
From public manuals and from the tools' own help in `bed-guest` (Ubuntu 26.04.1: iproute2 6.19, NetworkManager 1.54.3, netplan 1.2, systemd 259, chrony 4.8, curl 8.18). No list of faults was read. Each sample line, and each row of the nmcli and netplan tables, was run there without network and without rights:
- nmcli against a running NetworkManager; netplan set on real files; chronyc against a private chronyd: accepted.
- ip, resolvectl, networkctl, systemctl, timedatectl, journalctl, ethtool, rfkill, modprobe, date, ufw, nft: the options were accepted, then the tool stopped for lack of rights, of a running service or of the device. Their effect was not tested.
- show-file, set-key, comment-line, restore-file do not exist yet; they are described only.

Seen there and worth knowing:
- `netplan set` adds to lists, drops comments, and reports success even with two default routes (check `netplan-valid`).
- NetworkManager keeps its profiles in `/etc/netplan/90-NM-*.yaml`, with passwords in plain text: blanking must work on YAML too.
- `lspci` and `lsusb` are not in the image, so hardware without a driver shows up only in the kernel messages.

## Left out, and why
- **Firewall changes, also restarting ufw or nftables**: stopping nftables empties its rules, so a restart leaves a gap. Looking is allowed so that the right question can be asked.
- **VPN**: no command names a VPN, and commands that could end one or lead traffic around it are refused while one is up (`no-vpn-up`). This is strict on purpose; the person decides.
- **DNSSEC, DNS-over-TLS, `resolvectl revert`, authenticated time (NTS)**: they are checks of who is answering. `revert` would reset them silently.
- **`curl -k`, `-L`, `-o`; any port or path in addresses**: skip checks, follow login pages, write files, carry data out.
- **`nmcli --show-secrets`, `device wifi connect`, `connection add`, `delete`, `down`, `import`, `edit`; security, 802.1X, VPN and zone properties**: passwords, new networks, deletion, an editor, or firewall zones.
- **`nmcli networking connectivity check`**: it can change route priorities, so it is not a pure look.
- **`ip rule`, blackhole routes, other routing tables, `ip netns`, `ip -batch`**: used by VPNs and containers, or read files and start programs.
- **`netplan try`** waits for a key press; **`netplan get`** prints passwords, `show-file` does the same with blanks.
- **`systemctl stop`, `disable`, `mask`, `edit`**: only needed for undoing, or open an editor.
- **`timedatectl set-time`, `set-ntp`**: `set-time` is refused while network time is on; `date -u -s` and the chrony service do both jobs with one step each.
- **`iw reg set`**: a wrong country may break radio law. **`sysctl`**: IPv6 and packet size can be set per card with the listed commands. **Changing a card's hardware address to a free value**: can be used to pose as another device.
- **Module options and unloading by force, `rfkill block`, `ethtool` with fixed speeds or firmware**: hard to undo or able to cut the card off.
- **Desktop proxy and settings in home folders**: private user files; the person is asked (`desktop-proxy`).
- **Installing packages, restarting the computer**: on the person's menu only.

## Sources
- Ubuntu Server: [configuring networks](https://ubuntu.com/server/docs/explanation/networking/configuring-networks/), [chrony client](https://documentation.ubuntu.com/server/how-to/networking/chrony-client/)
- netplan: [YAML reference](https://netplan.readthedocs.io/en/stable/netplan-yaml/), [set](https://netplan.readthedocs.io/en/stable/netplan-set/), [apply](https://netplan.readthedocs.io/en/stable/netplan-apply/)
- NetworkManager: [nmcli](https://networkmanager.dev/docs/api/latest/nmcli.html), [settings](https://networkmanager.dev/docs/api/latest/nm-settings-nmcli.html), [NetworkManager.conf](https://networkmanager.dev/docs/api/latest/NetworkManager.conf.html)
- systemd: [networkctl](https://www.freedesktop.org/software/systemd/man/latest/networkctl.html), [resolvectl](https://www.freedesktop.org/software/systemd/man/latest/resolvectl.html), [resolved.conf](https://www.freedesktop.org/software/systemd/man/latest/resolved.conf.html), [systemctl](https://www.freedesktop.org/software/systemd/man/latest/systemctl.html), [journalctl](https://www.freedesktop.org/software/systemd/man/latest/journalctl.html), [timedatectl](https://www.freedesktop.org/software/systemd/man/latest/timedatectl.html)
- chrony: [chronyc](https://chrony-project.org/doc/4.8/chronyc.html), [chrony.conf](https://chrony-project.org/doc/4.8/chrony.conf.html)
- Man pages: [ip-link](https://man7.org/linux/man-pages/man8/ip-link.8.html), [ip-address](https://man7.org/linux/man-pages/man8/ip-address.8.html), [ip-route](https://man7.org/linux/man-pages/man8/ip-route.8.html), [ip-neighbour](https://man7.org/linux/man-pages/man8/ip-neighbour.8.html), [ethtool](https://man7.org/linux/man-pages/man8/ethtool.8.html), [modprobe](https://man7.org/linux/man-pages/man8/modprobe.8.html), [rfkill](https://man7.org/linux/man-pages/man8/rfkill.8.html), [ping](https://man7.org/linux/man-pages/man8/ping.8.html), [curl](https://curl.se/docs/manpage.html), [ufw](https://manpages.ubuntu.com/manpages/resolute/man8/ufw.8.html), [nft](https://manpages.debian.org/stable/nftables/nft.8.en.html), [update-ca-certificates](https://manpages.ubuntu.com/manpages/resolute/man8/update-ca-certificates.8.html)

Read in part for this list: Ubuntu's network and chrony pages, netplan (all three), nmcli, NetworkManager.conf, networkctl, resolvectl, chronyc. The other pages were only checked to exist, because the tools' own help in the image gave the exact syntax. Ubuntu's desktop help was not reachable (error 503), so the laptop part rests on NetworkManager's manual. Statements here without a page behind them come from general knowledge.

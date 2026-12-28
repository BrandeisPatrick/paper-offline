# Test bed

Two emulated machines (QEMU, no hardware support) in one container started with `--network none --cap-drop ALL`:

- **target**: Ubuntu 26.04, the machine that breaks. A wired card and a simulated Wi-Fi card lead to the world, nowhere else.
- **world**: plays router (DHCP, DNS), Wi-Fi access points, internet and the big model. It logs every code that arrives.

The host program talks to both over a serial channel (QEMU guest agent), never over the network under test.
All names, addresses, passwords and certificates are made up. Clocks run on virtual time, apart from this machine's clock.

| Part | What it does |
|---|---|
| `DESIGN.md` | The rules of the test |
| `list/` | The only commands a helper may use, and the menu of requests to a person |
| `target/gate.py` | The filter: lets through only what is on the list |
| `target/undo.py` | Saves the found state and brings it back, also by itself when the outside goes silent |
| `target/photo.py`, `target/probes.py` | Record the state of the machine and what works on it |
| `host/case.py`, `host/session.py`, `host/check.py` | Prepare a case, run one try, judge it |
| `host/check_kind.py`, `KINDS.md` | How a kind of fault is written, and the rules it must pass |
| `build_images.sh OUTDIR` | Builds the disks. Needs Docker and an Ubuntu 26.04 base image with the packages; see `Dockerfile.images` |

## Wi-Fi

The target has a second card, `wlan0`, that NetworkManager treats like any other. The access points are in the world machine, so nothing on the target can see or stop them.
Both cards come from the kernel's simulator (mac80211_hwsim). `wifi/airlink.c` runs in each machine and carries the frames over a second virtio-serial port; the host only
joins the two ports. A frame is acknowledged only if a card on the other side really took it.

- `p.cable(False)` pulls the target's network cable. `p.ap('start',0,name,password,'wpa2'|'wpa3'|'mixed'|'open',channel)`, `p.ap('stop',0)`, `p.ap('cut',0)` (like a pulled plug), `p.ap('list')`.
- `host/run_in_container.sh DISKS wifi_test.py` checks all of it. `wifi/build_airlink.sh DEBS` compiles the program. It is not kept in the public repository, so run this once before `build_images.sh`.
- Visible to someone who looks closely at the target: the service `testbed-radio`, the process `airlink`, the driver name mac80211_hwsim.

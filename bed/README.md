# Test bed

Two emulated machines (QEMU, no hardware support) in one container started with `--network none --cap-drop ALL`:

- **target**: Ubuntu 26.04, the machine that breaks. Its only network card leads to the world over a private socket.
- **world**: plays router (DHCP, DNS), internet and the big model. It logs every code that arrives.

The host program talks to both over a serial channel (QEMU guest agent), never over the network under test.
All names, addresses, passwords and certificates are made up. Clocks run on virtual time, apart from this machine's clock.

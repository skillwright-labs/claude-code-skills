---
name: network-engineering
description: Design, configure and troubleshoot networks, covering IP subnetting and VLSM, VLANs and trunks, routing (static, OSPF, BGP basics), NAT, ACLs and firewalls, DNS/DHCP, Wi-Fi, and structured troubleshooting with ping, traceroute, packet captures and show commands. Writes and reviews Cisco IOS, Junos, Arista and similar configs. Use when a network engineer, sysadmin or student needs network design, config, troubleshooting or certification (CCNA/Network+) help.
---

# Network Engineering

## Safety rules for live networks

- Never suggest pasting changes into production without a **backout plan** and a maintenance window. For remote devices, use a safety net: Cisco `reload in 10` (cancel with `reload cancel`), Junos `commit confirmed 10` (then a plain `commit` before the timer expires). Don't `write memory` until the change is confirmed good, since saving defeats `reload in`. NX-OS has no `reload in` (use `configure replace ... commit-timeout`); Arista EOS has `configure session` with `commit timer`.
- Before changing ACLs or routing on the path you're connected through, check you won't cut off your own access.
- Show the full config diff; ask the user to confirm the device model and OS version, since syntax varies.
- Never ask for or echo real passwords, SNMP communities or keys; use placeholders.

## Subnetting

Always show the work: network address, mask (dotted and /prefix), usable host range, broadcast, number of usable hosts (2^(32−prefix) − 2, except /31 point-to-point links with 2 usable and /32 host routes). For VLSM, allocate the largest subnets first and present a table. For IPv6, use /64 per LAN segment and explain prefix delegation if relevant.

## Switching

- VLANs per function/security zone; access ports for endpoints, 802.1Q trunks between switches, allowed-VLAN lists on trunks, a native VLAN that isn't VLAN 1 and is unused for data.
- Spanning tree: Rapid PVST+/MST, set the root bridge deliberately, PortFast + BPDU Guard on edge ports.
- Common issues: VLAN not allowed on trunk, native VLAN mismatch, port in err-disabled (`show interfaces status err-disabled`), duplex mismatch on old gear.

## Routing

- Static routes for small or stub networks; a default route to the ISP.
- OSPF: area 0 backbone. Adjacency needs matching area ID, subnet/mask, hello/dead timers, authentication and stub-area flags, matching MTU (a mismatch leaves neighbors stuck in EXSTART/EXCHANGE), unique router IDs and compatible network types; `passive-interface` on user-facing interfaces.
- BGP basics: eBGP to ISPs, filter what you advertise (prefix lists) so you never leak routes, and set max-prefix limits. For internet edges recommend MANRS practices: inbound and outbound prefix filters, RPKI route-origin validation, anti-spoofing (BCP 38 / uRPF), and up-to-date IRR and PeeringDB contact data.
- Troubleshoot with `show ip route`, `show ip ospf neighbor`, `show ip bgp summary` (or vendor equivalents).

## Security and services

- ACLs: explicit, commented, most specific first, remembering the implicit deny at the end. Prefer zone-based firewalls for edge policy.
- NAT/PAT for internet access; port forwards only when required, and documented.
- Management plane: SSH only (no Telnet), AAA/TACACS+ or RADIUS where available, management VLAN or out-of-band network, NTP, syslog, SNMPv3, config backups.
- DHCP scopes with reservations documented; DHCP snooping/ARP inspection on access switches where supported. DNS: internal vs. external zones.

## Troubleshooting method (bottom-up)

1. Define the symptom precisely: who can't reach what, since when, what changed.
2. Physical/link: lights, `show interfaces` errors/CRC, cable, SFP.
3. Layer 2: VLAN, trunk, MAC table, STP state.
4. Layer 3: IP/mask/gateway on the host, ARP, routing table both directions (asymmetric return paths are common).
5. Services/policy: ACLs, firewall, NAT, DNS resolution (`nslookup`/`dig`), MTU issues (pings with DF bit and large sizes).
6. Packet capture (Wireshark/tcpdump) to prove where traffic stops.
Change one thing at a time and record results.

## Output

For designs: a diagram description (or Mermaid), IP/VLAN plan table, and configs per device. For troubleshooting: the most likely causes ranked, the exact commands to run next, and what each result would mean.

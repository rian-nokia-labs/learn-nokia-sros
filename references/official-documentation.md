# Official documentation

Lessons are checked against SR OS Release 26.7. The public catalog is [documentation.nokia.com](https://documentation.nokia.com/). Local PDF copies used while writing these drafts live in the NokiProd checkout at `pdf-repo/`. Those bytes are not part of this repository.

Do not paste long excerpts. Cite the document number and the section.

| Needed for | Document | Local file or URL |
| --- | --- | --- |
| Login, candidate, commit, files, BOF | System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01 | `nokia-sr-os-system-management-guide-26.7.r1.pdf` |
| MD-CLI session modes, `configure private`, `compare`, `commit` | MD-CLI User Guide, Editing configuration, Release 26.7 | https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html |
| MD-CLI syntax, including `configure port connector breakout` | MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01 | `nokia-sr-os-md-cli-command-reference-26.7.r1.pdf` |
| Show commands | Clear, Monitor, Show, and Tools Command Reference for 26.7 | Confirm the exact file on the doc portal before a lesson is marked reviewed |
| Connector and breakout port names, Ethernet mode, encapsulation | Interface Configuration Guide 26.7.R1, 3HE 22305 AAAB TQZZA 01, Port types | https://documentation.nokia.com/sr/26-7/7750-sr/books/interface-configuration/ports.html |
| Router interfaces and static routes | Router Configuration Guide 26.7.R1, IP router configuration | https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html |
| OSPF, BGP, IS-IS, and route policy | Unicast Routing Protocols Guide 26.7.R1 | https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html , https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/is-is.html , and the route-policies chapter beside them |
| EVPN-VXLAN VPLS | Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 2) | `nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf` |
| VPRN service | Layer 3 Services Guide 26.7.R1, 3HE 22307 AAAB TQZZA 01, VPRN service | https://documentation.nokia.com/sr/26-7/7x50-shared/layer-3-services/vprn-service.html |
| LDP, MPLS, and RSVP interfaces | MPLS Guide 26.7, Label Distribution Protocol | https://documentation.nokia.com/sr/26-7/7x50-shared/mpls/label-distribution-protocol-mpls.html |
| PIM and IGMP | Multicast Routing Protocols Guide 26.7, PIM | https://documentation.nokia.com/sr/26-7/7x50-shared/multicast/pim.html |
| MD-CLI routing examples | Unicast Routing Protocols Advanced Configuration Guide for MD-CLI, up to 26.7.R2 | `nokia-sr-os-unicast-routing-protocols-advanced-configuration-guide-md-cli-26.7.r2.pdf` |
| What changed since older training slides | SR OS 26.7.R1 and 26.7.R2 release notes | Fetch from the doc portal. Not yet stored in the local PDF index |
| Deploy, license, port names, partial config | Containerlab Nokia SR OS kind | https://containerlab.dev/manual/kinds/sros/ |

## Still open before lab 01 can be marked reviewed

- The 26.7 release notes are not in the local PDF index.
- The Clear, Monitor, Show, and Tools Command Reference file name is not pinned yet. `show version`, `show card`, and `show card state` were run from this repository on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Lessons that use them stay `draft`.

## Commands these drafts rely on

| Command | Where it was read |
| --- | --- |
| Management interface configuration mode `model-driven` is the default these lessons use | System Management Guide 26.7.R1, section 3.1 |
| `configure private`, `compare`, `commit`, `exit all`, `discard` | MD-CLI User Guide 26.7, Editing configuration |
| `show system management-interface commit-history` | System Management Guide 26.7.R1, section 3.6 |
| `configure port <id> connector breakout`, option `c1-100g` | MD-CLI Command Reference Guide 26.7.R1, port commands |
| `configure port <id> ethernet mode` (`access`, `network`, `hybrid`) and `ethernet encap-type` (`null`, `dot1q`, `qinq`). Ethernet mode default is `network` | MD-CLI Command Reference Guide 26.7.R1, port commands, and Interface Configuration Guide 26.7.R1, Port types |
| `configure router "Base" interface` with `admin-state`, `port`, and `ipv4 primary` | Router Configuration Guide 26.7.R1, IP router configuration |
| `static-routes route <prefix> route-type unicast next-hop` | Same guide, and MD-CLI command reference router commands |
| `ospf <instance> area <area-id> interface` | MD-CLI command reference. Interfaces are not added to OSPF until configured |
| Model-driven eBGP rejects routes until an accept policy matches | Unicast Routing Protocols Guide 26.7.R1, BGP chapter. `default-action action-type accept` is a mandatory action-type in the policy-options command reference |
| `configure router bgp preference` default 170 | MD-CLI Command Reference Guide 26.7.R1, router commands. The 2026-12-29 route-table show printed OSPF preference 10 and did not print 170 |
| A BGP neighbor that is not on a local subnet uses the system address as its source | Unicast Routing Protocols Guide 26.7.R1, BGP sessions. Lab 12 uses that source for iBGP and sets no `local-address` |
| `configure router isis area-address` and `interface interface-type point-to-point` | Unicast Routing Protocols Guide 26.7.R1, IS-IS. Only the area ID is configurable. The system ID is derived from the system or router ID and is not configurable. The selector is 00. `info detail` shows `admin-state enable`, `level-capability 1/2`, `ipv4-routing true`, and `ipv6-routing false`. There are no default interfaces. The book's interface example leaves `interface "system"` empty and sets `interface-type point-to-point` on a link |
| `show router isis adjacency` and `show router isis interface` | Clear, Monitor, Show, and Tools Command Reference 26.7. Adjacency state includes `Up`. Interface type `p2p` is point-to-point. Lab 11 has not been run |
| iBGP in one AS, neighbor the peer system address, no accept policy | Unicast Routing Protocols Guide 26.7.R1, BGP. `ebgp-default-reject-policy` is the eBGP reject. The same source-address sentence above covers the system address. Lab 12 has not been run |
| `configure router bgp group family evpn` and `rapid-update evpn` | MD-CLI Command Reference Guide 26.7.R1, router commands. The group's `family ipv4` default is false |
| `configure service vpls` with `vxlan instance vni`, `bgp` route distinguisher and route target, and `bgp-evpn vxlan admin-state enable` | Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, EVPN for VXLAN Tunnels (Layer 2) |
| `configure service vpls sap` | Same guide, PE-1 example: an empty `sap 1/2/1:1 { }` on a dot1q port. MD-CLI Command Reference Guide 26.7.R1, service commands. A SAP needs an access port |
| `configure router bgp group family vpn-ipv4` | MD-CLI Command Reference Guide 26.7.R1, router commands. Same `family` container as `evpn` and `ipv4`. Lab 08 sets `vpn-ipv4 true` and does not set `ipv4` |
| `configure router "Base" mpls` and `rsvp` interface `admin-state` | MD-CLI Command Reference Guide 26.7.R1, router commands. An MPLS interface must exist and be enabled, and a corresponding RSVP interface must also be configured. Interface `admin-state` default is enable |
| `configure router "Base" ldp interface-parameters interface` | MPLS Guide 26.7, Label Distribution Protocol, and the MD-CLI command reference. Interface `admin-state` default is enable. Lab 08 also sets `ipv4 admin-state enable` |
| `configure service vprn bgp-ipvpn mpls` with a route distinguisher, `vrf-target`, and `auto-bind-tunnel resolution-filter ldp` | Layer 3 Services Guide 26.7.R1, 3HE 22307 AAAB TQZZA 01, VPRN service. The MPLS block's shape is the PE example in EVPN for VXLAN Tunnels (Layer 3) |
| VPRN interface `loopback` instead of `sap` | Layer 3 Services Guide 26.7.R1, VPRN service. The command reference also has an empty `loopback` container under `network-interface`. Lab 08 uses `interface` and has not been run |
| `configure router "Base" pim` with `apply-to none`, named interfaces, and `rp ipv4 static` | Multicast Routing Protocols Guide 26.7, PIM. `configure router pim ipv4 admin-state` default is enable. Candidate BSR and candidate RP default is disable |
| `configure router igmp interface static group starg` | MD-CLI Command Reference Guide 26.7.R1. `source` or `starg` is required. A static group on the point-to-point link toward the RP does not generate a join. `configure router igmp admin-state` default is enable. On `TiMOS-B-26.7.R1`, Base interface `loopback { }` was CLI `#2002` and `loopback true` was `MGMT_CORE #2201`. Lab 10 pastes neither line |
| `show router pim neighbor`, `show router pim interface`, `show router pim group`, `show router igmp static` | Clear, Monitor, Show, and Tools Command Reference 26.7. Lab 09's 2026-12-29 run printed a PIM neighbor on `"to-peer"`. Lab 10's group shows have not succeeded. `show router igmp static` with IGMP unconfigured prints CLI `#2005` |

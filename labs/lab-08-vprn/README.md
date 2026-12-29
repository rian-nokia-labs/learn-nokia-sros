---
title: "Lab 08 — VPRN"
slug: lab-08-vprn
phase: "05-services"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/05-services/vprn.md
  - ../../docs/04-routing/ospf.md
  - ../../docs/04-routing/bgp.md
docs:
  - title: "Layer 3 Services Guide, VPRN service"
    document: "3HE 22307 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/layer-3-services/vprn-service.html"
  - title: "Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, EVPN for VXLAN Tunnels (Layer 3)"
    document: "3HE 20793 AAAH TQZZA"
    source: "nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf"
  - title: "MPLS Guide, Label Distribution Protocol"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/mpls/label-distribution-protocol-mpls.html"
  - title: "Unicast Routing Protocols Guide, BGP sessions"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html"
  - title: "MD-CLI Command Reference Guide, router and service commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "System Management Guide, system-provisioned objects"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/system-management/model-driven-management-interfaces.html"
---

# Lab 08 — VPRN

Path row 9.

## What you will learn

How to build one VPRN on two routers and see the peer loopback in that VPRN's route table.

## Why this matters

Labs 01–07 put every IPv4 address in `router "Base"`. A VPRN is its own routing instance. The link between the routers stays in the Base router. The prefix you look up at the end is inside the VPRN.

## Before you start

Read [VPRN](../../docs/05-services/vprn.md). Deploy this lab's topology. Do not continue the lab 05 session. That session is eBGP between AS 65001 and AS 65002. Do not continue the lab 06 session. This lab is iBGP in AS 65000 on topology `sros-vprn`.

## Concepts

Both routers use AS 65000. The iBGP neighbor is the peer system address: `192.0.2.20` on r1, `192.0.2.10` on r2. That address is not on the local link, so the BGP source is the system address. The Unicast Routing Protocols Guide states that rule. This lab does not set `local-address`.

The group sets `family vpn-ipv4 true`. It does not set `ipv4`. The command reference default for the group's `family ipv4` is false. This lab sets the VPN-IPv4 family explicitly. There is no import or export policy on the BGP group. Lab 05's accept policy was for an eBGP session.

The VPRN is `"VPRN1"`, service-id 1, customer `"1"`. Customer `"1"` is already on the router. This lab does not create it. A route distinguisher has to be defined, and the VPRN has to be administratively up, before the service is operationally active. The distinguisher is the local system address plus `:1`. The `vrf-target` community `target:65000:1` is the same on both routers. That community is the simplified route target. A VRF policy overrides it. This lab does not configure one. If the peer prefix is still missing after the BGP wait below, stop. Do not add a policy in this lesson.

The service binds its transport with `auto-bind-tunnel` and `resolution-filter ldp true`. That is the LDP choice in the Layer 3 EVPN example. The longer example on that page also attaches a routed VPLS. This lab advertises a loopback inside the VPRN instead. Interface `"loop"` uses the loopback command instead of a SAP. r1's address is `198.51.100.1/32`. r2's address is `198.51.100.2/32`.

The Base router still needs MPLS, RSVP, and LDP before that tunnel exists. An MPLS interface has to be created and enabled, and a corresponding RSVP interface has to be configured. This lab enables MPLS, RSVP, and LDP, and names interface `"system"` and interface `"to-peer"` under each. LDP's interface `admin-state` default is enable. This lab also sets `ipv4 admin-state enable` on those LDP interfaces. The port stays mode `network`, and `encap-type` stays unset, so the /31 stays untagged. This lab does not change the MTU.

This repository has not run this lab. The route-table row, the LDP session, and any ping inside the VPRN are checks to record, not results already seen.

## Topology

```text
r1 system 192.0.2.10  ---- 1/1/c1/1 ----  system 192.0.2.20 r2
   AS 65000                                      AS 65000
   VPRN1 198.51.100.1/32                         VPRN1 198.51.100.2/32
```

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. Use two routers. Do not keep the AS numbers from lab 05. Leave the link encapsulation unset.

## On Containerlab

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1 and r2 at the addresses Containerlab prints. Stay in the MD-CLI. `show card state` should show MDA `1/1` as `me12-100gb-qsfp28`. Wait until the operational state is `up` before you commit the breakout. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)`.

This repository has not deployed `sros-vprn`.

## Configure

On r1, commit the underlay and stop. Ping `192.0.2.20` before the VPRN.

```md-cli
configure private
port 1/1/c1 {
    admin-state enable
    connector {
        breakout c1-100g
    }
}
port 1/1/c1/1 {
    admin-state enable
    ethernet {
        mode network
    }
}
router "Base" {
    router-id 192.0.2.10
    interface "system" {
        admin-state enable
        ipv4 {
            primary {
                address 192.0.2.10
                prefix-length 32
            }
        }
    }
    interface "to-peer" {
        admin-state enable
        port 1/1/c1/1
        ipv4 {
            primary {
                address 192.0.2.0
                prefix-length 31
            }
        }
    }
    ospf 0 {
        admin-state enable
        area 0.0.0.0 {
            interface "to-peer" {
                admin-state enable
                interface-type point-to-point
            }
            interface "system" {
                admin-state enable
                passive true
            }
        }
    }
}
compare
commit
exit all
```

On r2, three underlay leaves change. The port, the breakout, `mode network`, the interface names, and the OSPF block stay. Leave `encap-type` unset.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `router-id` | `192.0.2.10` | `192.0.2.20` |
| system `address` | `192.0.2.10` | `192.0.2.20` |
| link `address` on `"to-peer"` | `192.0.2.0` | `192.0.2.1` |

Before the service candidate, `show router "Base" ospf neighbor` should say `Full` and the peer system address should answer ping. On r1 that ping is `192.0.2.20`. On r2 it is `192.0.2.10`. If the neighbor is not `Full`, wait and ping again. A ping in the same moment as this commit can lose the first echoes and print `No route to destination`. Do not commit the VPRN on a partial ping.

When that ping works, on r1:

```md-cli
configure private
router "Base" {
    autonomous-system 65000
    mpls {
        admin-state enable
        interface "system" {
            admin-state enable
        }
        interface "to-peer" {
            admin-state enable
        }
    }
    rsvp {
        admin-state enable
        interface "system" {
            admin-state enable
        }
        interface "to-peer" {
            admin-state enable
        }
    }
    ldp {
        admin-state enable
        interface-parameters {
            interface "system" {
                admin-state enable
                ipv4 {
                    admin-state enable
                }
            }
            interface "to-peer" {
                admin-state enable
                ipv4 {
                    admin-state enable
                }
            }
        }
    }
    bgp {
        admin-state enable
        group "vpn" {
            admin-state enable
            peer-as 65000
            family {
                vpn-ipv4 true
            }
        }
        neighbor "192.0.2.20" {
            admin-state enable
            group "vpn"
        }
    }
}
service {
    vprn "VPRN1" {
        admin-state enable
        service-id 1
        customer "1"
        bgp-ipvpn {
            mpls {
                admin-state enable
                route-distinguisher "192.0.2.10:1"
                vrf-target {
                    community "target:65000:1"
                }
                auto-bind-tunnel {
                    resolution filter
                    resolution-filter {
                        ldp true
                    }
                }
            }
        }
        interface "loop" {
            admin-state enable
            loopback { }
            ipv4 {
                primary {
                    address 198.51.100.1
                    prefix-length 32
                }
            }
        }
    }
}
compare
commit
exit all
```

`compare` must show MPLS, RSVP, LDP, the BGP neighbor, and the VPRN before you commit. If it shows a BOF change, `discard` and start again. If the commit rejects `loopback` on interface `"loop"`, stop and record the message. Do not move the address onto a SAP. The command reference also has an empty `loopback` container under `network-interface`. Do not switch to that context until the error says this interface does not accept `loopback`.

On r2, the underlay substitutions above still apply. Three more leaves change.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `neighbor` | `"192.0.2.20"` | `"192.0.2.10"` |
| `route-distinguisher` | `"192.0.2.10:1"` | `"192.0.2.20:1"` |
| loopback `address` | `198.51.100.1` | `198.51.100.2` |

AS `65000`, route target `target:65000:1`, service `"VPRN1"`, customer `"1"`, and group `"vpn"` stay. There is still no import or export policy.

## Verify

Before the service commit, on each router:

```text
show router "Base" ospf neighbor
ping 192.0.2.20
```

From r2, ping `192.0.2.10`. Wait for `Full` and 5 received.

After both service commits, wait about a minute, then on r1:

```text
show router "Base" bgp summary
show router ldp session
show router "VPRN1" interface "loop"
show router "VPRN1" route-table 198.51.100.2/32
```

On r2, the route-table prefix is `198.51.100.1/32`. The neighbor block is at the bottom of `show router "Base" bgp summary`, after a long list of counters. Read the family column for the VPN-IPv4 family. This repository has not run that show, so a parenthetical token is not quoted here. The summary does not print the word Established. `0/0/0` while `Up/Down` is still under about a minute is the same wait as lab 05 and lab 06. A running `Up/Down` timer means the session is up.

`show router ldp session` is the LDP check. The peer to look for is the system address. If that keyword is rejected, use `?` under `show router ldp` and record the command that lists sessions.

The required VPRN check is the route table. The Layer 3 Services Guide calls an imported VPN route `bgp-vpn`. This repository has not run the show. If the protocol column uses a different word, record that word. The command reference says a VRF-imported BGP-VPN route uses BGP preference 170. Lab 05's route-table show did not print 170. Do not require 170 in this output until you have seen the column.

To ping inside the VPRN, use `ping ?` and read the keyword that names a router instance. This repository has not run that ping. Do not treat a guessed keyword as a failed check.

## Expected results

This repository has not run lab 08. There is no sample output. Status stays `draft`.

The checks to record on a run are an OSPF neighbor in state `Full`, an LDP session to the peer system address, a BGP neighbor whose family column shows the VPN-IPv4 family, interface `"loop"` in the VPRN, and the peer /32 in `show router "VPRN1" route-table`.

## If it fails

| What you see | What to check |
| --- | --- |
| MDA `1/1` says `booting` or `provisioned` | Wait until the operational state is `up`. `1/2` can stay `(not equipped)`. |
| The system ping is short of 5 received, or it says `No route to destination` | The OSPF neighbor is not `Full` yet. Wait and ping again. Do not commit the VPRN. |
| `show router ldp session` has no peer | MPLS, RSVP, and LDP each have `admin-state enable`, and each names interface `"system"` and interface `"to-peer"`. Do not treat the VPRN route as failed while LDP has no peer. If the show keyword differs, use `?`. |
| The BGP session stays down | The neighbor is the peer system address, both AS numbers are 65000, and the group has `family vpn-ipv4 true`. |
| `0/0/0` while `Up/Down` is still under a minute | Wait. Repeat the summary. Do not add a policy during this window. |
| After about a minute the peer /32 is still missing from the VPRN route table | Stop. Do not add a policy in this lesson. Both sides need a route distinguisher, `vrf-target` community `target:65000:1`, `auto-bind-tunnel` with `ldp true`, and `admin-state enable` on the VPRN. |
| The commit rejects `loopback` on interface `"loop"` | Stop and record the message. Do not add a SAP. Do not move the interface to `network-interface` until that message says this context is wrong. |
| The VPRN commit names customer `"1"` as missing | That customer is system-provisioned. Do not create a second customer. Read the commit message and stop. |

## Check yourself

- Which routing instance owns `192.0.2.0/31`, `Base` or `"VPRN1"`?
- What object inside the VPRN holds `198.51.100.1/32`?
- The peer /32 is missing after the one-minute wait. Do you add a route policy?

## Put it back

On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from this directory removes the nodes. On hardware, enter `configure private`, delete `service vprn "VPRN1"`, delete the BGP group and neighbor you added, and delete the MPLS, RSVP, and LDP configuration you added. `compare`, then `commit`. Do not factory-reset the router. Do not run `containerlab destroy` on hardware.

## Related pages

- [VPRN](../../docs/05-services/vprn.md)
- [Service concepts](../../docs/05-services/service-concepts.md)
- [Lab 06](../lab-06-evpn-vxlan/README.md)

## References

- Layer 3 Services Guide 26.7.R1, 3HE 22307 AAAB TQZZA 01, VPRN service. A route distinguisher is required, and the VPRN has to be administratively up, before it is operationally active. A `vrf-target` is the simplified route target. VRF policies override it. A VPRN interface becomes a loopback by using the loopback command instead of the sap command. The guide calls an imported VPN route `bgp-vpn`.
- Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 3). The MPLS block used here is `bgp-ipvpn mpls` with `auto-bind-tunnel` and `resolution-filter ldp true`. This lab does not copy that chapter's routed VPLS.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router bgp group family vpn-ipv4`. The group's `family ipv4` default is false. An MPLS interface must be enabled, and a corresponding RSVP interface must also be configured. LDP interface `admin-state` default is enable. `configure service vprn network-interface loopback` is an empty container on a different interface context. VRF-imported BGP-VPN routes use BGP preference 170. Lab 05's route-table show did not print 170.
- MPLS Guide 26.7, Label Distribution Protocol. LDP is configured on the interfaces that form the session. The guide's interface detail shows `transport-address system`. This lab does not set that leaf.
- Unicast Routing Protocols Guide 26.7.R1, BGP sessions. A neighbor that is not on a local subnet uses the system address as the BGP source.
- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, system-provisioned configuration objects. `configure service customer "1"` is already present.

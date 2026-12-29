---
title: "Lab 06 — EVPN-VXLAN"
slug: lab-06-evpn-vxlan
phase: "05-services"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/05-services/vpls.md
  - ../../docs/04-routing/ospf.md
  - ../../docs/04-routing/bgp.md
docs:
  - title: "Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, EVPN for VXLAN Tunnels (Layer 2)"
    document: "3HE 20793 AAAH TQZZA"
    source: "nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf"
  - title: "Unicast Routing Protocols Guide, BGP sessions"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html"
  - title: "System Management Guide, system-provisioned objects"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/system-management/model-driven-management-interfaces.html"
---

# Lab 06 — EVPN-VXLAN

Path row 7.

## What you will learn

How to build one VPLS between two routers and see the VXLAN destination that EVPN creates.

## Why this matters

The address you ping stays on the Base router. The VPLS is a service. This topology has one port, and that port is the link between the routers, so there is no customer attachment to ping through the service. The check is the EVPN session and the VXLAN destination.

## Before you start

Read [VPLS](../../docs/05-services/vpls.md). Deploy this lab's topology. Do not continue the lab 05 session. That session is eBGP between AS 65001 and AS 65002. This lab is iBGP in AS 65000.

## Concepts

Both routers use AS 65000. The iBGP neighbor is the peer system address: `192.0.2.20` on r1, `192.0.2.10` on r2. That address is not on the local link, so the BGP source is the system address. The Unicast Routing Protocols Guide states that rule.

The group sets `family evpn true`. It does not set `ipv4`. The command reference default for the group's `family ipv4` is false. There is no import or export policy. The advanced guide's iBGP EVPN group has none. Lab 05's accept policy was for an eBGP session.

The VPLS is `"VPLS1"`, service-id 1, customer `"1"`. Customer `"1"` is already on the router. The System Management Guide lists `configure service customer "1"` as a system-provisioned object. This lab does not create it.

VNI 1 is the same on both routers. The route distinguisher is the local system address plus `:1`. The route target `target:65000:1` is the same on both. `bgp-evpn vxlan 1 admin-state enable` is what makes EVPN advertise the inclusive multicast route. The guide says that route is sent even when no SAP is up, and the peer's route creates the VXLAN binding.

The same guide says the network port MTU has to be at least 50 bytes above the service MTU, or 54 bytes when the port encapsulation is dot1q. This lab does not change the MTU. The port is mode `network`, and `encap-type` is left unset.

## Topology

```text
r1 system 192.0.2.10  ---- 1/1/c1/1 ----  system 192.0.2.20 r2
   AS 65000                                      AS 65000
   VPLS1 VNI 1                                   VPLS1 VNI 1
```

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. Use two routers. Do not keep the AS numbers from lab 05.

## On Containerlab

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1 and r2 at the addresses Containerlab prints. Stay in the MD-CLI. `show card state` should show MDA `1/1` as `me12-100gb-qsfp28`. Wait until the operational state is `up` before you commit the breakout. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)`.

## Configure

On r1, commit the underlay and stop. Ping `192.0.2.20` before the service.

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

On r2, three underlay leaves change. The port, the breakout, `mode network`, the interface names, and the OSPF block stay.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `router-id` | `192.0.2.10` | `192.0.2.20` |
| system `address` | `192.0.2.10` | `192.0.2.20` |
| link `address` on `"to-peer"` | `192.0.2.0` | `192.0.2.1` |

Before the service candidate, `show router "Base" ospf neighbor` should say `Full` and the peer system address should answer ping. On r1 that ping is `192.0.2.20`. On r2 it is `192.0.2.10`. If the neighbor is not `Full`, wait and ping again. A ping in the same moment as this commit can lose the first echoes and print `No route to destination`. Do not commit the VPLS on a partial ping.

When that ping works, on r1:

```md-cli
configure private
router "Base" {
    autonomous-system 65000
    bgp {
        admin-state enable
        rapid-update {
            evpn true
        }
        group "evpn" {
            admin-state enable
            peer-as 65000
            family {
                evpn true
            }
        }
        neighbor "192.0.2.20" {
            admin-state enable
            group "evpn"
        }
    }
}
service {
    vpls "VPLS1" {
        admin-state enable
        service-id 1
        customer "1"
        vxlan {
            instance 1 {
                vni 1
            }
        }
        bgp 1 {
            route-distinguisher "192.0.2.10:1"
            route-target {
                export "target:65000:1"
                import "target:65000:1"
            }
        }
        bgp-evpn {
            vxlan 1 {
                admin-state enable
                vxlan-instance 1
            }
        }
    }
}
compare
commit
exit all
```

On r2, two service leaves change.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `neighbor` | `"192.0.2.20"` | `"192.0.2.10"` |
| `route-distinguisher` | `"192.0.2.10:1"` | `"192.0.2.20:1"` |

AS `65000`, route target `target:65000:1`, VNI `1`, service `"VPLS1"`, customer `"1"`, and group `"evpn"` stay. There is still no import or export policy.

`compare` must show the VPLS and the BGP neighbor before you commit. If it shows a BOF change, `discard` and start again.

## Verify

Before the service commit, on each router:

```text
show router "Base" ospf neighbor
ping 192.0.2.20
```

From r2, ping `192.0.2.10`. Wait for `Full` and 5 received.

After both service commits, wait about a minute, then:

```text
show router "Base" bgp summary
show service vxlan
show service id 1 vxlan instance 1 destinations
```

Run those on r1 and on r2. The neighbor block is at the bottom of `show router "Base" bgp summary`, after a long list of counters. The family token is `(Evpn)`. `0/0/0 (Evpn)` with a running `Up/Down` timer, and `No Matching Entries` in the two service shows during that minute, is the same wait lab 05 documents. It is not the signal to stop. `show service vxlan` lists VTEPs. `show service id 1 vxlan instance 1 destinations` lists the binding learned from the inclusive multicast route, and then an Ethernet Segment table.

## Expected results

Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Both commits were accepted. Customer `"1"` was already present. No `local-address` and no policy were set. Status stays `draft`.

The first r1 underlay check was too early: no OSPF neighbor, then 5 transmitted and 2 received, with `No route to destination` on the early echoes. The retry was `Full` and 5 received. r2's first ping to `192.0.2.10` was already 5 received.

At `00h00m12s` on r1 the summary still said `Total EVPN Rem Rts : 0` and the neighbor line was:

```text
192.0.2.20
                65000       3    0 00h00m12s 0/0/0 (Evpn)
```

Both service shows said `No Matching Entries`. About a minute later, with no config change, r1 showed `Total EVPN Rem Rts : 1` and `Total EVPN Rem Act Rts : 1`:

```text
192.0.2.20
                65000       7    0 00h01m13s 1/1/1 (Evpn)
```

`show service vxlan` listed the peer system address. `u` is the legend `U=Used`.

```text
192.0.2.20                                1             0             u
Number of VTEPs: 1
```

The egress destination was oper `Up`, multicast `BUM`, and zero MACs:

```text
192.0.2.20                                          1          Up    BUM   0
Number of Egress VTEP, VNI : 1
```

The Ethernet Segment table under that same command stayed `No Matching Entries`. That empty table is the result for a VPLS with no Ethernet segment and no SAP. r2 at `00h01m14s` was `1/1/1 (Evpn)` toward `192.0.2.10`, with VTEP `192.0.2.10` and the same empty Ethernet Segment table.

## If it fails

| What you see | What to check |
| --- | --- |
| MDA `1/1` says `booting` or `provisioned` | Wait until the operational state is `up`. `1/2` can stay `(not equipped)`. |
| The system ping is short of 5 received, or it says `No route to destination` | The OSPF neighbor is not `Full` yet. Wait and ping again. Do not commit the VPLS. |
| The BGP session stays down | The neighbor is the peer system address, both AS numbers are 65000, and the group has `family evpn true`. |
| `0/0/0 (Evpn)` and `No Matching Entries` while `Up/Down` is still under a minute | Wait. Repeat the three service shows. Do not add a policy during this window. |
| After about a minute the EVPN routes are still empty | Stop. Do not add a policy in this lesson. The 2026-12-29 run reached `1/1/1 (Evpn)` with no policy. |
| The VPLS commit names customer `"1"` as missing | That customer is system-provisioned. Do not create a second customer. Read the commit message and stop. |
| No VXLAN destination after that minute | Both sides need VNI 1, the same route target, a route distinguisher, and `bgp-evpn vxlan 1 admin-state enable`, and the EVPN session has to be up. The Ethernet Segment table can still say `No Matching Entries`. |

## Check yourself

- Why is `192.0.2.0/31` not configured under the VPLS?
- After the second commit, which address should `show service vxlan` list as the peer VTEP?
- The Ethernet Segment table says `No Matching Entries` and the egress VTEP says `Up`. Is that the finished lab?

## Put it back

On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from this directory removes the nodes. On hardware, enter `configure private`, delete `service vpls "VPLS1"`, delete the BGP group and neighbor you added, `compare`, and `commit`. Do not factory-reset the router. Do not run `containerlab destroy` on hardware.

## Related pages

- [VPLS](../../docs/05-services/vpls.md)
- [Service concepts](../../docs/05-services/service-concepts.md)
- [Lab 05](../lab-05-bgp/README.md)

## References

- Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 2). The minimum is the VNI, the route distinguisher, the route target, and `bgp-evpn vxlan admin-state enable`. The inclusive multicast route creates the VXLAN binding. The network port MTU has to clear the service MTU by 50 bytes, or 54 when the encapsulation is dot1q.
- Unicast Routing Protocols Guide 26.7.R1, BGP sessions. A neighbor that is not on a local subnet uses the system address as the BGP source.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router bgp group family evpn`. The group's `family ipv4` default is false. `configure router bgp rapid-update evpn`.
- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, system-provisioned configuration objects. `configure service customer "1"` is already present.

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

SSH to r1 and r2 at the addresses Containerlab prints. Stay in the MD-CLI. `show card state` should show MDA `1/1` as `me12-100gb-qsfp28` and `up` before you commit the breakout.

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

On r2, use router-id and system address `192.0.2.20`, and link address `192.0.2.1`. Ping `192.0.2.10`.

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

On r2, the neighbor is `192.0.2.10` and the route distinguisher is `"192.0.2.20:1"`. The AS, the route target, the VNI, and the service name stay the same.

`compare` must show the VPLS and the BGP neighbor before you commit. If it shows a BOF change, `discard` and start again.

## Verify

```text
show router "Base" ospf neighbor
ping 192.0.2.20
show router "Base" bgp summary
show service vxlan
show service id 1 vxlan instance 1 destinations
```

Run the ping and the later shows from r1 after both commits. From r2, ping `192.0.2.10` and run the same shows. `show router "Base" bgp summary` is the EVPN session. `show service vxlan` lists VTEPs. `show service id 1 vxlan instance 1 destinations` lists the binding learned from the inclusive multicast route.

## Expected results

This repository has not run this lab. Do not treat a row in `show service vxlan` as something already seen on SR-SIM.

Before the second commit, the OSPF neighbor should be full and the peer system address should answer ping. That is the same underlay check lab 04 recorded on `nokia_srsim:26.7.R1`. After the second commit, look for the peer system address as a VTEP, and for a destination under service-id 1. The advanced guide says that destination appears when the inclusive multicast route arrives. Status stays `draft`.

## If it fails

| What you see | What to check |
| --- | --- |
| The system address does not ping | The OSPF neighbor is not full, or the system interface is missing under area `0.0.0.0`. |
| The BGP session stays down | The neighbor is the peer system address, both AS numbers are 65000, and the group has `family evpn true`. |
| The session is up and the EVPN routes stay empty | Stop. Do not add a policy in this lesson until a run shows the node requires one. |
| The VPLS commit names customer `"1"` as missing | That customer is system-provisioned. Do not create a second customer. Read the commit message and stop. |
| No VXLAN destination | Both sides need VNI 1, the same route target, a route distinguisher, and `bgp-evpn vxlan 1 admin-state enable`, and the EVPN session has to be up. |

## Check yourself

- Why is `192.0.2.0/31` not configured under the VPLS?
- After the second commit, which address should `show service vxlan` list as the peer VTEP?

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

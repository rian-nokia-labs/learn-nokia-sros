---
title: "Lab 04 — OSPF"
slug: lab-04-ospf
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../lab-03-static-routing/README.md
  - ../../docs/04-routing/ospf.md
docs:
  - title: "MD-CLI Command Reference Guide, router ospf"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# Lab 04 — OSPF

Path row 5.

## What you will learn

How to move the remote system address from a static route to OSPF area 0.

## Why this matters

The interface is already up. OSPF still does nothing until the interface is named under the area and the process is enabled.

## Before you start

Lab 03's ping to the far system address works. Read [OSPF](../../docs/04-routing/ospf.md).

## Concepts

OSPF instance 0, area `0.0.0.0`, the link interface as point-to-point, the system interface passive. Delete the static route in the same candidate.

## Topology

[Lab 02 topology](../lab-02-interface-configuration/topology.clab.yml), still addressed as in labs 02 and 03.

## On a physical router

Same two routers and the same lab ports.

## On Containerlab

No new topology. If the nodes were destroyed, repeat labs 02 and 03 first.

## Configure

On both routers, delete the static route that points at the peer's system address. On r1 that prefix is `192.0.2.20/32`. On r2 it is `192.0.2.10/32`.

`delete route <prefix> route-type unicast` is the key the 26.7.R1 node accepted. `compare` shows that route removed, including `admin-state enable`, and the OSPF interfaces added. The interface name is `to-peer`, the name lab 02 created.

> Type:

```md-cli
configure private
router "Base" {
    static-routes {
        delete route 192.0.2.20/32 route-type unicast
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

On r2, the deleted prefix is `192.0.2.10/32`. The OSPF block stays: instance `0`, area `0.0.0.0`, interface `"to-peer"` as `point-to-point`, and interface `"system"` with `passive true`.

Commit only when `compare` shows the static route leaving and OSPF arriving. If `show router "Base" ospf neighbor` is not `Full`, wait and ping again.

## Verify

> Type:

```text
show router "Base" ospf neighbor
show router "Base" route-table 192.0.2.20/32
ping 192.0.2.20
```

## Expected results

Seen on `nokia_srsim:26.7.R1`. The neighbor line on r1 was:

```text
to-peer                          192.0.2.20      Full       1    0       36
   0.0.0.0
```

The route table was `OSPF`, preference `10`, next hop `192.0.2.1`. Ping was 5 transmitted, 5 received. Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Status stays `draft`.

## If it fails

| What you see | What to check |
| --- | --- |
| No neighbor, or the state is not `Full` | Wait and repeat the show. Then check the area id, the link interface under the area, and `admin-state`. A ping before `Full` can lose the first echoes. |
| Neighbor is full and the /32 is missing | The system interface is not under the area, or it has no /32. |
| Route protocol is still static | The delete did not commit. `compare` again. |

## Check yourself

- Why is the system interface passive?
- What should `compare` show about the lab 03 route before you commit?

## Put it back

Leave OSPF up for lab 05. It is not required for the eBGP session, and removing it is optional. Do not factory-reset the hardware.

## Related pages

- [Lab 05](../lab-05-bgp/README.md)
- [BGP](../../docs/04-routing/bgp.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, `configure router ospf area interface`. Interfaces are not in OSPF until configured. `interface-type` includes `point-to-point`.

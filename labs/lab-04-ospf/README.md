---
title: "Lab 04 — OSPF"
slug: lab-04-ospf
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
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

The `delete` line is the MD-CLI list delete for that route key. If the CLI rejects the key order, use `?` under `static-routes` and delete the key it shows. Do not commit a half-deleted candidate.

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

```classic
# Refused while configuration-mode is model-driven.
# configure router ospf 0 area 0.0.0.0 interface "to-peer" interface-type point-to-point
# configure router ospf 0 area 0.0.0.0 interface "to-peer" no shutdown
# configure router ospf 0 no shutdown
```

`compare` should show the static route leaving and OSPF arriving. Commit only when both are in the diff.

## Verify

```text
show router "Base" ospf neighbor
show router "Base" route-table 192.0.2.20/32
ping 192.0.2.20
```

## Expected results

The neighbor is full. The route-table protocol for the far /32 is OSPF, not static. Ping still works. Draft until a 26.7 node shows that.

## If it fails

| What you see | What to check |
| --- | --- |
| No neighbor | The area id differs, the link interface is missing under the area, or `admin-state` is not enable. |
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

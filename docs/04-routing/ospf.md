---
title: "OSPF"
slug: ospf
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ../03-networking-basics/static-routing.md
docs:
  - title: "MD-CLI Command Reference Guide, router ospf"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# OSPF

## What you will learn

Where an interface is added to OSPF in SR OS.

## Why this matters

An interface with an IP address is not in OSPF until you name it under an area. The command reference says interfaces are not activated in OSPF by default.

## Concepts

The context is `configure router "Base" ospf <instance> area <area-id> interface <name>`. Lab 04 uses instance `0` and area `0.0.0.0`. It adds the link interface and the system interface. The system interface should be passive so it advertises the loopback and does not hunt for a neighbor on it.

```md-cli
ospf 0 {
    admin-state enable
    area 0.0.0.0 {
        interface "to-r2" {
            admin-state enable
            interface-type point-to-point
        }
        interface "system" {
            admin-state enable
            passive true
        }
    }
}
```

```classic
# Classic configuration is refused while configuration-mode is model-driven.
# Classic path: configure router ospf area <id> interface <name>
```

`interface-type point-to-point` is the command-reference keyword for an Ethernet link that has only two routers. Lab 04 sets it so the adjacency is not waiting on a DR election. Confirm the leaf on the node with `?` before you commit if the help text differs. This block is draft until the lab is run.

Remove the lab 03 static route in the same candidate. One protocol should own the remote system address when you look at the route table.

## Check yourself

- The link interface is up and no OSPF neighbor exists. Which configuration step have you not committed?
- After you delete the static route, which protocol name do you expect on the remote /32?

## Related pages

- [Static routing](../03-networking-basics/static-routing.md)
- [Lab 04](../../labs/lab-04-ospf/README.md)
- [BGP](bgp.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, `configure router ospf area interface`. Description: interfaces are not activated by default. `interface-type` includes `point-to-point`.

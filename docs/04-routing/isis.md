---
title: "IS-IS"
slug: isis
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../03-networking-basics/interfaces.md
docs:
  - title: "Unicast Routing Protocols Guide, IS-IS"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/is-is.html"
---

# IS-IS

## What you will learn

Where an interface is named under IS-IS, and that the area address is the only part of the NET you type.

## Why this matters

IS-IS does nothing until the instance has an area address and at least one interface. There are no default interfaces. The system ID is derived from the router ID. You do not type it.

## Concepts

The context is `configure router "Base" isis <instance>`. Lab 11 uses instance `0` and area address `49.0001` on both routers. Routers with a common area address form a Level 1 adjacency.

The NET has three parts. The area ID is 1 to 13 bytes, and it is the part you configure. The system ID is 6 bytes, derived from the system or router ID, and it is not configurable. The selector is 00.

`info detail` on a new instance shows `admin-state enable`, `level-capability 1/2`, `ipv4-routing true`, and `ipv6-routing false`. Lab 11 sets `admin-state enable` and leaves the other three at those defaults. With `1/2`, the adjacency table can list Level 1 and Level 2. Leave `level-capability` unset. Leave `system-id` unset. The guide's `info detail` shows `system-id 0000.0000.0000` while that leaf is unset. Lab 11 sets `router-id` to the system address. If a run still shows the zero value, stop and record it.

`interface "system"` is an empty container, so the /32 is in IS-IS. `interface "to-peer"` gets `interface-type point-to-point`. The system interface does not.

> Context only. Paste the block in [Lab 11](../../labs/lab-11-isis/README.md), not this one.

```md-cli
isis 0 {
    admin-state enable
    area-address [49.0001]
    interface "system" {
    }
    interface "to-peer" {
        admin-state enable
        interface-type point-to-point
    }
}
```

`area-address` is a leaf-list. The book's MD-CLI example writes it in brackets. Lab 11 uses one area. Lab 12 brings up iBGP on this same pair after the adjacency state is `Up`.

## Check yourself

- The link address pings, and `show router isis adjacency` has no row. Which configuration is still missing?
- Why is there no `system-id` line in the candidate?

## Related pages

- [Lab 11](../../labs/lab-11-isis/README.md)
- [BGP](bgp.md)
- [Learning path](../00-getting-started/learning-path.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, IS-IS. Only the area ID is configurable. The system ID is derived from the system or router ID. The selector is 00. At least one area address and one interface are required. There are no default interfaces. https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/is-is.html

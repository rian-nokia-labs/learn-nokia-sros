---
title: "Lab 11 — IS-IS"
slug: lab-11-isis
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/04-routing/isis.md
  - ../../docs/03-networking-basics/interfaces.md
docs:
  - title: "Unicast Routing Protocols Guide, IS-IS"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/is-is.html"
  - title: "Clear, Monitor, Show, and Tools Command Reference, IS-IS adjacency"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/cli-books/clear-monitor-show-tools-commands/cmst-a-commands.html"
  - title: "Clear, Monitor, Show, and Tools Command Reference, IS-IS interface"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/cli-books/clear-monitor-show-tools-commands/cmst-i-commands.html"
---

# Lab 11 — IS-IS

Path row 12.

## What you will learn

How to name the link and the system interface under IS-IS instance 0, with one area address, and ping the peer system address.

## Why this matters

An address on a router interface is not in IS-IS until that interface is named under the instance. The area address is the part of the NET you configure. The system ID is derived from the router ID.

## Before you start

Read [IS-IS](../../docs/04-routing/isis.md). Deploy this lab's topology. This pair is not the lab 02 pair and not the lab 09 pair.

## Concepts

Instance `0`. Both routers use area address `49.0001`. That shared area is what a Level 1 adjacency needs. `level-capability` stays unset. The guide's `info detail` default is `1/2`, so the adjacency table can list Level 1 and Level 2.

`interface "system"` is an empty container, so the /32 is in IS-IS. `interface "to-peer"` is `point-to-point`. Leave `system-id` unset. Leave `ipv6-routing` and `traffic-engineering` unset. There is no static route in this lab.

## Topology

```text
r1 system 192.0.2.10  ---- 1/1/c1/1 ----  system 192.0.2.20 r2
   area 49.0001                              area 49.0001
   192.0.2.0/31                              192.0.2.1/31
```

Lab 12 uses this same topology. Do not deploy a second pair for lab 12.

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. Use two routers. Leave the link encapsulation unset.

## On Containerlab

If this pair is already up, do not deploy again. Lab 12 reuses these nodes.

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1 and r2 at the addresses Containerlab prints. SSH prints the SR OS EULA, then `[/]` and the MD-CLI prompt. No keypress is required. Stay in the MD-CLI. `show card state` should show MDA `1/1` as `me12-100gb-qsfp28`. Wait until the operational state is `up` before you commit the breakout. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)`.

## Configure

On r1. One candidate holds the port, the addresses, the router ID, and IS-IS.

> Type:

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
}
compare
commit
exit all
```

On r2, three leaves change. The port, the breakout, `mode network`, the interface names, the area address, and `interface-type point-to-point` stay. Leave `encap-type` unset. Leave `system-id` and `level-capability` unset.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `router-id` | `192.0.2.10` | `192.0.2.20` |
| system `address` | `192.0.2.10` | `192.0.2.20` |
| link `address` on `"to-peer"` | `192.0.2.0` | `192.0.2.1` |

`compare` must show the port, both interfaces, and `isis 0` before you commit. If it shows a BOF change, `discard` and start again. A successful `commit` prints no success text. The `*` leaves the context line.

## Verify

From r1, the link ping is `192.0.2.1`. From r2, the link ping is `192.0.2.0`. The system ping waits until the adjacency state is `Up`.

> Type:

```text
show router "Base" interface "to-peer"
ping 192.0.2.1
show router "Base" isis adjacency
show router "Base" isis interface
show router "Base" route-table 192.0.2.20/32
ping 192.0.2.20
```

From r2, the route-table prefix and the system ping are `192.0.2.10`. The show guide's form is `show router isis adjacency` and `show router isis interface`. If the quoted `"Base"` form is rejected, use the show-guide form and record it.

## Expected results

This repository has not run lab 11. There is no sample output. Status stays `draft`.

Record the adjacency state. The show guide's working state is `Up`. The default `level-capability` is `1/2`, so the table can list Level 1 and Level 2. Both routers use area `49.0001`. Record the system ID the node prints. Record Oper State and Type on `"to-peer"` and on `"system"`. The show guide calls a point-to-point row `p2p`. Record the word this node prints.

`show router "Base" interface "to-peer"` uses header `Opr(v4/v6)`. `Up/Down` means IPv4 is up and IPv6 is down. This lab does not configure IPv6. The link ping can succeed before the adjacency is `Up`. The system ping is the reachability check: 5 transmitted, 5 received. Record the protocol column on the peer /32. Do not invent a preference.

## If it fails

| What you see | What to check |
| --- | --- |
| MDA `1/1` says `booting` or `provisioned` | Wait until the operational state is `up`. `1/2` can stay `(not equipped)`. |
| Adjacency state is not `Up` | The same `area-address` is on both routers, both interfaces are named, and `admin-state` is enable on the instance and on `"to-peer"`. Wait and repeat the show. A Level 1 adjacency needs the shared area. A Level 2 row can appear beside it. Leave `level-capability` unset. |
| `info` under `isis 0` still shows `system-id 0000.0000.0000` | Stop and record that line. The guide derives the system ID from the system or router ID and says the value is not configurable. Do not add a `system-id` line. |
| `"to-peer"` type is broadcast | `interface-type point-to-point` did not commit. Record the type word the node prints. |
| `area-address` is rejected | Stop and record the error. Do not add a `system-id` line. |
| The link ping works and the system ping does not | The adjacency is not `Up`, or `"system"` is missing under `isis 0`. Do not add a static route. |

## Check yourself

- Which part of the NET is in the candidate, and which part is derived?
- Why can the adjacency table list two levels when you did not set `level-capability`?

## Put it back

Leave this pair up through lab 12. To remove only IS-IS, enter `configure private`, delete `router "Base" isis 0`, `compare`, and `commit`. On SR-SIM, destroy the nodes only when lab 12 is finished:

```bash
containerlab destroy -t topology.clab.yml --cleanup
```

Do not run that on hardware.

## Related pages

- [IS-IS](../../docs/04-routing/isis.md)
- [Lab 12](../lab-12-ibgp/README.md)
- [Learning path](../../docs/00-getting-started/learning-path.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, IS-IS. Only the area ID is configurable. The system ID is derived from the system or router ID. The selector is 00. At least one area address and one interface are required. There are no default interfaces. `info detail` shows `admin-state enable`, `level-capability 1/2`, `ipv4-routing true`, and `ipv6-routing false`. The book's interface example leaves `interface "system"` empty and sets `interface-type point-to-point` on a link.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router isis adjacency`. State includes `Up`. `show router isis interface`. Type `p2p` is point-to-point.

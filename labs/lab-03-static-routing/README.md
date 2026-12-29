---
title: "Lab 03 — Static routing"
slug: lab-03-static-routing
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../lab-02-interface-configuration/README.md
  - ../../docs/03-networking-basics/static-routing.md
docs:
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Lab 03 — Static routing

Path row 4.

## What you will learn

How to put a /32 on the system interface and a static route toward the peer's /32.

## Why this matters

The system interface is the loopback these labs advertise. The route table's protocol column is what lab 04 changes from static to OSPF.

## Before you start

Lab 02 ping works. Read [Static routing](../../docs/03-networking-basics/static-routing.md).

## Concepts

`interface "system"` in the Base router. A static route whose next hop is the peer's link address.

## Topology

The [lab 02 topology](../lab-02-interface-configuration/topology.clab.yml). Do not deploy a second pair.

```text
r1 system 192.0.2.10/32
r2 system 192.0.2.20/32
```

## On a physical router

Same ports as lab 02. Same addresses.

## On Containerlab

Use the nodes that are already up. If you destroyed them, deploy lab 02's topology again and repeat lab 02.

## Configure

On r1:

```md-cli
configure private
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
    static-routes {
        route 192.0.2.20/32 route-type unicast {
            next-hop "192.0.2.1" {
                admin-state enable
            }
        }
    }
}
compare
commit
exit all
```

On r2, four leaves change. The interface name and both `admin-state enable` leaves stay.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `router-id` | `192.0.2.10` | `192.0.2.20` |
| system `address` | `192.0.2.10` | `192.0.2.20` |
| static `route` | `192.0.2.20/32` | `192.0.2.10/32` |
| `next-hop` | `"192.0.2.1"` | `"192.0.2.0"` |

An empty `next-hop "192.0.2.1" { }` commits and does not install a route. `show router "Base" static-route` then shows the prefix with `Act N`. The route table says `No. of Routes: 0`. Ping says `No route to destination`. Help lists `admin-state` as `enable|disable` and prints no default. `admin-state enable` is part of the paste, not a follow-up.

## Verify

```text
show router "Base" interface "system"
show router "Base" static-route
show router "Base" route-table 192.0.2.20/32
ping 192.0.2.20
```

Run those on r1. The static table should not say `Act N`. The route-table protocol is `Static`, preference 5.

## Expected results

Ping to `192.0.2.20` was 5 transmitted, 5 received after `admin-state enable`. The same ping with an empty next hop returned `No route to destination`. With `admin-state enable`, the static table on r1 was:

```text
192.0.2.20/32                                 0           1      5    NH   Y
   192.0.2.1                                   to-peer
```

`Act` was `Y`. The route table was `Static`, preference `5`, next hop `192.0.2.1`. `commit` printed no success text. Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Status stays `draft`.

## If it fails

| What you see | What to check |
| --- | --- |
| Static table shows `Act N`, route table is empty | The next hop has no `admin-state enable`. Add that leaf and commit again. |
| Link ping works, system ping fails | The static route is missing, inactive, or the next hop is not the peer's link address. |
| Route exists and ping fails | r2's system interface is down, or r2 has no route back to 192.0.2.10/32. |

## Check yourself

- What is the next hop on r1, and why is it not 192.0.2.20?
- Which column tells you the route is static?

## Put it back

Leave the static routes in place for lab 04. Lab 04 deletes them. Destroy only if you are stopping, and only on SR-SIM, using lab 02's topology file.

## Related pages

- [Lab 04](../lab-04-ospf/README.md)
- [Routing instances](../../docs/03-networking-basics/routing-instances.md)

## References

- Router Configuration Guide 26.7.R1, `static-routes route … next-hop` and interface `system`.

---
title: "Interfaces"
slug: interfaces
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ../02-sros-fundamentals/configuration-management.md
docs:
  - title: "MD-CLI Command Reference Guide, port commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Interfaces

## What you will learn

The difference between a port and a router interface, and what a connector breakout does.

## Why this matters

An IP address does not go on the port object. It goes on a router interface in the Base router, and that interface names the port it uses.

## Concepts

A port is the physical or breakout object under `configure port`. Its administrative state is `admin-state`. Until it is `enable`, the router interface bound to it stays down.

A connector is the cage. The command reference defines `configure port <id> connector breakout`. Setting the breakout creates the ports under that connector. `c1-100g` is one of the listed options: one 100 G port. The shared SR-SIM topology uses an MDA of type `me12-100gb-qsfp28` and lab 02 sets `c1-100g` so `1/1/c1/1` exists. A physical port with no `c` in the name has no breakout step.

A router interface is `configure router "Base" interface "<name>"`. The Router Configuration Guide shows `admin-state`, `port`, and `ipv4 primary address` plus `prefix-length` on that object.

```md-cli
configure router "Base" {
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
}
```

```classic
# Classic configuration is refused while configuration-mode is model-driven.
# Classic path: configure port and configure router interface.
# Classic enables an object with "no shutdown" rather than "admin-state enable".
```

## Check yourself

- You set the IPv4 address and ping still fails. Which object, the port or the router interface, can still be administratively down?
- On SR-SIM, why does lab 02 configure the connector before it configures `1/1/c1/1`?

## Related pages

- [IP addressing](ip-addressing.md)
- [Routing instances](routing-instances.md)
- [Lab 02](../../labs/lab-02-interface-configuration/README.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, port commands. `connector breakout` options include `c1-100g`.
- Router Configuration Guide 26.7.R1, IP router configuration. Interface `admin-state`, `port`, and `ipv4 primary`.

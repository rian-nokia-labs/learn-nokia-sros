---
title: "Interfaces"
slug: interfaces
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../02-sros-fundamentals/configuration-management.md
docs:
  - title: "MD-CLI Command Reference Guide, port commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Interface Configuration Guide, Port types"
    document: "3HE 22305 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/interface-configuration/ports.html"
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Interfaces

## What you will learn

The difference between a connector, a breakout port, and a router interface, and how to read a name such as `1/1/c1/1`.

## Why this matters

An IP address does not go on the port object. It goes on a router interface in the Base router, and that interface names the port it uses.

## Concepts

Read `1/1/c1/1` from the left. The first `1` is the card slot. The second `1` is the MDA. `c1` is connector 1, the cage. The last `1` is the first breakout port on that connector.

`1/1/c1` is the connector. `show port 1/1/c1` shows it. The Interface Configuration Guide titles that output "QSFP28 Connector". `configure port 1/1/c1 connector breakout` programs the transceiver. `c1-100g` creates one 100 G port. The connector cannot be used where a command wants a port. The breakout port can. A name with no `c`, such as `1/1/1`, has no breakout step. The shared SR-SIM topology uses an MDA of type `me12-100gb-qsfp28`, and lab 02 sets `c1-100g` so `1/1/c1/1` exists.

`1/1/c1/1` is the Ethernet port. Its properties are one level deeper:

- `configure port 1/1/c1/1 ethernet mode network`
- `configure port 1/1/c1/1 ethernet encap-type dot1q`
- `configure port 1/1/c1/1 admin-state enable`

`mode` is `access`, `network`, or `hybrid`. The default is `network`. `encap-type` is `null`, `dot1q`, or `qinq`. `dot1q` is one VLAN tag. `qinq` is two. The guide's breakout-port example is Configured Mode `network` and Encap Type `null`. Lab 02 sets `mode network` and does not set `encap-type`, so the link stays untagged. Until `admin-state` is `enable`, the router interface bound to the port stays down.

A router interface is `configure router "Base" interface "<name>"`. The address goes there, not on the port. The `port` leaf binds the breakout port. These labs use `1/1/c1/1` with no VLAN. After the commit, `show router "Base" interface "to-peer"` prints admin state and `Opr(v4/v6)`. A healthy IPv4-only row on the 2026-12-29 SR-SIM run was `Up` and `Up/Down`: IPv4 up, IPv6 down. These labs do not configure IPv6.

> Context only. Paste the block in [Lab 02](../../labs/lab-02-interface-configuration/README.md), not this one.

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

## Check yourself

- You set the IPv4 address and ping still fails. Which object, the port or the router interface, can still be administratively down?
- On SR-SIM, why does lab 02 configure the connector before it configures `1/1/c1/1`?
- In `1/1/c1/1`, which part is the connector, and which object gets `ethernet mode` and `encap-type`?

## Related pages

- [IP addressing](ip-addressing.md)
- [Routing instances](routing-instances.md)
- [Lab 02](../../labs/lab-02-interface-configuration/README.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01, port commands. `connector breakout` creates the ports under the connector. Options include `c1-100g`. `ethernet mode` is `access`, `network`, or `hybrid`. `ethernet encap-type` is `null`, `dot1q`, or `qinq`.
- Interface Configuration Guide 26.7.R1, 3HE 22305 AAAB TQZZA 01, Port types. A connector accepts the transceiver. The connector cannot be used as a port. The breakout port can. The Ethernet mode default is `network`.
- Interface Configuration Guide 26.7.R1, Configuring physical ports with CLI. `show port 1/1/c1` is the connector. `show port 1/1/c1/1` is the Ethernet port. The book example shows Configured Mode `network` and Encap Type `null`.
- Router Configuration Guide 26.7.R1, IP router configuration. Interface `admin-state`, `port`, and `ipv4 primary`.

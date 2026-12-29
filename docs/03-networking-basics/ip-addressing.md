---
title: "IP addressing"
slug: ip-addressing
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - interfaces.md
docs:
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# IP addressing

## What you will learn

Where an IPv4 address sits in the MD-CLI.

## Why this matters

You already choose the prefix. SR OS stores the address and the prefix length as two leaves under the router interface.

## Concepts

The Router Configuration Guide shows this shape:

```md-cli
ipv4 {
    primary {
        address 192.0.2.0
        prefix-length 31
    }
}
```

```classic
# Classic configuration is refused while configuration-mode is model-driven.
# Classic path: configure router interface "name" address.
```

Labs in this repository use documentation space `192.0.2.0/24` carved into the prefixes below. They are not a special SR OS range.

| Node | System interface | Lab link |
| --- | --- | --- |
| r1 | 192.0.2.10/32 | 192.0.2.0/31 |
| r2 | 192.0.2.20/32 | 192.0.2.1/31 |

The system interface is the SR OS loopback these labs use. It is an interface named `system` in the Base router. It is not an interface named `Loopback0`.

## Check yourself

- Which two leaves hold the address you would have written as `192.0.2.0/31` on another vendor?

## Related pages

- [Interfaces](interfaces.md)
- [Static routing](static-routing.md)

## References

- Router Configuration Guide 26.7.R1, IP router configuration. `ipv4 primary address` and `prefix-length`, including on interface `system`.

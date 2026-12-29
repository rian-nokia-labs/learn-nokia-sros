---
title: "Multicast"
slug: multicast
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ospf.md
docs:
  - title: "Multicast Routing Protocols Guide, PIM"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/multicast/pim.html"
  - title: "MD-CLI Command Reference Guide, router commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Clear, Monitor, Show, and Tools Command Reference, PIM neighbor"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/cli-books/clear-monitor-show-tools-commands/cmst-n-commands.html"
---

# Multicast

## What you will learn

Where PIM and a static IGMP group sit in the Base router.

## Why this matters

OSPF learns the unicast route to the rendezvous point. PIM is a different protocol on the same router interfaces. Lab 09 checks the PIM neighbor. Lab 10 is where a static group would go. Lab 09 was run on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29, and the PIM neighbor came up. Lab 10's static group was not committed. `TiMOS-B-26.7.R1` rejected `loopback { }` with CLI `#2002` and `loopback true` with `MGMT_CORE #2201`. Lab 10 has no loopback line to paste.

## Concepts

PIM is configured under `configure router "Base" pim`. The basic tasks are to enable PIM, add the interfaces that should form adjacencies, configure a group-to-RP mapping, and have a unicast route toward that RP. Lab 09 uses a static RP. It does not enable a candidate RP or a bootstrap router. The command reference default for those candidates is disable.

`apply-to none` does not add interfaces for you. The interfaces you name are the ones that run PIM. Lab 09 names `"system"` and `"to-peer"`. The guide's interface example also sets `admin-state enable` on each of those interfaces. `pim ipv4 admin-state` defaults to enable. These labs do not configure IPv6.

The static RP is an address plus a group prefix. Both routers use r1's system address, `192.0.2.10`, and group `233.252.0.1/32`.

```md-cli
pim {
    admin-state enable
    apply-to none
    interface "to-peer" {
        admin-state enable
    }
    interface "system" {
        admin-state enable
    }
    rp {
        ipv4 {
            static {
                address 192.0.2.10 {
                    group-prefix 233.252.0.1/32 { }
                }
            }
        }
    }
}
```

A static IGMP group is how the command reference tests forwarding without a receiver host. `source` and `starg` are a mandatory choice. `starg` is the (*,G) entry. A static group on the point-to-point link toward the RP does not generate a join. Lab 10 would put the group on a loopback named `"receiver"`, not on `"to-peer"`. Both loopback lines that were typed were rejected, so the group was never configured.

`show router pim neighbor` lists the adjacency. On the 2026-12-29 run, r1's neighbor on `"to-peer"` was `192.0.2.1` and r2's neighbor was `192.0.2.0`. `show router pim group` lists the multicast group. Both routers printed `No Matching Entries` because the receiver was never configured. `show router igmp static` lists the static group. With IGMP unconfigured, that show printed CLI `#2005`.

## Check yourself

- Which protocol owns the route to `192.0.2.10`, OSPF or PIM?
- Why is the static group not on interface `"to-peer"`?

## Related pages

- [OSPF](ospf.md)
- [Lab 09](../../labs/lab-09-pim/README.md)
- [Lab 10](../../labs/lab-10-igmp/README.md)

## References

- Multicast Routing Protocols Guide 26.7, PIM. Enable PIM, add interfaces, configure a static group-to-RP mapping, and learn the unicast route toward the RP. The MD-CLI basic example sets `admin-state enable` and `apply-to none`. The interface example names each interface and sets `admin-state enable`.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router pim ipv4 admin-state` default is enable. Candidate BSR and candidate RP `admin-state` default is disable. `configure router igmp interface static group` is a (*,G) `starg` or one or more (S,G) `source` entries. A static group on the point-to-point link toward the RP does not generate a join. `configure router igmp admin-state` default is enable. On a Base router interface, `loopback` and `port` are a choice. On `TiMOS-B-26.7.R1`, `loopback { }` was CLI `#2002` and `loopback true` was `MGMT_CORE #2201`. Lab 10 does not paste either line.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router pim neighbor`. `show router pim interface`. `show router pim group`. `show router igmp static`.

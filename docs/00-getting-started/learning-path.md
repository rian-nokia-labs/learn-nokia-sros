---
title: "Learning path"
slug: learning-path
phase: "00-getting-started"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites:
  - prerequisites.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# Learning path

## What you will learn

The order of the labs, and which pages are still only a map.

## Why this matters

Commit, compare, and discard are the tools you use in every later lab. They come before OSPF on purpose. An uncommitted edit is discarded. These labs do not roll the router back and they do not reboot.

If you already configure Cisco IOS-XE, read [From IOS-XE](from-ios-xe.md) once before lab 01. It names that command only as the command you are not typing. [Operational commands](../02-sros-fundamentals/operational-commands.md) is the page that reads the show columns.

## Concepts

| Order | Page or lab | You can do this when it is finished |
| --- | --- | --- |
| 1 | [CLI](../02-sros-fundamentals/cli-overview.md) and [Lab 01](../../labs/lab-01-first-login/README.md) | Open the MD-CLI, read `show version`, and leave private mode without a commit |
| 2 | [Configuration](../02-sros-fundamentals/configuration-management.md) and [Operational commands](../02-sros-fundamentals/operational-commands.md) | Compare a candidate, read a show column, and say how `commit` differs from `admin save` |
| 3 | [Lab 02](../../labs/lab-02-interface-configuration/README.md) | Commit an address on a router interface and ping the peer |
| 4 | [Static routing](../03-networking-basics/static-routing.md) and [Lab 03](../../labs/lab-03-static-routing/README.md) | See a static route in the route table |
| 5 | [OSPF](../04-routing/ospf.md) and [Lab 04](../../labs/lab-04-ospf/README.md) | See that prefix learned by OSPF after the static route is gone |
| 6 | [BGP](../04-routing/bgp.md) and [Lab 05](../../labs/lab-05-bgp/README.md) | See one eBGP session and the peer loopback in the BGP table |
| 7 | [VPLS](../05-services/vpls.md) and [Lab 06](../../labs/lab-06-evpn-vxlan/README.md) | See one iBGP EVPN session and a VXLAN destination for a VPLS |
| 8 | [VPLS](../05-services/vpls.md) and [Lab 07](../../labs/lab-07-vpls-sap/README.md) | Put two SAPs in one local VPLS |
| 9 | [VPRN](../05-services/vprn.md) and [Lab 08](../../labs/lab-08-vprn/README.md) | See the peer loopback in a VPRN route table |
| 10 | [Multicast](../04-routing/multicast.md) and [Lab 09](../../labs/lab-09-pim/README.md) | See a PIM neighbor on the Base router |
| 11 | [Multicast](../04-routing/multicast.md) and [Lab 10](../../labs/lab-10-igmp/README.md) | See one static IGMP group in PIM |

Lab 06 is a draft. It checks the EVPN control plane. It does not ping through the VPLS. It was run once on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. The EVPN session and the VXLAN destination appeared after about a minute. Labs 07 and 08 are drafts and have not been run. Lab 09 is a draft. It was run on that same image. The PIM neighbor on `"to-peer"` came up. Lab 10 is a draft. `loopback { }` was rejected with CLI `#2002`, and `loopback true` was rejected with `MGMT_CORE #2201`. The static group was never configured. There is no loopback line to type. IS-IS, logs, upgrades, NETCONF, gNMI, and Python still have pages so the map is visible. They are not labs yet.

## Check yourself

- Why is the static route lab before the OSPF lab if you already know both?

## Related pages

- [What SR OS is](what-is-sros.md)
- [Prerequisites](prerequisites.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.6, for commit history.

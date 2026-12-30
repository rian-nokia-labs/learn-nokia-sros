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

If you already configure Cisco IOS-XE, read the three commands and the first table on [From IOS-XE](from-ios-xe.md) before lab 01. The second table is a lookup for later labs. That page names the IOS-XE command only as the command you are not typing. [Operational commands](../02-sros-fundamentals/operational-commands.md) is the page that reads the show columns.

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
| 10 | [Multicast](../04-routing/multicast.md) and [Lab 09](../../labs/lab-09-pim/README.md) | See a PIM neighbor on the Base router. New pair, not the lab 02 topology |
| 11 | [Multicast](../04-routing/multicast.md) and [Lab 10](../../labs/lab-10-igmp/README.md) | You will not commit a static group. There is no loopback line to type |
| 12 | [IS-IS](../04-routing/isis.md) and [Lab 11](../../labs/lab-11-isis/README.md) | See an IS-IS adjacency in state `Up`, and ping the peer system address. New pair |
| 13 | [BGP](../04-routing/bgp.md) and [Lab 12](../../labs/lab-12-ibgp/README.md) | See one iBGP session to the peer system address. The summary can stay `0/0/0` |

The image to run is `nokia_srsim:26.7.R1`. The front matter `release` `26.7.R2` is the top of the book range, not a second image.

| Labs | Topology |
| --- | --- |
| 01 | Its own node |
| 02–05 | One pair. Leave it up through lab 05 |
| 06, 07, 08 | Each its own |
| 09–10 | One pair. Lab 10 is a stop |
| 11–12 | One pair. Leave it up through lab 12 |

The file for each row is on [Containerlab](../01-lab-setup/containerlab.md).

Lab 06 is a draft. It checks the EVPN control plane. It does not ping through the VPLS. It was run once on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. The EVPN session and the VXLAN destination appeared after about a minute. Labs 07 and 08 are drafts and have not been run. Lab 09 is a draft on its own pair. It was run on that same image. The PIM neighbor on `"to-peer"` came up. Lab 10 is a draft. You will not commit a static group. There is no loopback line to type. Labs 11 and 12 are drafts on their own pair. They have not been run.

Logs, upgrades, NETCONF, gNMI, and Python are map pages. They are not labs yet.

## Check yourself

- Why is the static route lab before the OSPF lab if you already know both?

## Related pages

- [What SR OS is](what-is-sros.md)
- [Prerequisites](prerequisites.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.6, for commit history.

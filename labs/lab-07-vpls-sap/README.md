---
title: "Lab 07 — VPLS with SAPs"
slug: lab-07-vpls-sap
phase: "05-services"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/05-services/vpls.md
  - ../../docs/03-networking-basics/interfaces.md
docs:
  - title: "Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, EVPN for VXLAN Tunnels (Layer 2)"
    document: "3HE 20793 AAAH TQZZA"
    source: "nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf"
  - title: "MD-CLI Command Reference Guide, port and service commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "System Management Guide, system-provisioned objects"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/system-management/model-driven-management-interfaces.html"
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Lab 07 — VPLS with SAPs

Path row 8.

## What you will learn

How to put two SAPs in one local VPLS and ping from one CE to the other.

## Why this matters

Lab 06 builds an EVPN-VXLAN VPLS and does not add a SAP. A SAP is the customer attachment on the service. This lab is one PE and two CEs in one bridge. The PE has no IP address on the VPLS. Each CE address is a router interface in the Base router.

## Before you start

Read [VPLS](../../docs/05-services/vpls.md). Deploy this lab's topology. Do not continue the lab 06 session. That topology is `sros-evpn`. This one is `sros-vpls`.

## Concepts

A SAP is a service access point. It names the access port, and the VLAN tag when the port encapsulation is dot1q. It is not a router interface. The advanced guide's PE-1 example adds an empty `sap 1/2/1:1 { }` on a dot1q port. This lab uses the same empty container on the connector breakout ports: `sap 1/1/c1/1:1 { }` and `sap 1/1/c2/1:1 { }`. The book example does not set `admin-state` inside the SAP. This lab does not add it.

Ethernet mode `access` is what holds a SAP. A port in mode `network` cannot. `encap-type dot1q` means one VLAN tag, so the SAP id is the port, a colon, and the tag. Tag `1` is the tag on both SAPs. A null encapsulation would use the bare port as the SAP id. This lab sets the tag so the CE binding can use the same tag.

The VPLS is `"VPLS1"`, service-id 1, customer `"1"`. Customer `"1"` is already on the router. The System Management Guide lists `configure service customer "1"` as a system-provisioned object. This lab does not create it. There is no BGP, no VXLAN, and no MTU change.

Each CE is also an SR OS router. Its port stays mode `network`, because the address is a Base router interface, not a SAP. The CE sets `encap-type dot1q` and binds `port 1/1/c1/1:1`. The MD-CLI `port` leaf on a router interface accepts a port and an encapsulation. Lab 02 binds the bare port because that ping is untagged. Both ends of this lab use tag `1`.

ce1 is `198.51.100.1/24`. ce2 is `198.51.100.2/24`. They are on one subnet, so a working bridge needs no route. `c1-100g` means one 100 G port. The same option is set under connector `1/1/c2`. It is not a connector number.

This repository has not run this lab. Forwarding through a SAP on this SR-SIM image has not been checked.

## Topology

```text
ce1 198.51.100.1/24                         ce2 198.51.100.2/24
  1/1/c1/1                                    1/1/c1/1
       |                                           |
       +---- r1 1/1/c1/1   VPLS1   1/1/c2/1 ------+
```

r1 is the PE. ce1 and ce2 each use their own `1/1/c1/1`. ce2 does not use r1's connector `c2`.

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. The SAP id is the access port you wrote, a colon, and tag `1`. Use one PE and two CEs. Do not add the EVPN configuration from lab 06.

## On Containerlab

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1, ce1, and ce2 at the addresses Containerlab prints. Stay in the MD-CLI. On each node, `show card state` should show MDA `1/1` as `me12-100gb-qsfp28`. Wait until the operational state is `up` before you commit the breakout. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)`.

This repository has not deployed `sros-vpls`.

## Configure

On r1, one candidate holds the access ports and the VPLS.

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
        mode access
        encap-type dot1q
    }
}
port 1/1/c2 {
    admin-state enable
    connector {
        breakout c1-100g
    }
}
port 1/1/c2/1 {
    admin-state enable
    ethernet {
        mode access
        encap-type dot1q
    }
}
service {
    vpls "VPLS1" {
        admin-state enable
        service-id 1
        customer "1"
        sap 1/1/c1/1:1 { }
        sap 1/1/c2/1:1 { }
    }
}
compare
commit
exit all
```

`compare` must show both SAPs and both access ports before you commit. If it shows a BOF change, `discard` and start again. A successful `commit` prints no success text. The `*` leaves the prompt. An error line keeps the `*`.

On ce1:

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
        encap-type dot1q
    }
}
router "Base" {
    interface "to-pe" {
        admin-state enable
        port 1/1/c1/1:1
        ipv4 {
            primary {
                address 198.51.100.1
                prefix-length 24
            }
        }
    }
}
compare
commit
exit all
```

On ce2, one leaf changes. The port, the breakout, `mode network`, `encap-type dot1q`, the interface name, and `port 1/1/c1/1:1` stay.

| Leaf | ce1 | ce2 |
| --- | --- | --- |
| `address` on `"to-pe"` | `198.51.100.1` | `198.51.100.2` |

## Verify

On r1:

```text
show service id 1 sap
```

On ce1:

```text
show router "Base" interface "to-pe"
ping 198.51.100.2
```

From ce2, ping `198.51.100.1`. The interface header `Opr(v4/v6)` means the same thing as in lab 02: `Up/Down` is IPv4 up and IPv6 down. These labs do not configure IPv6.

## Expected results

This repository has not run lab 07. There is no sample output. Status stays `draft`.

The checks to record on a run are both SAP rows from `show service id 1 sap`, the CE interface oper state, and the CE-to-CE ping. A ping that fails while the SAPs are up is still a result to write down. Forwarding through a SAP on this SR-SIM image has not been checked.

## If it fails

| What you see | What to check |
| --- | --- |
| MDA `1/1` says `booting` or `provisioned` | Wait until the operational state is `up`. `1/2` can stay `(not equipped)`. |
| The breakout is rejected | `c1-100g` is one 100 G port. The same option is set under `1/1/c1` and under `1/1/c2`. At `connector breakout`, `?` lists the options. If help lists a different 100 G option, use it and write it in `physical.md`. |
| A SAP stays down | The PE port `admin-state` is `enable`, `ethernet mode` is `access`, and `encap-type` is `dot1q`. The SAP id is that port plus `:1`. |
| The VPLS commit names customer `"1"` as missing | That customer is system-provisioned. Do not create a second customer. Read the commit message and stop. |
| The CE interface stays down | The CE port is mode `network`, `encap-type dot1q`, and `admin-state enable`. The interface binds `port 1/1/c1/1:1`. |
| The ping fails | Both CEs are on `198.51.100.0/24`. Record `show service id 1 sap` and the interface oper state. Do not add BGP or VXLAN. |

## Check yourself

- Why is the PE port mode `access` while the CE port is mode `network`?
- Why does each SAP id end in `:1`?
- Which router owns `198.51.100.1`, the PE or ce1?

## Put it back

On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from this directory removes the nodes. On hardware, enter `configure private` on r1, delete `service vpls "VPLS1"`, delete the port configuration you added, `compare`, and `commit`. On each CE, delete interface `"to-pe"` and the port configuration you added. Do not factory-reset the router. Do not run `containerlab destroy` on hardware.

## Related pages

- [VPLS](../../docs/05-services/vpls.md)
- [Service concepts](../../docs/05-services/service-concepts.md)
- [Lab 06](../lab-06-evpn-vxlan/README.md)

## References

- Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 2). The PE-1 example adds an empty `sap 1/2/1:1 { }` on a dot1q port.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01, port commands. `ethernet mode` is `access`, `network`, or `hybrid`. `ethernet encap-type` is `null`, `dot1q`, or `qinq`. A SAP needs an access port. `c1-100g` is one connector breakout option.
- Router Configuration Guide 26.7.R1, interface `port` and `ipv4 primary`. The MD-CLI `port` leaf is a port and an encapsulation.
- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, system-provisioned configuration objects. `configure service customer "1"` is already present.

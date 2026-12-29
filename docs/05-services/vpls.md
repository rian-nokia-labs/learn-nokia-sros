---
title: "VPLS"
slug: vpls
phase: "05-services"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - service-concepts.md
  - ../04-routing/bgp.md
docs:
  - title: "Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, EVPN for VXLAN Tunnels (Layer 2)"
    document: "3HE 20793 AAAH TQZZA"
    source: "nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf"
  - title: "MD-CLI Command Reference Guide, service commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# VPLS

## What you will learn

The SR OS objects in one EVPN-VXLAN VPLS, and the SAP that attaches a customer port.

## Why this matters

The Base router still forwards the link between the two lab routers. The VPLS is a different object. Lab 06 checks that EVPN built a VXLAN destination. It does not put an IP address on the VPLS. Lab 07 is a separate topology: one local VPLS, two SAPs, and no EVPN.

## Concepts

A VPLS is a Layer 2 service. A customer is the owner recorded on that service. Customer `"1"` is already on the router. The service references it. It does not create it.

A VNI is the VXLAN network identifier configured under `vxlan instance`. The advanced guide uses the same VNI on each router in its example, and the value has to be unique among the services on one router. A VTEP is the VXLAN tunnel endpoint. In that guide the VTEP address you look up is the far router's system address. Lab 06 does not set `source-vtep`. That leaf is how you choose an address other than the system address.

The route distinguisher identifies the service's routes from this router. The route target is what the peer imports. Both sides of lab 06 use `target:65000:1`. Enabling `bgp-evpn vxlan` is what advertises the inclusive multicast route. The guide says that advertisement does not wait for a SAP, and the received route creates the VXLAN binding.

On SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29, that destination was the peer system address, egress VNI 1, oper state `Up`, multicast `BUM`, and zero MACs, about a minute after the session's up/down timer started. The Ethernet Segment table on the same command stayed empty. Lab 06 quotes the rows.

```md-cli
service {
    vpls "VPLS1" {
        admin-state enable
        service-id 1
        customer "1"
        vxlan {
            instance 1 {
                vni 1
            }
        }
        bgp 1 {
            route-distinguisher "192.0.2.10:1"
            route-target {
                export "target:65000:1"
                import "target:65000:1"
            }
        }
        bgp-evpn {
            vxlan 1 {
                admin-state enable
                vxlan-instance 1
            }
        }
    }
}
```

The router interface `to-peer` stays under `configure router "Base"`. It is the underlay. It is not a SAP.

A SAP is the customer attachment on the service. It is not a router interface. The advanced guide's PE-1 example adds an empty `sap 1/2/1:1 { }` on a dot1q access port. A port in mode `network` cannot hold a SAP. With `encap-type dot1q`, the SAP id is the port, a colon, and the VLAN tag. Lab 06 does not add a SAP. Lab 07 does, on the connector breakout ports, and it leaves the SAP container empty.

```md-cli
service {
    vpls "VPLS1" {
        admin-state enable
        service-id 1
        customer "1"
        sap 1/1/c1/1:1 { }
        sap 1/1/c2/1:1 { }
    }
}
```

## Check yourself

- Which object owns the IP address on the link, the VPLS or the Base router?
- What does the peer have to import so it accepts this service's routes?
- Is a SAP a router interface?

## Related pages

- [Service concepts](service-concepts.md)
- [Lab 06](../../labs/lab-06-evpn-vxlan/README.md)
- [Lab 07](../../labs/lab-07-vpls-sap/README.md)
- [BGP](../04-routing/bgp.md)

## References

- Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 2). VNI, route distinguisher, route target, and `bgp-evpn vxlan admin-state enable`. The PE-1 example adds an empty `sap 1/2/1:1 { }`.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure service vpls`. The customer must already exist. `configure service vpls vxlan source-vtep` is the non-default VTEP address. A SAP needs an access port.

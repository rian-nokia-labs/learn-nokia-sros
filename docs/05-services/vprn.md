---
title: "VPRN"
slug: vprn
phase: "05-services"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - service-concepts.md
  - ../04-routing/bgp.md
docs:
  - title: "Layer 3 Services Guide, VPRN service"
    document: "3HE 22307 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/layer-3-services/vprn-service.html"
  - title: "Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, EVPN for VXLAN Tunnels (Layer 3)"
    document: "3HE 20793 AAAH TQZZA"
    source: "nokia-sr-os-layer-2-services-evpn-advanced-configuration-guide-md-cli-26.7.r2.pdf"
  - title: "MD-CLI Command Reference Guide, service commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# VPRN

## What you will learn

The SR OS objects in one VPRN: the service, the route distinguisher, the route target, and a loopback inside that routing instance.

## Why this matters

The Base router still forwards the link between the two lab routers. The VPRN is a different routing instance. Lab 08 looks up a prefix in the VPRN. It does not move the link address out of the Base router.

## Concepts

A VPRN is a Layer 3 service. It has a name, a service-id, and a customer. Customer `"1"` is already on the router. The service references it. It does not create it.

A route distinguisher has to be defined, and the VPRN has to be administratively up, before the service is operationally active. The distinguisher in lab 08 is the local system address plus `:1`, so the two routers do not use the same value. The `vrf-target` community is what the peer imports. Both sides use `target:65000:1`. A VRF policy overrides that community. Lab 08 sets the community and does not set a policy.

The service uses `bgp-ipvpn mpls` and binds the transport to LDP. The Base router is where MPLS, RSVP, LDP, and the VPN-IPv4 BGP session are configured. Lab 08 enables the VPN-IPv4 family on the group and does not also enable IPv4 unicast.

Interface `"loop"` is a loopback inside the VPRN. The guide uses the loopback command instead of a SAP for that kind of interface. The address is a /32. Lab 08 has not been run, so there is no recorded route-table row. The guide calls an imported VPN route `bgp-vpn`.

```md-cli
service {
    vprn "VPRN1" {
        admin-state enable
        service-id 1
        customer "1"
        bgp-ipvpn {
            mpls {
                admin-state enable
                route-distinguisher "192.0.2.10:1"
                vrf-target {
                    community "target:65000:1"
                }
                auto-bind-tunnel {
                    resolution filter
                    resolution-filter {
                        ldp true
                    }
                }
            }
        }
        interface "loop" {
            admin-state enable
            loopback { }
            ipv4 {
                primary {
                    address 198.51.100.1
                    prefix-length 32
                }
            }
        }
    }
}
```

The router interface `to-peer` stays under `configure router "Base"`. It is the underlay. It is not an interface in the VPRN.

## Check yourself

- Which object owns the IP address on the link, the VPRN or the Base router?
- What has to match on the two routers so each one imports the other's VPRN routes?

## Related pages

- [Service concepts](service-concepts.md)
- [Lab 08](../../labs/lab-08-vprn/README.md)
- [BGP](../04-routing/bgp.md)

## References

- Layer 3 Services Guide 26.7.R1, 3HE 22307 AAAB TQZZA 01, VPRN service. A route distinguisher is required, and the service has to be administratively up, before it is operationally active. A `vrf-target` is the simplified route target. A VPRN interface becomes a loopback by using the loopback command instead of the sap command.
- Layer 2 Services and EVPN Advanced Configuration Guide for MD-CLI, up to 26.7.R2, 3HE 20793 AAAH TQZZA, EVPN for VXLAN Tunnels (Layer 3). `bgp-ipvpn mpls` with `resolution-filter ldp true`.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure service vprn`. The customer must already exist.

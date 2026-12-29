---
title: "Service concepts"
slug: service-concepts
phase: "05-services"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites:
  - ../03-networking-basics/routing-instances.md
docs:
  - title: "System Management Guide, system-provisioned objects"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/system-management/model-driven-management-interfaces.html"
  - title: "MD-CLI Command Reference Guide, service commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# Service concepts

## What you will learn

Where a service sits relative to the Base router, and which services the labs configure.

## Why this matters

Labs 01–05 configure `router "Base"` only. A service is a separate object under `configure service`. The link address does not move onto the service.

## Concepts

The Base router is the routing instance those labs already use. A service is an additional object. It has a name, a service-id, and a customer. The customer has to exist before the service refers to it. Customer `"1"` is system-provisioned.

Lab 06 uses one VPLS. That VPLS learns its far end from EVPN and forwards over VXLAN. The IP interface between the two routers stays in the Base router, because that interface is how the VXLAN packets are routed. [VPLS](vpls.md) names the objects inside the service.

Lab 07 uses one local VPLS on a different topology. Two SAPs attach the customer ports. That VPLS has no BGP and no VXLAN. The CE addresses stay on Base router interfaces.

A VPRN is a different service. It is its own routing instance. [VPRN](vprn.md) names the objects. Lab 08 builds one. The link address stays in the Base router.

## Check yourself

- You still ping `192.0.2.20` after the VPLS commits. Which object owns that address?

## Related pages

- [Routing instances](../03-networking-basics/routing-instances.md)
- [VPLS](vpls.md)
- [VPRN](vprn.md)
- [Lab 06](../../labs/lab-06-evpn-vxlan/README.md)
- [Lab 07](../../labs/lab-07-vpls-sap/README.md)
- [Lab 08](../../labs/lab-08-vprn/README.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, system-provisioned configuration objects. `configure service customer "1"`.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. Creating a service requires a customer that already exists.

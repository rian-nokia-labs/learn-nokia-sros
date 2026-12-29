---
title: "Routing instances"
slug: routing-instances
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - interfaces.md
docs:
  - title: "Router Configuration Guide"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Routing instances

## What you will learn

Which routing instance the first five labs use.

## Why this matters

Every interface, static route, OSPF process, and BGP session in these labs hangs off one instance: `Base`. A VPRN is a different routing instance. It is out of scope until the services phase.

## Concepts

```md-cli
configure router "Base"
```

```classic
configure router Base
```

The quoted name in MD-CLI is the instance name. Show commands that take a router also take `"Base"`. When a show command omits it, the Base router is the one the books' examples inspect for these features.

Set `router-id` on `Base` when you want the OSPF and BGP identifier to be the system address rather than an address the node picked. Lab 03 does that.

## Check yourself

- A show command prints routes for router `Base`. Are you looking at a VPRN?

## Related pages

- [Interfaces](interfaces.md)
- [Static routing](static-routing.md)

## References

- Router Configuration Guide 26.7.R1. Interfaces in the examples are under `configure router "Base"`.
- MD-CLI Command Reference Guide 26.7.R1, router commands. The router list key is `named-item-64`.

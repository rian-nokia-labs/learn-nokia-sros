---
title: "Static routing"
slug: static-routing
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ip-addressing.md
  - routing-instances.md
docs:
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
  - title: "MD-CLI Command Reference Guide, router commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# Static routing

## What you will learn

How SR OS stores a static route, and where protocol preference shows up.

## Why this matters

The route table records the protocol that installed each prefix. Lab 04 deletes the static route and checks that OSPF is the protocol that remains. You need to be able to read that column first.

## Concepts

The MD-CLI context from the command reference is:

`configure router "Base" static-routes route <prefix> route-type unicast next-hop <address>`

The Router Configuration Guide shows a direct next hop like this:

```md-cli
static-routes {
    route 192.0.2.20/32 route-type unicast {
        next-hop "192.0.2.1" {
            admin-state enable
        }
    }
}
```

The Router Configuration Guide's short example omits `admin-state`. The command reference lists `enable` and `disable` and does not print a default. On SR-SIM 26.7.R1 an empty next hop commits and stays inactive (`Act N`). The route table stays empty until the leaf is `enable`. Lab 03 sets it.

```classic
# Classic configuration is refused while configuration-mode is model-driven.
# Classic path from the Router Configuration Guide:
# configure router static-route-entry <prefix> next-hop <address>
```

The next hop in lab 03 is the peer's address on the link you built in lab 02. The prefix is the peer's system address.

Preference is how SR OS ranks protocols when both offer the same prefix. You do not need the numeric table yet. You need the protocol column in the route table so that lab 04's "OSPF replaced the static route" check is obvious.

## Check yourself

- The link ping works and the system-address ping does not. Which object is missing, the router interface or the static route?

## Related pages

- [IP addressing](ip-addressing.md)
- [Lab 03](../../labs/lab-03-static-routing/README.md)
- [OSPF](../04-routing/ospf.md)

## References

- Router Configuration Guide 26.7.R1, IP router configuration. `static-routes route … route-type unicast next-hop`.
- MD-CLI Command Reference Guide 26.7.R1, router commands. Static route next-hop context.
- Classic CLI: `configure router static-route-entry next-hop`, same Router Configuration Guide.

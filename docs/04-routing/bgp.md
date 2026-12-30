---
title: "BGP"
slug: bgp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ospf.md
docs:
  - title: "Unicast Routing Protocols Guide, BGP"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html"
  - title: "MD-CLI Command Reference, policy-options"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/policy-options-policy-options_0.html"
  - title: "MD-CLI Command Reference, router bgp preference"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/router-router_0.html"
---

# BGP

## What you will learn

Why a new eBGP session on a model-driven node exchanges nothing until a policy accepts routes. Lab 12 is the iBGP session on the lab 11 pair: the same AS, the neighbor at the peer system address, and no accept policy.

## Why this matters

In the MD-CLI, a newly created BGP instance, group, or eBGP neighbor rejects routes. That is the RFC 8212 behavior documented in the Unicast Routing Protocols Guide. An empty policy matches nothing. An accept has to be an `action-type accept` or a `default-action` of `action-type accept`.

Lab 05 includes the accept policy. It does not turn `ebgp-default-reject-policy` off.

## Concepts

Lab 05 is one eBGP session. r1 is AS 65001. r2 is AS 65002. Each neighbor is the peer's address on the lab link. The policy's default action is accept, which is the minimum statement the command reference allows. There is no `network` statement and no prefix list. `family ipv4` already defaults to `true`.

On SR-SIM 26.7.R1 this policy did put the far system /32 in the BGP table. It also advertised the connected /31 and the OSPF-learned peer /32 back to its owner. The neighbor line sits at the bottom of `show router "Base" bgp summary`. The command does not print the word Established. A running `Up/Down` time is the session. The first seconds after commit can show `0/0/0 (IPv4)`. About a minute later the summary was `3/0/3 (IPv4)`: received 3, active 0, sent 3. The `/31` was flag `i`. The two `/32`s were `*i`. Active stayed 0 because `show router "Base" route-table 192.0.2.20/32` was still OSPF, preference 10. The MD-CLI command reference default for `configure router bgp preference` is 170. That number was not on the summary. Do not turn `ebgp-default-reject-policy` off. The node listed `Default Reject` under the policy and still accepted those three routes.

> Context only. Paste the block in [Lab 05](../../labs/lab-05-bgp/README.md), not this one.

```md-cli
policy-options {
    policy-statement "lab-accept" {
        default-action {
            action-type accept
        }
    }
}
```

Apply that statement as the group's import policy and export policy. The command reference lists `configure router bgp export policy` and `import policy`. The group uses the same policy list. Set `peer-as` on the group to the neighbor's autonomous system, and set `autonomous-system` on the Base router to your own.

`ebgp-default-reject-policy import` and `export` both default to `true` in the MD-CLI command reference. Leave them true.

## iBGP on the lab 11 pair

Lab 12 stays inside AS 65000 on both routers. The neighbor is the peer system address, `192.0.2.20` on r1 and `192.0.2.10` on r2. The Unicast Routing Protocols Guide says a neighbor that is not on a local subnet uses the system address as its source. Leave `local-address` unset.

`ebgp-default-reject-policy` is the eBGP reject. Lab 12 does not add an accept policy. The check is the BGP summary. `0/0/0` with a running up/down timer is the result when nothing is exported. The route table can still show the route from lab 11. Leave `family` unset.

> Context only. Paste the block in [Lab 12](../../labs/lab-12-ibgp/README.md), not this one.

```md-cli
router "Base" {
    autonomous-system 65000
    bgp {
        admin-state enable
        group "ibgp" {
            admin-state enable
            peer-as 65000
        }
        neighbor "192.0.2.20" {
            admin-state enable
            group "ibgp"
        }
    }
}
```

On r2 the neighbor is `"192.0.2.10"`. The autonomous system and `peer-as` stay 65000.

## Check yourself

- The up/down timer has been running for a minute and the BGP summary is still `0/0/0`. Which object is missing?
- Why is an empty policy statement not enough?

## Related pages

- [OSPF](ospf.md)
- [IS-IS](isis.md)
- [Lab 05](../../labs/lab-05-bgp/README.md)
- [Lab 12](../../labs/lab-12-ibgp/README.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, BGP. Model-driven eBGP rejects routes until an accept policy matches. https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html
- MD-CLI Command Reference Guide 26.7.R1, `policy-statement default-action action-type`. Options include `accept`. The element is mandatory.
- MD-CLI Command Reference Guide 26.7.R1, `configure router bgp ebgp-default-reject-policy`. `import` and `export` default to `true`.
- MD-CLI Command Reference Guide 26.7.R1, `configure router bgp preference`. The default is 170. https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/router-router_0.html

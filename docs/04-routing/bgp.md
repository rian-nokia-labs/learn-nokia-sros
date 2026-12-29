---
title: "BGP"
slug: bgp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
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
---

# BGP

## What you will learn

Why a new eBGP session on a model-driven node exchanges nothing until a policy accepts routes.

## Why this matters

In the MD-CLI, a newly created BGP instance, group, or eBGP neighbor rejects routes. That is the RFC 8212 behavior documented in the Unicast Routing Protocols Guide. An empty policy matches nothing. An accept has to be an `action-type accept` or a `default-action` of `action-type accept`.

Classic CLI keeps the old accept-everything default. These labs stay in the MD-CLI, so lab 05 includes the accept policy. It does not turn the secure default off.

## Concepts

Lab 05 is one eBGP session. r1 is AS 65001. r2 is AS 65002. Each neighbor is the peer's address on the lab link. The policy's default action is accept, which is the minimum statement the command reference allows. There is no `network` statement and no prefix list. `family ipv4` already defaults to `true`.

On SR-SIM 26.7.R1 this policy did put the far system /32 in the BGP table. It also advertised the connected /31 and the OSPF-learned peer /32 back to its owner. The first seconds after commit can show `0/0/0`. About a minute later the summary was `3/0/3 (IPv4)`: received 3, active 0, sent 3. Active stayed 0 because OSPF, preference 10, still owned the route table. BGP preference on the neighbor was 170. Do not turn `ebgp-default-reject-policy` off. The node listed `Default Reject` under the policy and still accepted those three routes.

```md-cli
policy-options {
    policy-statement "lab-accept" {
        default-action {
            action-type accept
        }
    }
}
```

```classic
# Classic configuration is refused while configuration-mode is model-driven.
# Classic path:
# configure router policy-options policy-statement "lab-accept" default-action accept
# configure router bgp group "e-lab" export "lab-accept" import "lab-accept"
```

Apply that statement as the group's import policy and export policy. The command reference lists `configure router bgp export policy` and `import policy`. The group uses the same policy list. Set `peer-as` on the group to the neighbor's autonomous system, and set `autonomous-system` on the Base router to your own.

`ebgp-default-reject-policy import` and `export` both default to `true` in the MD-CLI command reference. Leave them true.

## Check yourself

- The session has been established for a minute and the BGP summary is still `0/0/0`. Which object is missing?
- Why is an empty policy statement not enough?

## Related pages

- [OSPF](ospf.md)
- [Lab 05](../../labs/lab-05-bgp/README.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, BGP. Model-driven eBGP rejects routes until an accept policy matches. https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html
- MD-CLI Command Reference Guide 26.7.R1, `policy-statement default-action action-type`. Options include `accept`. The element is mandatory.
- MD-CLI Command Reference Guide 26.7.R1, `configure router bgp ebgp-default-reject-policy`. `import` and `export` default to `true`.

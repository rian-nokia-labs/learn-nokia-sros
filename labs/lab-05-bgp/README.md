---
title: "Lab 05 — BGP"
slug: lab-05-bgp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ../lab-02-interface-configuration/README.md
  - ../../docs/04-routing/bgp.md
docs:
  - title: "Unicast Routing Protocols Guide, BGP"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html"
  - title: "MD-CLI Command Reference, policy-options"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/policy-options-policy-options_0.html"
---

# Lab 05 — BGP

## What you will learn

How to bring up one eBGP session and accept routes with a default action.

## Why this matters

A model-driven eBGP neighbor rejects routes until a policy accepts them. The session can be established and still install nothing.

## Before you start

The lab 02 link pings. Lab 03 system addresses are still configured. OSPF from lab 04 can stay. Read [BGP](../../docs/04-routing/bgp.md).

## Concepts

r1 AS 65001, r2 AS 65002. Neighbor address is the peer's address on the lab link. Policy `lab-accept` has `default-action action-type accept`. That is wider than a prefix list. In this lab the routes available to export are the connected link and the system address.

## Topology

[Lab 02 topology](../lab-02-interface-configuration/topology.clab.yml).

```text
r1 AS 65001  ---- eBGP ----  r2 AS 65002
neighbor 192.0.2.1           neighbor 192.0.2.0
```

## On a physical router

Same two routers. Do not change the AS numbers in the lesson unless both sides change together. Write the AS you actually use in the lab 02 worksheet.

## On Containerlab

No new topology.

## Configure

On r1:

```md-cli
configure private
policy-options {
    policy-statement "lab-accept" {
        default-action {
            action-type accept
        }
    }
}
router "Base" {
    autonomous-system 65001
    bgp {
        admin-state enable
        group "e-lab" {
            admin-state enable
            peer-as 65002
            export {
                policy ["lab-accept"]
            }
            import {
                policy ["lab-accept"]
            }
        }
        neighbor "192.0.2.1" {
            admin-state enable
            group "e-lab"
        }
    }
}
compare
commit
exit all
```

On r2, set `autonomous-system 65002`, `peer-as 65001`, and neighbor `192.0.2.0`. Use the same policy name.

```classic
# Refused while configuration-mode is model-driven.
# configure router policy-options policy-statement "lab-accept" default-action accept
# configure router autonomous-system 65001
# configure router bgp group "e-lab" peer-as 65002
# configure router bgp group "e-lab" export "lab-accept"
# configure router bgp group "e-lab" import "lab-accept"
# configure router bgp group "e-lab" neighbor 192.0.2.1
# configure router bgp no shutdown
```

The group's `export { policy ["lab-accept"] }` block is the MD-CLI info form of the `export policy` leaf-list in the command reference. If the paste is rejected, set the policy with the help under `group "e-lab" export` and record the working line in the worksheet. Do not disable `ebgp-default-reject-policy`.

## Verify

```text
show router "Base" bgp summary
show router "Base" bgp routes
ping 192.0.2.20
```

`show router bgp routes` is the show command the unicast guide's examples use for received BGP routes. If the help on your node nests it under a family, follow that help. The check is: the far system address is present as a BGP route.

## Expected results

The summary shows the neighbor established. Each router has the peer's system address from BGP. Draft until captured on 26.7.

OSPF may also have that prefix. BGP still has its own route. The check is the BGP table, not "BGP won the route table." Preference can leave OSPF installed in the route table. That is fine for this lab.

## If it fails

| What you see | What to check |
| --- | --- |
| Neighbor idle or active | Link ping, `peer-as`, and `admin-state` on bgp, the group, and the neighbor. |
| Neighbor established, zero prefixes | The accept policy is not on import and export, or `action-type` is not `accept`. |
| Policy paste fails | Use `?` under `export`. Keep `ebgp-default-reject-policy` at its default. |

## Check yourself

- Why is a session with zero prefixes still a failed lab?
- What does `default-action action-type accept` accept in this lab, beyond the system address?

## Put it back

On SR-SIM, from lab 02's directory:

```bash
containerlab destroy -t topology.clab.yml --cleanup
```

On hardware, delete the BGP group, the neighbor, and the policy statement in a private candidate and commit. Do not reboot and do not edit the BOF.

## Related pages

- [Learning path](../../docs/00-getting-started/learning-path.md)
- [BGP](../../docs/04-routing/bgp.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, BGP chapter. Model-driven eBGP rejects routes until an accept policy matches.
- MD-CLI Command Reference Guide 26.7.R1, `default-action action-type` and `ebgp-default-reject-policy`.

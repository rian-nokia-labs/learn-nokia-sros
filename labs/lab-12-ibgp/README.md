---
title: "Lab 12 — iBGP"
slug: lab-12-ibgp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../lab-11-isis/README.md
  - ../../docs/04-routing/bgp.md
docs:
  - title: "Unicast Routing Protocols Guide, BGP"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/unicast-routing-protocols/bgp.html"
  - title: "MD-CLI Command Reference, router bgp preference"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/router-router_0.html"
---

# Lab 12 — iBGP

Path row 13.

## What you will learn

How to bring up one iBGP session to the peer system address, with no accept policy.

## Why this matters

Lab 05 is eBGP between AS 65001 and AS 65002, and that session needs an accept policy before routes appear. This session stays inside AS 65000. The neighbor is the peer system address. The check is the BGP summary. The route table can still show the route lab 11 installed.

## Before you start

Lab 11's adjacency state is `Up`, and a ping of the peer system address is 5 received. Read the iBGP section of [BGP](../../docs/04-routing/bgp.md). This lab uses the lab 11 pair. Do not deploy the lab 02 pair or the lab 09 pair.

## Concepts

Both routers are AS 65000. The neighbor is a list under `bgp`, not a child of the group. r1's neighbor is `192.0.2.20`. r2's neighbor is `192.0.2.10`. Group `"ibgp"` holds `peer-as 65000`.

Leave `family` unset. Leave `local-address` unset. The Unicast Routing Protocols Guide says a neighbor that is not on a local subnet uses the system address as its source. There is no import policy and no export policy. `ebgp-default-reject-policy` is the eBGP reject from lab 05. Leave it at its default.

`0/0/0` with a running `Up/Down` timer is the result when nothing is exported. In lab 05 that same reading, a minute after the timer started, meant the accept policy was missing. Here it is the success reading.

## Topology

[Lab 11 topology](../lab-11-isis/topology.clab.yml).

```text
r1 AS 65000  ---- iBGP ----  r2 AS 65000
neighbor 192.0.2.20          neighbor 192.0.2.10
```

## On a physical router

Same two routers and the same lab ports as lab 11. The port names are on the [lab 11 worksheet](../lab-11-isis/physical.md). Both autonomous-system values stay 65000.

## On Containerlab

No new topology. If `sros-isis` is already up, do not deploy again. If it is down, deploy from the lab 11 directory with that lab's license link.

## Configure

The IS-IS adjacency is already `Up`. On r1:

> Type:

```md-cli
configure private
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
compare
commit
exit all
```

On r2, one leaf changes. The autonomous system, the group name, and `peer-as` stay.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `neighbor` | `"192.0.2.20"` | `"192.0.2.10"` |

`compare` must show the autonomous system, the group, and the neighbor before you commit. If it shows a policy or a BOF change, `discard` and start again. A successful `commit` prints no success text. The `*` leaves the context line.

## Verify

The neighbor block in `show router "Base" bgp summary` is at the bottom, after a long list of counters. The column is `State|Rcv/Act/Sent (Addr Family)`. This command does not print the word Established. A running `Up/Down` time is the session.

> Type:

```text
show router "Base" bgp summary
show router "Base" bgp routes
show router "Base" route-table 192.0.2.20/32
```

From r2, the route-table prefix is `192.0.2.10`.

## Expected results

This repository has not run lab 12. There is no sample output. Status stays `draft`.

The check is a running `Up/Down` timer. `0/0/0` is expected, because this candidate exports nothing. Record the family token in the parentheses. Lab 05 printed `(IPv4)` on this image when `family` was left unset. This lab also leaves `family` unset. Do not treat that token as already seen on this pair.

`show router "Base" bgp routes` can be empty. Record that and leave it. Do not add an export policy to force a route. The route-table protocol for the peer /32 can still be the word lab 11 recorded. Record it again. The command reference default for `configure router bgp preference` is 170. Do not require 170 in this output until you have seen the column.

If the session does not come up, record the summary and stop. Do not add `local-address`.

## If it fails

| What you see | What to check |
| --- | --- |
| Neighbor idle or active | The lab 11 system ping is 5 received, `peer-as` is 65000, and `admin-state` is enable on bgp, the group, and the neighbor. |
| `Up/Down` is running and the count is `0/0/0` | That is the result when nothing is exported. Do not add lab 05's accept policy. |
| The route-table protocol is the word lab 11 recorded | The check is the BGP summary. Leave that route in place. |
| You are about to set `local-address` | Stop. A neighbor that is not on a local subnet uses the system address as its source. |

## Check yourself

- Why is `0/0/0` a minute after the timer started a success here, and a failed lab 05?
- Which address is the neighbor, and which address does the guide use as the source?

## Put it back

Leave IS-IS up if you still want the adjacency. To remove only this session, enter `configure private`, delete the neighbor, the group, and `autonomous-system`, `compare`, and `commit`. On SR-SIM, from this lab's directory:

```bash
containerlab destroy -t ../lab-11-isis/topology.clab.yml --cleanup
```

Do not run that on hardware. On hardware, delete the BGP group and the neighbor in a private candidate and commit. Do not reboot and do not edit the BOF.

## Related pages

- [Lab 11](../lab-11-isis/README.md)
- [BGP](../../docs/04-routing/bgp.md)
- [Learning path](../../docs/00-getting-started/learning-path.md)

## References

- Unicast Routing Protocols Guide 26.7.R1, BGP. Model-driven eBGP rejects routes until an accept policy matches. A neighbor that is not on a local subnet uses the system address as its source.
- MD-CLI Command Reference Guide 26.7.R1, `configure router bgp preference`. The default is 170. `ebgp-default-reject-policy` import and export default to `true`.

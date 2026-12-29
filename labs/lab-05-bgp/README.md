---
title: "Lab 05 — BGP"
slug: lab-05-bgp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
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
  - title: "MD-CLI Command Reference, router bgp preference"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/router-router_0.html"
---

# Lab 05 — BGP

Path row 6.

## What you will learn

How to bring up one eBGP session and accept routes with a default action.

## Why this matters

A model-driven eBGP neighbor rejects routes until a policy accepts them. After this policy commits, the BGP table fills over about a minute. The route table can still show OSPF. The check is the BGP table.

## Before you start

The lab 02 link pings. Lab 03 system addresses are still configured. OSPF from lab 04 can stay. Read [BGP](../../docs/04-routing/bgp.md).

## Concepts

r1 AS 65001, r2 AS 65002. The neighbor is a list under `bgp`, not a child of the group. Policy `lab-accept` has `default-action action-type accept`. There is no `network` statement. `family ipv4` defaults to `true`. The policy is wider than the system /32: on the 26.7.R1 pair it also exported the connected /31 and the OSPF-learned peer /32.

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

On r2, three leaves change. The policy and the group name stay.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `autonomous-system` | `65001` | `65002` |
| `peer-as` | `65002` | `65001` |
| `neighbor` | `"192.0.2.1"` | `"192.0.2.0"` |

`policy-statement "lab-accept"`, `default-action action-type accept`, and group `"e-lab"` stay. Leave `family` unset.

`export { policy ["lab-accept"] }` committed on 26.7.R1. Do not disable `ebgp-default-reject-policy`. Neighbor detail can list the policy and, under it, `Default Reject`. The routes were still accepted.

## Verify

```text
show router "Base" bgp summary
show router "Base" bgp routes
show router "Base" route-table 192.0.2.20/32
ping 192.0.2.20
```

`show router "Base" bgp routes` is the command that listed the BGP table on this image. It did not need a family qualifier. The neighbor block in `show router "Base" bgp summary` is at the bottom, after a long list of counters. The column is `State|Rcv/Act/Sent (Addr Family)`. This command does not print the word Established. A running `Up/Down` time is the session. Lab 05's family token is `(IPv4)`.

Wait about a minute after commit before you treat an empty table as a failure. At `00h00m05s` on r1 the neighbor line was:

```text
192.0.2.1
                65002       3    0 00h00m05s 0/0/0 (IPv4)
```

`show router "Base" bgp routes` said `No Matching Entries Found`. At `00h01m08s` the same neighbor was `3/0/3 (IPv4)`: received 3, active 0, sent 3.

## Expected results

On r1 the BGP table had three routes. The connected `/31` was `i`, with no `*`. Both `/32`s were `*i`. `*` means valid. `i` means originated as IGP. The `/31` belongs in the table. Leave it.

The flag line of each entry is below. The next hop and the AS path follow on the next lines of the real show.

```text
i     192.0.2.0/31                                       None        None
*i    192.0.2.10/32                                      None        1
*i    192.0.2.20/32                                      None        None
Routes : 3
```

`*i 192.0.2.20/32` was via `192.0.2.1`. The prefix advertised back to its owner, `192.0.2.10/32`, carried MED `1`. On r2 the mirror was `i 192.0.2.0/31` via `192.0.2.0`, `*i 192.0.2.10/32` via `192.0.2.0`, and `*i 192.0.2.20/32` via `192.0.2.0` with MED `1`. The active count stayed 0.

`show router "Base" route-table 192.0.2.20/32` was `OSPF`, preference `10`, next hop `192.0.2.1`. That command did not print a BGP preference. The MD-CLI command reference default for `configure router bgp preference` is 170, which is why OSPF still owns the route table. Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Status stays `draft`.

## If it fails

| What you see | What to check |
| --- | --- |
| Neighbor idle or active | Link ping, `peer-as`, and `admin-state` on bgp, the group, and the neighbor. |
| `Up/Down` is a few seconds and the count is `0/0/0 (IPv4)` | Wait about a minute and repeat `show router "Base" bgp summary`. `0/0/0` at 5 seconds was normal on this image. The word Established is not in this show. |
| Still `0/0/0` after a minute | The accept policy is not on import and export, or `action-type` is not `accept`. Do not disable `ebgp-default-reject-policy`. |
| Policy paste fails | Use `?` under `export`. Keep `ebgp-default-reject-policy` at its default. |

## Check yourself

- Why is `0/0/0 (IPv4)` a minute after the up/down timer started a failed lab, and why is the same reading at 5 seconds not?
- What did `default-action action-type accept` advertise besides this router's system address?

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
- MD-CLI Command Reference Guide 26.7.R1, `configure router bgp preference`. The default is 170. The route-table show on this run printed OSPF preference 10 and did not print 170.

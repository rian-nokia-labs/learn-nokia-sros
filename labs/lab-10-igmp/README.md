---
title: "Lab 10 — Static IGMP"
slug: lab-10-igmp
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../lab-09-pim/README.md
  - ../../docs/04-routing/multicast.md
docs:
  - title: "MD-CLI Command Reference Guide, IGMP static group"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Multicast Routing Protocols Guide, PIM"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/multicast/pim.html"
  - title: "Clear, Monitor, Show, and Tools Command Reference, IGMP static"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/cli-books/clear-monitor-show-tools-commands/cmst-s-commands-sess-2.html"
---

# Lab 10 — Static IGMP

## What you will learn

Which two Base-router loopback lines `TiMOS-B-26.7.R1` rejected, and what the shows print when the static group was never configured.

## Why this matters

Lab 09 forms the PIM neighbor and names the RP. A static IGMP group is the receiver the command reference uses when no host is present. The group in this lab is `233.252.0.1`. The commit is blocked on the loopback line. There is no accepted spelling to paste.

## Before you start

Lab 09 is committed on both routers, and `show router "Base" pim neighbor` already lists `"to-peer"`. Use the [lab 09 topology](../lab-09-pim/topology.clab.yml). Do not deploy a second pair.

## Concepts

The static group is meant to go on r2 only. r1 remains the RP at `192.0.2.10`. r2 would add interface `"receiver"` at `198.51.100.2/32`, with no `port`. On a Base router interface, `loopback` and `port` are a choice. This lab does not set `port`.

The front matter `release` is `26.7.R2`, the top of this guide's validation range. Both lines below were typed on `TiMOS-B-26.7.R1` and rejected there. Do not type either line.

```text
loopback { }
         ^
MINOR: CLI #2002: Invalid opening brace - cannot be present behind 'interface' fields
```

```text
loopback true
         ^^^^
MINOR: MGMT_CORE #2201: Unknown element - 'true'
```

The carets in the second error sit under `true`. The full echoed line was `A:admin@r2#         loopback true`. The private candidate was not committed. Interface `"receiver"` was never created. `starg` was not typed.

IGMP on that interface would have one static group. `starg` is the (*,G) choice. `source` is the other choice. This lab does not set `source`. The command reference says a static group on the point-to-point link toward the RP does not generate a join, so the group is not on `"to-peer"`.

PIM stays as lab 09 left it: `"system"` and `"to-peer"` only. This lab does not add a join policy and does not enable PIM on `"receiver"`. Do not invent a third spelling of `loopback`.

## Topology

The lab 09 pair. r2 is the only router that changes.

```text
r1 RP 192.0.2.10  ---- to-peer ----  r2
                                      interface "receiver" 198.51.100.2/32
                                      static group 233.252.0.1 starg
```

## On a physical router

Use the ports already written in the [lab 09 worksheet](../lab-09-pim/physical.md). The new interface has no port.

## On Containerlab

If `sros-mcast` is not already up, deploy it from the lab 09 directory with the same license link. Do not start a second copy. SSH to r2 prints the SR OS EULA, then the MD-CLI prompt. The `TiMOS-B-26.7.R1` banner is on the container console. Lab 09 has the detail.

## Configure

Do not commit a lab 10 candidate. This lesson has no loopback line to paste. The two rejected lines are in Concepts. `starg { }` was not reached, so it is not in a fence either.

If a private candidate is open after either error, leave it without `commit`. `INFO: CLI #2061` is the discard on that exit. r1 has no new candidate. Do not move the static group onto `"to-peer"`. Do not add PIM on `"receiver"`.

## Verify

On r2:

```text
show router "Base" interface "receiver"
show router "Base" igmp static
show router "Base" pim group
```

On r1:

```text
show router "Base" pim group
```

`show router igmp static` is the command the show guide uses for static (*,G) and (S,G) entries. `show router pim group` is the group table. The header `Opr(v4/v6)` on the interface show means the same thing as in lab 02. This lab does not configure IPv6.

Both 2026-12-29 runs stopped before `starg` and did not commit. `show router "Base" interface "receiver"` printed `No Matching Entries Found`. `show router "Base" igmp static` printed `MINOR: CLI #2005: Error while processing command - IGMP is not configured`. Skip the IGMP show after a rejected loopback line, or expect CLI `#2005`. That MINOR means IGMP was never configured. `show router "Base" pim group` on r2 and on r1 printed `No Matching Entries`. That empty table is the result of having no receiver. If a keyword is rejected, use `?` and record the command that lists the static group or the PIM group.

## Expected results

`sros-mcast` was deployed on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. The console banner was `TiMOS-B-26.7.R1`. Containerlab's deploy log said `version=26.7.1`. Trust the console banner. SSH starts at the EULA. `loopback { }` was rejected with CLI `#2002`. `loopback true` was rejected with `MGMT_CORE #2201`. There is no recorded IGMP static row and no recorded PIM group row. `starg` has not been typed. Status stays `draft`.

The empty PIM group show on that run:

```text
Legend:  A = Active   S = Standby
PIM Groups ipv4
Group Address               Type                Spt Bit  Inc Intf       No.Oifs
   Source Address              RP                  State    Inc Intf(S)
No Matching Entries
```

A later run that does commit a receiver should record interface `"receiver"`, whether `show router "Base" igmp static` lists `233.252.0.1`, and whether `show router "Base" pim group` lists that group on r2 and on r1. A missing PIM group with the static entry present is still a result to write down. Do not add PIM on `"receiver"` or a join policy to force that row.

## If it fails

| What you see | What to check |
| --- | --- |
| `loopback { }`, CLI `#2002`, caret under `{` | Seen on `TiMOS-B-26.7.R1`. Do not type this line. |
| `loopback true`, `MGMT_CORE #2201`, carets under `true` | Seen on the same image. `Unknown element - 'true'`. Do not type this line. Do not put the group on `"to-peer"`. Do not add PIM on `"receiver"`. |
| The commit rejects `starg` | `source` and `starg` are a mandatory choice. Record the message and stop. `starg` was not reached on either 2026-12-29 run. |
| `show router "Base" igmp static` prints CLI `#2005` | IGMP is not configured. That is what the show prints when the `loopback` line was rejected and nothing was committed. Skip the IGMP show, or treat `#2005` as the result of that stop. `No Matching Entries` in `show router "Base" pim group` then means there is no receiver. |
| `show router "Base" igmp static` has no group | Interface `"receiver"` exists, IGMP `admin-state` is `enable`, and the group is `233.252.0.1`. |
| The static group is present and `show router "Base" pim group` is empty | Lab 09's PIM neighbor on `"to-peer"` is still up, and the static RP is `192.0.2.10` with group prefix `233.252.0.1/32` on both routers. Do not move the group onto `"to-peer"`. Do not add a join policy in this lesson. |
| The show keyword is rejected | Use `?` and record the command the node accepts. |

## Check yourself

- Why is interface `"receiver"` a loopback instead of a SAP or a port?
- Which router originates the static group, r1 or r2?
- What does the command reference say happens to a static group configured on the link toward the RP?

## Put it back

Lab 10 committed nothing, so r2 has no interface `"receiver"` and no IGMP configuration to delete. Leave lab 09 in place if you still want the PIM neighbor. On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from the lab 09 directory removes both nodes. Do not run that on hardware.

## Related pages

- [Lab 09](../lab-09-pim/README.md)
- [Multicast](../../docs/04-routing/multicast.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router igmp interface static group`. `source` or `starg` is required. A static group tests forwarding without a receiver host. On a point-to-point link toward the RP, that static group does not generate a join. `configure router igmp admin-state` default is enable. Base router interface `loopback` is the choice opposite `port`. On `TiMOS-B-26.7.R1`, `loopback { }` was CLI `#2002` and `loopback true` was `MGMT_CORE #2201`. This lesson does not paste either line.
- Multicast Routing Protocols Guide 26.7, PIM. The static RP is the group-to-RP mapping from lab 09.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router igmp static`. `show router pim group`.

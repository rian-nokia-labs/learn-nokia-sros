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

You will not commit a static group. There is no loopback line to type.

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
                                      interface "receiver" 198.51.100.2/32   not configured
                                      static group 233.252.0.1 starg          not configured
```

## On a physical router

Use the ports already written in the [lab 09 worksheet](../lab-09-pim/physical.md). The new interface has no port.

## On Containerlab

If `sros-mcast` is not already up, deploy it from the lab 09 directory with the same license link. Do not start a second copy. SSH to r2 prints the SR OS EULA, then the MD-CLI prompt. The `TiMOS-B-26.7.R1` banner is on the container console. Lab 09 has the detail.

## Configure

Do not commit a lab 10 candidate. This lesson has no loopback line to paste. The two rejected lines are in Concepts. `starg { }` was not reached, so it is not in a fence either.

If a private candidate is open after either error, leave it without `commit`. `INFO: CLI #2061` is the discard on that exit. r1 has no new candidate. Do not move the static group onto `"to-peer"`. Do not add PIM on `"receiver"`.

## Verify

Lab 09's PIM neighbor is still on `"to-peer"`. Then stop.

Type:

```text
show router "Base" pim neighbor
```

Do not run `show router "Base" igmp static` on this run.

## Expected results

Seen on `nokia_srsim:26.7.R1`. Both 2026-12-29 runs stopped before `starg` and did not commit. `show router "Base" interface "receiver"` printed `No Matching Entries Found`. `show router "Base" igmp static` printed:

```text
MINOR: CLI #2005: Error while processing command - IGMP is not configured
```

That MINOR means IGMP was never configured. `show router "Base" pim group` on r2 and on r1 printed `No Matching Entries`. That empty table is the result of having no receiver. There is no recorded IGMP static row and no recorded PIM group row. `starg` has not been typed.

The empty PIM group show on that run:

```text
Legend:  A = Active   S = Standby
PIM Groups ipv4
Group Address               Type                Spt Bit  Inc Intf       No.Oifs
   Source Address              RP                  State    Inc Intf(S)
No Matching Entries
```

`show router igmp static` is the command the show guide uses for static (*,G) and (S,G) entries. `show router pim group` is the group table. Status stays `draft`.

A later run that does commit a receiver should record interface `"receiver"`, whether `show router "Base" igmp static` lists `233.252.0.1`, and whether `show router "Base" pim group` lists that group on r2 and on r1. A missing PIM group with the static entry present is still a result to write down. Do not add PIM on `"receiver"` or a join policy to force that row. That later run is not the procedure on this page.

## If it fails

| What you see | What to check |
| --- | --- |
| `loopback { }`, CLI `#2002`, caret under `{` | Seen on `TiMOS-B-26.7.R1`. Do not type this line. |
| `loopback true`, `MGMT_CORE #2201`, carets under `true` | Seen on the same image. `Unknown element - 'true'`. Do not type this line. Do not put the group on `"to-peer"`. Do not add PIM on `"receiver"`. |
| The commit rejects `starg`. Not this run | `source` and `starg` are a mandatory choice. `starg` was not reached. Record the message and stop. |
| `show router "Base" igmp static` has no group. Not this run | Interface `"receiver"` would have to exist. It does not on this run. The recorded show is CLI `#2005` in Expected results. |
| The static group is present and `show router "Base" pim group` is empty. Not this run | Do not move the group onto `"to-peer"`. Do not add a join policy. Do not add PIM on `"receiver"`. |
| The show keyword is rejected. Not this run | Use `?` and record the command the node accepts. |

## Check yourself

- In the design, why is interface `"receiver"` a loopback instead of a SAP or a port?
- In the design, which router would originate the static group, r1 or r2?
- What does the command reference say happens to a static group configured on the link toward the RP?

## Put it back

Lab 10 committed nothing, so r2 has no interface `"receiver"` and no IGMP configuration to delete. Leave lab 09 in place if you still want the PIM neighbor. On SR-SIM, from this lab's directory:

```bash
containerlab destroy -t ../lab-09-pim/topology.clab.yml --cleanup
```

Do not run that on hardware.

## Related pages

- [Lab 09](../lab-09-pim/README.md)
- [Multicast](../../docs/04-routing/multicast.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router igmp interface static group`. `source` or `starg` is required. A static group tests forwarding without a receiver host. On a point-to-point link toward the RP, that static group does not generate a join. `configure router igmp admin-state` default is enable. Base router interface `loopback` is the choice opposite `port`. On `TiMOS-B-26.7.R1`, `loopback { }` was CLI `#2002` and `loopback true` was `MGMT_CORE #2201`. This lesson does not paste either line.
- Multicast Routing Protocols Guide 26.7, PIM. The static RP is the group-to-RP mapping from lab 09.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router igmp static`. `show router pim group`.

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

How to add one static (*,G) on a loopback and see that group in PIM.

## Why this matters

Lab 09 forms the PIM neighbor and names the RP. A static IGMP group is the receiver the command reference uses when no host is present. The group in this lab is `233.252.0.1`.

## Before you start

Lab 09 is committed on both routers, and `show router "Base" pim neighbor` already lists `"to-peer"`. Use the [lab 09 topology](../lab-09-pim/topology.clab.yml). Do not deploy a second pair.

## Concepts

The static group goes on r2 only. r1 remains the RP at `192.0.2.10`. r2 adds interface `"receiver"`, a loopback at `198.51.100.2/32`. On a Base router interface, `loopback` and `port` are a choice. This lab uses an empty `loopback` container and does not set `port`.

IGMP on that interface has one static group. `starg` is the (*,G) choice. `source` is the other choice. This lab does not set `source`. The command reference says a static group on the point-to-point link toward the RP does not generate a join, so the group is not on `"to-peer"`.

PIM stays as lab 09 left it: `"system"` and `"to-peer"` only. This lab does not add a join policy and does not enable PIM on `"receiver"`.

This repository has not committed `loopback` on a Base router interface, and it has not run the IGMP shows. If the commit rejects `loopback` or the static group, stop and record the message.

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

If `sros-mcast` is not already up, deploy it from the lab 09 directory with the same license link. Do not start a second copy. SSH to r2.

## Configure

On r2:

```md-cli
configure private
router "Base" {
    interface "receiver" {
        admin-state enable
        loopback { }
        ipv4 {
            primary {
                address 198.51.100.2
                prefix-length 32
            }
        }
    }
    igmp {
        admin-state enable
        interface "receiver" {
            admin-state enable
            static {
                group 233.252.0.1 {
                    starg { }
                }
            }
        }
    }
}
compare
commit
exit all
```

`compare` must show interface `"receiver"` and the IGMP static group before you commit. If it shows a BOF change, `discard` and start again. r1 has no new candidate.

If the commit rejects `loopback` on interface `"receiver"`, stop and record the message. Do not move the static group onto `"to-peer"`.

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

This repository has not run these commands. Record the group, the source column, and the interface name the node prints. If a keyword is rejected, use `?` and record the command that lists the static group or the PIM group.

## Expected results

This repository has not run lab 10. There is no sample output. Status stays `draft`.

The checks to record on a run are interface `"receiver"`, a static group `233.252.0.1` on that interface, and a PIM group entry for `233.252.0.1` on r2. Also record whether r1's PIM group table shows the same group. A missing group with the static entry present is still a result to write down.

## If it fails

| What you see | What to check |
| --- | --- |
| The commit rejects `loopback` | Stop and record the message. Do not put the group on `"to-peer"`. |
| The commit rejects `starg` | `source` and `starg` are a mandatory choice. This lesson uses `starg`. Record the message and stop. |
| `show router "Base" igmp static` has no group | Interface `"receiver"` exists, IGMP `admin-state` is `enable`, and the group is `233.252.0.1`. |
| The static group is present and `show router "Base" pim group` is empty | Lab 09's PIM neighbor on `"to-peer"` is still up, and the static RP is `192.0.2.10` with group prefix `233.252.0.1/32` on both routers. Do not move the group onto `"to-peer"`. Do not add a join policy in this lesson. |
| The show keyword is rejected | Use `?` and record the command the node accepts. |

## Check yourself

- Why is interface `"receiver"` a loopback instead of a SAP or a port?
- Which router originates the static group, r1 or r2?
- What does the command reference say happens to a static group configured on the link toward the RP?

## Put it back

On r2, enter `configure private`, delete `router "Base" igmp`, delete interface `"receiver"`, `compare`, and `commit`. Leave lab 09 in place if you still want the PIM neighbor. On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from the lab 09 directory removes both nodes. Do not run that on hardware.

## Related pages

- [Lab 09](../lab-09-pim/README.md)
- [Multicast](../../docs/04-routing/multicast.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router igmp interface static group`. `source` or `starg` is required. A static group tests forwarding without a receiver host. On a point-to-point link toward the RP, that static group does not generate a join. `configure router igmp admin-state` default is enable. Base router interface `loopback` is the choice opposite `port`.
- Multicast Routing Protocols Guide 26.7, PIM. The static RP is the group-to-RP mapping from lab 09.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router igmp static`. `show router pim group`.

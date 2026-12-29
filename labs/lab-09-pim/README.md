---
title: "Lab 09 — PIM"
slug: lab-09-pim
phase: "04-routing"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/04-routing/multicast.md
  - ../../docs/04-routing/ospf.md
docs:
  - title: "Multicast Routing Protocols Guide, PIM"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/multicast/pim.html"
  - title: "MD-CLI Command Reference Guide, router commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Clear, Monitor, Show, and Tools Command Reference, PIM neighbor"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/cli-books/clear-monitor-show-tools-commands/cmst-n-commands.html"
---

# Lab 09 — PIM

## What you will learn

How to enable PIM on the Base router and see the neighbor on the link.

## Why this matters

The unicast route stays in OSPF. PIM is the protocol that forms the multicast adjacency. This lab stops at that neighbor. Lab 10 adds a static group on the same topology.

## Before you start

Read [Multicast](../../docs/04-routing/multicast.md). Deploy this lab's topology. Do not continue lab 05, lab 06, or lab 08. Those sessions are other topologies.

## Concepts

Both routers run OSPF in area `0.0.0.0` so each one has a route to the other system address. The static RP is r1's system address, `192.0.2.10`, for group `233.252.0.1/32`. The same RP and the same group prefix go on both routers. This lab does not configure a candidate RP or a bootstrap router. Those `admin-state` defaults are disable.

`apply-to none` means PIM does not add interfaces on its own. Interface `"system"` and interface `"to-peer"` are named, and each has `admin-state enable`. The port stays mode `network`, and `encap-type` stays unset, so the /31 stays untagged. There is no join policy and no IGMP in this lab.

A 2026-12-29 run on SR-SIM `nokia_srsim:26.7.R1` formed the PIM neighbor on `"to-peer"`. The address on that row is the peer's link address. Status stays `draft`.

## Topology

```text
r1 system 192.0.2.10  ---- 1/1/c1/1 ----  system 192.0.2.20 r2
   static RP 192.0.2.10                      static RP 192.0.2.10
   group 233.252.0.1/32                      group 233.252.0.1/32
```

Lab 10 uses this same topology. Do not deploy a second pair for lab 10.

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. Use two routers. Leave the link encapsulation unset.

## On Containerlab

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1 and r2 at the addresses Containerlab prints. SSH prints the SR OS EULA, then `[/]` and the MD-CLI prompt. No keypress is required. The Containerlab welcome and the `TiMOS-B-26.7.R1` line are on the container console. Stay in the MD-CLI. `show card state` should show MDA `1/1` as `me12-100gb-qsfp28`. Wait until the operational state is `up` before you commit the breakout. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)`.

The 2026-12-29 check deployed `sros-mcast` from this directory on image `nokia_srsim:26.7.R1`. The console banner was `TiMOS-B-26.7.R1`. Containerlab's deploy log said `version=26.7.1`. Trust the console banner. The `release` field on this page is `26.7.R2`, the top of this guide's validation range. The node that accepted this fence was `TiMOS-B-26.7.R1`.

## Configure

On r1, commit the underlay and stop. Ping `192.0.2.20` before PIM.

```md-cli
configure private
port 1/1/c1 {
    admin-state enable
    connector {
        breakout c1-100g
    }
}
port 1/1/c1/1 {
    admin-state enable
    ethernet {
        mode network
    }
}
router "Base" {
    router-id 192.0.2.10
    interface "system" {
        admin-state enable
        ipv4 {
            primary {
                address 192.0.2.10
                prefix-length 32
            }
        }
    }
    interface "to-peer" {
        admin-state enable
        port 1/1/c1/1
        ipv4 {
            primary {
                address 192.0.2.0
                prefix-length 31
            }
        }
    }
    ospf 0 {
        admin-state enable
        area 0.0.0.0 {
            interface "to-peer" {
                admin-state enable
                interface-type point-to-point
            }
            interface "system" {
                admin-state enable
                passive true
            }
        }
    }
}
compare
commit
exit all
```

On r2, three underlay leaves change. The port, the breakout, `mode network`, the interface names, and the OSPF block stay. Leave `encap-type` unset.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `router-id` | `192.0.2.10` | `192.0.2.20` |
| system `address` | `192.0.2.10` | `192.0.2.20` |
| link `address` on `"to-peer"` | `192.0.2.0` | `192.0.2.1` |

Before the PIM candidate, `show router "Base" ospf neighbor` should say `Full` and the peer system address should answer ping. On r1 that ping is `192.0.2.20`. On r2 it is `192.0.2.10`. The first look, in the same moment as the underlay commit, can be `No. of Neighbors: 0` and `No route to destination. Address: 192.0.2.20, Router Instance: "Base"`, with 0 of 5 received. r2 prints the same shape for `192.0.2.10`. That is OSPF still coming up. Wait about 20 seconds and repeat those two commands. Do not add a static route. Do not commit PIM on that first look. The success lines are `Full` and `5 packets received`.

When that ping works, on r1:

```md-cli
configure private
router "Base" {
    pim {
        admin-state enable
        apply-to none
        interface "system" {
            admin-state enable
        }
        interface "to-peer" {
            admin-state enable
        }
        rp {
            ipv4 {
                static {
                    address 192.0.2.10 {
                        group-prefix 233.252.0.1/32 { }
                    }
                }
            }
        }
    }
}
compare
commit
exit all
```

On r2 the PIM block is the same. The static RP stays `192.0.2.10`. The group prefix stays `233.252.0.1/32`. Only the underlay table above changes between the routers.

`compare` must show PIM, both interfaces, and the static RP before you commit. If it shows a BOF change, `discard` and start again. A successful `commit` prints no success text. The `*` sits on the context line, `*[pr:/configure]`, the line above `A:admin@r1#`. The hostname line does not grow a `*`. After `commit` that context line is `[pr:/configure]` with no star. `configure private` prints `INFO: CLI #2070` and `INFO: CLI #2061`. `#2061` is about leaving private mode before `commit`. It is the discard warning, and a successful commit does not print it again.

## Verify

Before the PIM commit, on each router:

```text
show router "Base" ospf neighbor
ping 192.0.2.20
```

From r2, ping `192.0.2.10`. Wait for `Full` and 5 received.

After both PIM commits:

```text
show router "Base" pim interface
show router "Base" pim neighbor
```

Run those on r1 and on r2. The neighbor command is the one the show guide titles PIM neighbor. Each neighbor row is two lines. The address is on the second line, and it is the other router's `"to-peer"` address. On this /31, r1's neighbor is `192.0.2.1` and r2's neighbor is `192.0.2.0`. The second line under a PIM interface is the DR. On `"to-peer"` both routers printed DR `192.0.2.1`, which is r2's link address. The column header `DR` sits on its own line under `Mcast Send`, so read that address with the interface name above it.

## Expected results

Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. The console banner was `TiMOS-B-26.7.R1`. Both the underlay commit and the PIM commit were accepted on r1 and on r2. A second run the same day accepted the same fences. Status stays `draft`.

The first look was `No. of Neighbors: 0` and `No route to destination`, 0 of 5. About 20 seconds later, with no config change, r1's OSPF neighbor was `Full`. The line below is from after the PIM commit, when the TTL column was 33. r2's row was the same shape toward `192.0.2.10`.

```text
to-peer                          192.0.2.20      Full       1    0       33
   0.0.0.0
No. of Neighbors: 1
```

The ping statistics line on each router was `5 packets transmitted, 5 packets received, 0.00% packet loss`. Some reply lines were prefixed with a dot. That is the CLI progress dot meeting a carriage return. The statistics line is the result.

PIM interfaces on r1. The second line is the DR. `"to-peer"` shows `192.0.2.1`.

```text
system                      Up   Up   1               30           auto
   192.0.2.10
to-peer                     Up   Up   1               30           auto
   192.0.2.1
Interfaces : 2 Tunnel-Interfaces : 0
```

r2's `"system"` DR was `192.0.2.20`. Its `"to-peer"` DR was also `192.0.2.1`.

PIM neighbor on r1, uptime about 5 seconds. The second line is r2's link address.

```text
to-peer                 1               0d 00:00:05   0d 00:01:42     105
   192.0.2.1
Neighbors : 1
```

PIM neighbor on r2. The second line is r1's link address.

```text
to-peer                 1               0d 00:00:05   0d 00:01:42     105
   192.0.2.0
Neighbors : 1
```

## If it fails

| What you see | What to check |
| --- | --- |
| MDA `1/1` says `booting` or `provisioned` | Wait until the operational state is `up`. `1/2` can stay `(not equipped)`. |
| `No. of Neighbors: 0`, or the ping says `No route to destination` | OSPF is still coming up. Wait about 20 seconds and repeat the neighbor show and the system ping. Do not add a static route. Do not commit PIM. Success is `Full` and `5 packets received`. |
| `INFO: CLI #2061` as you enter private mode | That line is about leaving private mode before `commit`. A successful commit prints nothing, and the `*` leaves the context line. |
| You are looking for `192.0.2.10` or `192.0.2.20` in the neighbor table | The second line is the peer's `"to-peer"` address. r1 sees `192.0.2.1`. r2 sees `192.0.2.0`. The DR on that link is `192.0.2.1`. |
| `show router "Base" pim neighbor` has no row | PIM `admin-state` is `enable` on both routers, `apply-to` is `none`, and interface `"to-peer"` is named with `admin-state enable` on both. The OSPF neighbor is `Full`. |
| The keyword `neighbor` is rejected | Use `?` under `show router "Base" pim` and record the command that lists neighbors. |
| The commit rejects the static RP | Stop and record the message. Do not add a candidate RP or a join policy in this lesson. |

## Check yourself

- Which routing protocol has to be `Full` before the PIM neighbor can use the system address as an RP?
- The static RP on r2 is `192.0.2.10`. Which router owns that address?
- Does this lab configure IGMP?

## Put it back

Leave the nodes up if you are going straight to lab 10. To remove only this lab's PIM, enter `configure private`, delete `router "Base" pim`, `compare`, and `commit`. On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from this directory removes the nodes. Do not run that on hardware, and do not destroy a different topology.

## Related pages

- [Multicast](../../docs/04-routing/multicast.md)
- [Lab 10](../lab-10-igmp/README.md)
- [OSPF](../../docs/04-routing/ospf.md)

## References

- Multicast Routing Protocols Guide 26.7, PIM, basic configuration. Enable PIM, add interfaces, configure a static group-to-RP mapping, and use the unicast route toward the RP. The MD-CLI example sets `admin-state enable` and `apply-to none`. The interface example sets `admin-state enable` on each named interface.
- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure router pim ipv4 admin-state` default is enable. `configure router pim rp ipv4 bsr-candidate admin-state` and `rp-candidate admin-state` default is disable.
- Clear, Monitor, Show, and Tools Command Reference 26.7. `show router pim neighbor` displays the adjacency. `show router pim interface` displays the PIM interfaces.

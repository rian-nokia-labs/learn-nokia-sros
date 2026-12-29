---
title: "Lab 02 — Interface configuration"
slug: lab-02-interface-configuration
phase: "03-networking-basics"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/02-sros-fundamentals/configuration-management.md
  - ../../docs/03-networking-basics/interfaces.md
docs:
  - title: "MD-CLI Command Reference Guide, port commands"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
  - title: "Interface Configuration Guide, Port types"
    document: "3HE 22305 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/interface-configuration/ports.html"
  - title: "Router Configuration Guide, IP router configuration"
    document: "Release 26.7.R1"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/router-configuration/ip-router-configuration.html"
---

# Lab 02 — Interface configuration

## What you will learn

How to read a connector port name, commit the connector and the breakout port, then ping one hop.

## Why this matters

The address lives on the router interface. The port has to be up first. `compare` is how you see that candidate before it becomes the running configuration.

## Before you start

[Lab 01](../lab-01-first-login/README.md) and [Interfaces](../../docs/03-networking-basics/interfaces.md).

## Concepts

Read `1/1/c1/1` from the left.

| Piece | In `1/1/c1/1` | What it is |
| --- | --- | --- |
| First number | `1` | Card slot |
| Second number | `1` | MDA |
| `c` plus a number | `c1` | Connector 1, the cage |
| Last number | `1` | First breakout port on that connector |

`1/1/c1` is the connector. `show port 1/1/c1` shows that object. The Interface Configuration Guide titles the same kind of output "QSFP28 Connector". The breakout programs the transceiver in the cage. `c1-100g` creates one 100 G port under the connector. A command that wants a port cannot use the connector. It uses the breakout port. That is why the router interface binds `1/1/c1/1`.

`1/1/c1/1` is the Ethernet port. Its properties are one level deeper:

- `configure port 1/1/c1/1 ethernet mode network`
- `configure port 1/1/c1/1 ethernet encap-type dot1q`
- `configure port 1/1/c1/1 admin-state enable`

`mode` is `access`, `network`, or `hybrid`. `network` is the default, and it is the value for this router-facing link. `encap-type` is `null`, `dot1q`, or `qinq`. `dot1q` is one VLAN tag. `qinq` is two. This lab does not set `encap-type`. The guide's breakout-port example is Configured Mode `network` and Encap Type `null`, and the ping below is untagged. Setting `dot1q` would change that port. The router interface `port` leaf accepts a port and an encapsulation. These labs bind the bare port `1/1/c1/1`.

A name with no `c`, such as `1/1/1`, has no connector. Skip the breakout and write that name in [physical.md](physical.md).

## Topology

Labs 03, 04, and 05 reuse this file. Deploy it once and keep the nodes up.

```text
r1 1/1/c1/1  --------  1/1/c1/1 r2
   192.0.2.0/31           192.0.2.1/31
```

## On a physical router

Write the real port names in [physical.md](physical.md). Skip the connector block when the name has no `c`. You need two routers for the ping, or one router and a device that answers ICMP on 192.0.2.1.

## On Containerlab

```bash
ln -s /path/to/your-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to r1 and r2 at the addresses Containerlab prints. Stay in the MD-CLI.

Before the candidate, on each node:

```text
show card state
```

`show card` lists the IOM and the CPM. It does not list the MDA. `show card state` does. Wait until MDA `1/1` operational state is `up` and the type is `me12-100gb-qsfp28`. `booting` and `provisioned` both mean not yet. On Containerlab 0.83.0 the `components` block under `kinds` in this topology did set that MDA. Do not move it because `show card` omitted the row. MDA `1/2` can stay `provisioned` and `(not equipped)`. That did not block `1/1/c1/1`.

## Configure

On r1. This is the first `commit` in the labs. Success prints no success text. The `*` leaves the prompt. An error line means the candidate is still uncommitted.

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
}
compare
commit
exit all
```

On r2, one address changes. The port, the breakout, the mode, and the interface name stay.

| Leaf | r1 | r2 |
| --- | --- | --- |
| `ipv4 primary address` | `192.0.2.0` | `192.0.2.1` |

`prefix-length 31`, `ethernet mode network`, `breakout c1-100g`, and interface `"to-peer"` stay. Leave `encap-type` unset on both.

`compare` must show the port and the interface before you commit. If it shows a BOF change, `discard` and start again.

## Verify

```text
show port 1/1/c1
show port 1/1/c1/1
show router "Base" interface "to-peer"
ping 192.0.2.1
```

Run the ping from r1. From r2, ping `192.0.2.0`.

## Expected results

`compare` listed the connector, the breakout port, and `interface "to-peer"`. `commit` printed no success text, and the `*` left the prompt.

`show port 1/1/c1` was titled `QSFP28 Connector`, with Breakout `c1-100g`, admin up, and oper up. `show port 1/1/c1/1` was admin up, oper up, Physical Link `Yes`, Oper Speed `100 Gbps`, Configured Mode `network`, and Encap Type `null`. The paste sets `mode network` and leaves `encap-type` unset. The show still says `null`.

`show router "Base" interface "to-peer"` on r1 printed:

```text
to-peer                          Up        Up/Down     Network 1/1/c1/1
   192.0.2.0/31                                                n/a
```

The header is `Opr(v4/v6)`. `Up/Down` means IPv4 is up and IPv6 is down. This lab does not configure IPv6. Ping from each side was 5 transmitted, 5 received. Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Status stays `draft`.

## If it fails

| What you see | What to check |
| --- | --- |
| `show card` has no MDA row, or `1/1` says `booting` or `provisioned` | Run `show card state`. Wait until `1/1` operational state is `up`. The type on this topology is `me12-100gb-qsfp28`. `1/2` can stay `(not equipped)`. |
| Breakout is rejected | `c1-100g` committed on that MDA on 26.7.R1. If help lists a different 100 G option for your card, use that option and write it in `physical.md`. |
| Interface is down | Port `admin-state` is still disable, or the connector was not enabled. |
| Ping times out and the interface is up | You are pinging a management address, or r2 does not have 192.0.2.1. |

## Check yourself

- Before commit, which datastore held the address?
- Why is the address not under `configure port`?
- In `1/1/c1/1`, which part is the connector, and which object gets `ethernet mode` and `encap-type`?
- The interface row says `Up/Down` and the ping is 5 received. What does that oper column mean?

## Put it back

Leave the nodes up if you are going straight to lab 03. To remove only this lab's edits, enter `configure private`, `delete` the interface and the port configuration you added, `compare`, and `commit`. On SR-SIM, `containerlab destroy -t topology.clab.yml --cleanup` from this directory removes the nodes. Do not run that on hardware.

## Related pages

- [Lab 03](../lab-03-static-routing/README.md)
- [IP addressing](../../docs/03-networking-basics/ip-addressing.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `configure port connector breakout` creates the ports under the connector. `c1-100g` is one option. `ethernet mode` is `access`, `network`, or `hybrid`. `ethernet encap-type` is `null`, `dot1q`, or `qinq`.
- Interface Configuration Guide 26.7.R1, 3HE 22305 AAAB TQZZA 01, Port types. A connector accepts the transceiver. The connector cannot be used as a port. The breakout port can. The Ethernet mode default is `network`.
- Interface Configuration Guide 26.7.R1, Configuring physical ports with CLI. `show port 1/1/c1` is the connector. `show port 1/1/c1/1` is the Ethernet port, with Configured Mode `network` and Encap Type `null` in the book example.
- Router Configuration Guide 26.7.R1, interface `admin-state`, `port`, and `ipv4 primary`. The MD-CLI `port` leaf is a port and an encapsulation. This lab binds `1/1/c1/1`.

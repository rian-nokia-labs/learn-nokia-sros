---
title: "From IOS-XE"
slug: from-ios-xe
phase: "00-getting-started"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - prerequisites.md
docs:
  - title: "MD-CLI User Guide, Editing configuration"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html"
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# From IOS-XE

## What you will learn

Where the SR OS object sits, if the command you already know is Cisco IOS-XE. The IOS-XE command is named here only as the command you are not typing.

## Why this matters

The labs are in this order. The prompt, the port, and the candidate come before any protocol. [Operational commands](../02-sros-fundamentals/operational-commands.md) is where the show columns are explained.

## Concepts

The license banner before `[/]` is not a prompt. Wait for `[/]`. Do not enter `bof private`. `admin show configuration bof` reads the boot file. `q` leaves `--(more)--`.

| Command you are not typing | What you type here |
| --- | --- |
| `configure terminal` | `configure private`. `[/]` is operational. `[pr:/configure]` is the candidate. `*` means uncommitted. |
| a commit confirmation | `compare`, then `commit`. Success prints no success text. The `*` leaves. |
| `interface HundredGigE` with an address on it | `1/1/c1` is the connector. `breakout c1-100g` creates `1/1/c1/1`. The address goes on `router "Base" interface "to-peer"`, and that interface binds the port. `Up/Down` is IPv4 up and IPv6 down. |
| `interface Loopback0` | `interface "system"`, a /32. |
| a static route whose next hop is the far loopback | The next hop is the peer's link address, with `admin-state enable`. `Act Y` and protocol `Static` are the check. |
| an OSPF `network` statement | `ospf 0`, area `0.0.0.0`, interface `"to-peer"` with `interface-type point-to-point`, and interface `"system"` with `passive true`. Delete the static route in the same candidate. Wait until the neighbor says `Full`. |
| a neighbor nested under the BGP process, and a `network` statement | The neighbor is a sibling of the group. The group holds `peer-as` and the policy. `default-action action-type accept` is the statement that accepts routes. Leave `ebgp-default-reject-policy` at its default. Read `Up/Down` and `Rcv/Act/Sent`. The summary does not print the word Established. `0/0/0` in the first seconds is the wait. |
| one more session on the same routers for EVPN | Lab 06 is a new topology. Both routers are AS 65000. The neighbor is the peer system /32. The group sets `family evpn true` and does not set `ipv4`. There is no policy unless a run after the one-minute wait still has no EVPN routes. |

`show version` should contain `TiMOS-B-26.7.R1`. `show card` is the CPM and the IOM. `show card state` is the MDA. Wait until MDA `1/1` operational state is `up`.

Lab 06's check is `show service vxlan` and `show service id 1 vxlan instance 1 destinations`. The Ethernet Segment table on that command stays empty. There is no customer ping.

[Lab 07](../../labs/lab-07-vpls-sap/README.md) adds two SAPs in one local VPLS. The IP addresses stay on the two CE router interfaces. [Lab 08](../../labs/lab-08-vprn/README.md) builds a VPRN, its own routing instance. [Lab 09](../../labs/lab-09-pim/README.md) enables PIM on the Base router. [Lab 10](../../labs/lab-10-igmp/README.md) adds one static IGMP group on a loopback. Labs 07 and 08 have not been run. Lab 09 was run on 2026-12-29 and stays `draft`. Lab 10's static group has not been committed. `loopback { }` and `loopback true` were both rejected on `TiMOS-B-26.7.R1`.

Three commands are worth memorizing before any protocol:

```md-cli
configure private
compare
commit
```

## Check yourself

- Which of those three commands copies the candidate into the running configuration, and what does the prompt look like when it worked?
- Where does the IPv4 address go, on the breakout port or on `interface "to-peer"`?

## Related pages

- [Learning path](learning-path.md)
- [Operational commands](../02-sros-fundamentals/operational-commands.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)

## References

- MD-CLI User Guide 26.7, Editing configuration. Private mode, `compare`, and `commit`.
- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.1. Model-driven is the default configuration mode.

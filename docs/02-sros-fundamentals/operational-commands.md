---
title: "Operational commands"
slug: operational-commands
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - cli-overview.md
  - configuration-management.md
docs:
  - title: "MD-CLI Command Reference, admin commands"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/oper-admin_0.html"
  - title: "MD-CLI User Guide, Editing configuration"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html"
  - title: "MD-CLI User Guide, Navigating"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/navigate.html"
---

# Operational commands

## What you will learn

The MD-CLI commands that read the router, inspect a candidate, and write the startup file. Labs 01–06 already use the show commands. This page puts them next to `admin`, and it says how to read the columns those shows print.

## Why this matters

`commit` changes the running configuration. It does not, by itself, write the file the router reads at boot. `admin save` does that write. These labs never reboot, so they commit and leave the save for a router you intend to keep.

## Concepts

Three contexts, and they are not interchangeable.

Operational commands run from `[/]`. `show` and `ping` are operational. They do not open a candidate.

`configure private` edits a candidate. `compare` shows the uncommitted diff. `info` shows the configuration in the current context. `info detail` includes values that are still at their defaults. `commit` copies the candidate into the running configuration. `discard` throws the candidate away. Leaving private mode with `exit all` also discards uncommitted edits, after the CLI asks.

`admin` is the administrative context. The command reference describes it as displaying configuration, saving, clearing sessions, and rebooting. This page uses the display and the save.

```md-cli
show version
show card
show card state
admin show configuration configure
configure private
info
compare
discard
exit all
admin save
```

## Show commands these labs use

Run these from `[/]`. On SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29:

| You want | Command | What that run showed |
| --- | --- | --- |
| Release | `show version` | `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1` |
| CPM and IOM | `show card` | The CPM and the IOM. No MDA row |
| MDA | `show card state` | MDA `1/1` as `me12-100gb-qsfp28`. Wait until operational state is `up`. `booting` and `provisioned` both mean not yet. `1/2` can stay `(not equipped)` |
| Port | `show port 1/1/c1/1` | Admin up, oper up, physical link yes, Configured Mode `network`, Encap Type `null` |
| Router interface | `show router "Base" interface "to-peer"` | Admin `Up`, oper `Up/Down`. That is IPv4 up and IPv6 down |
| Static route | `show router "Base" static-route` | `Act N` until the next hop is `admin-state enable`, then `Act Y` |
| Route table | `show router "Base" route-table 192.0.2.20/32` | `Proto` `Static` and `Pref` `5`, then `OSPF` and `10` after lab 04 |
| OSPF neighbor | `show router "Base" ospf neighbor` | `Full` on `to-peer`. Wait for that word before you trust the ping |
| BGP | `show router "Base" bgp summary` | Neighbor line at the bottom. `0/0/0 (IPv4)` at a few seconds, `3/0/3 (IPv4)` about a minute later. Lab 06's token is `(Evpn)` |

`ping` is the same kind of command. Lab 02 pings the peer's link address. Lab 03 pings the peer's system address.

## Reading the show

Read this section before lab 02. The columns are what SR-SIM `nokia_srsim:26.7.R1` printed on 2026-12-29.

A `*` on the prompt means the candidate is uncommitted. `compare` is the diff. A successful `commit` prints no success text, and the `*` leaves. An error line keeps the `*`.

`show router "Base" interface "to-peer"` heads the oper column `Opr(v4/v6)`. On r1 the row was `Up` and `Up/Down` with `192.0.2.0/31`. `Up/Down` means IPv4 is up and IPv6 is down. These labs do not configure IPv6.

`show router "Base" static-route` has an `Act` column. `Y` means the next hop is installed. `N` means the route committed and is not in the route table. Lab 03's installed row was prefix `192.0.2.20/32`, preference `5`, type `NH`, `Act Y`.

`show router "Base" route-table` has `Proto` and `Pref`. A lower preference is the route the router uses. Lab 03 printed `Static` and `5`. Lab 04 and lab 05 printed `OSPF` and `10` for `192.0.2.20/32`.

`show router "Base" bgp summary` prints a long block of counters, then the heading `BGP Summary`, then the neighbor. The neighbor line is at the bottom. Read `Up/Down` and `State|Rcv/Act/Sent (Addr Family)`. The command does not print the word Established. Lab 05's family token is `(IPv4)`: `0/0/0` in the first seconds, `3/0/3` about a minute later. Lab 06's token is `(Evpn)`: `0/0/0` in the first seconds, `1/1/1` about a minute later. `show service vxlan` is a different command. `No Matching Entries` there during that minute is the wait.

A show that stops at `--(more)--` is waiting. Space continues. `q` leaves the pager.

## Reading configuration

`info` and `compare` look at the candidate you have open. They are how you check a lab paste before `commit`.

`admin show configuration` reads configuration outside the candidate. Lab 01 uses `admin show configuration bof` and does not open `bof private`. `admin show configuration configure` is the matching read for the configure region. The output can stop at `--(more)--`. Press space, or `q`, before the next command.

`file list cf3:` lists the compact flash that holds the startup file. The [file system](file-system.md) page is where that command is explained. Do not delete `bof.cfg`, `config.cfg`, or the license file.

## Saving

`admin save` performs a configuration save. The command reference names `admin save configure` as the form that saves the configure region. Do not save the BOF. On a 26.7.R1 SR-SIM observed on 17 Dec 2026, `admin save` rewrote `cf3:\config.cfg`. This repository has not repeated that command, so there is no sample output here.

On a physical router, a `commit` is lost at reboot when auto-config-save is off and `admin save` has not run. Do not reboot to prove it. On SR-SIM, `containerlab destroy --cleanup` removes the node, so labs 01–10 still do not require a save.

These labs undo a mistake before commit with `discard` or `exit all`. They do not roll the router back to an older startup file, and they do not reboot.

## Check yourself

- You committed an interface and the prompt has no `*`. Has the startup file changed?
- `show card` has no MDA row. Which command shows MDA `1/1`?

## Related pages

- [Configuration management](configuration-management.md)
- [File system](file-system.md)
- [From IOS-XE](../00-getting-started/from-ios-xe.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)
- [Backups](../06-operations/backups.md)

## References

- MD-CLI Command Reference 26.7, admin commands. `admin` is the administrative context. `admin save` saves configuration. `admin save configure` saves the configure region. `admin show configuration configure` shows that region. https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/oper-admin_0.html
- MD-CLI User Guide 26.7, Editing configuration. Private mode discards uncommitted changes on exit. `info detail` shows a value that is still the default.
- MD-CLI User Guide 26.7, Navigating. `info detail` example.
- System Management Guide 26.7.R1. `admin save` is what persists the running configuration when auto-config-save is false.

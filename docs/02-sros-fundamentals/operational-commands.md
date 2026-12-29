---
title: "Operational commands"
slug: operational-commands
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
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

The MD-CLI commands that read the router, inspect a candidate, and write the startup file. Labs 01–05 already use the show commands. This page puts them next to `admin`.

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

```classic
# Recognition only. Stay in the MD-CLI.
# Classic admin display-config is not the command these labs type.
```

## Show commands these labs use

Run these from `[/]`. On SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29:

| You want | Command | What that run showed |
| --- | --- | --- |
| Release | `show version` | `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1` |
| CPM and IOM | `show card` | The CPM and the IOM. No MDA row |
| MDA | `show card state` | MDA `1/1` as `me12-100gb-qsfp28` after the lab 02 topology set it. Wait until the row says `up`, not `booting` |
| Port | `show port 1/1/c1/1` | Admin up, oper up, physical link yes, after lab 02's commit |
| Router interface | `show router "Base" interface "to-peer"` | The address from lab 02 |
| Static route | `show router "Base" static-route` | `Act N` until the next hop is `admin-state enable` |
| Route table | `show router "Base" route-table 192.0.2.20/32` | `Static`, then `OSPF` after lab 04 |
| OSPF neighbor | `show router "Base" ospf neighbor` | `Full` on `to-peer` |
| BGP | `show router "Base" bgp summary` | `0/0/0` at 9 seconds, `3/0/3 (IPv4)` about a minute later |

`ping` is the same kind of command. Lab 02 pings the peer's link address. Lab 03 pings the peer's system address.

## Reading configuration

`info` and `compare` look at the candidate you have open. They are how you check a lab paste before `commit`.

`admin show configuration` reads configuration outside the candidate. Lab 01 uses `admin show configuration bof` and does not open `bof private`. `admin show configuration configure` is the matching read for the configure region. The output can stop at `--(more)--`. Press space, or `q`, before the next command.

`file list cf3:` lists the compact flash that holds the startup file. The [file system](file-system.md) page is where that command is explained. Do not delete `bof.cfg`, `config.cfg`, or the license file.

## Saving

`admin save` performs a configuration save. The command reference names `admin save configure` as the form that saves the configure region. Do not save the BOF. On a 26.7.R1 SR-SIM observed on 17 Dec 2026, `admin save` rewrote `cf3:\config.cfg`. This repository has not repeated that command, so there is no sample output here.

On a physical router, a `commit` is lost at reboot when auto-config-save is off and `admin save` has not run. Do not reboot to prove it. On SR-SIM, `containerlab destroy --cleanup` removes the node, so labs 01–05 still do not require a save.

These labs undo a mistake before commit with `discard` or `exit all`. They do not roll the router back to an older startup file, and they do not reboot.

## Check yourself

- You committed an interface and the prompt has no `*`. Has the startup file changed?
- `show card` has no MDA row. Which command shows MDA `1/1`?

## Related pages

- [Configuration management](configuration-management.md)
- [File system](file-system.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)
- [Backups](../06-operations/backups.md)

## References

- MD-CLI Command Reference 26.7, admin commands. `admin` is the administrative context. `admin save` saves configuration. `admin save configure` saves the configure region. `admin show configuration configure` shows that region. https://documentation.nokia.com/sr/26-7/7750-sr/books/md-cli-command-reference/oper-admin_0.html
- MD-CLI User Guide 26.7, Editing configuration. Private mode discards uncommitted changes on exit. `info detail` shows a value that is still the default.
- MD-CLI User Guide 26.7, Navigating. `info detail` example.
- System Management Guide 26.7.R1. `admin save` is what persists the running configuration when auto-config-save is false.

---
title: "Lab 01 — First login"
slug: lab-01-first-login
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/02-sros-fundamentals/cli-overview.md
  - ../../docs/02-sros-fundamentals/bof.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
  - title: "MD-CLI User Guide, Editing configuration"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html"
---

# Lab 01 — First login

Path row 1.

## What you will learn

How to open the MD-CLI, read the prompt, read the BOF without writing it, and leave a private candidate without a commit.

## Why this matters

Every later lab starts from this prompt. If the first line is not `[/]`, stop and redo this lab.

## Before you start

- [CLI overview](../../docs/02-sros-fundamentals/cli-overview.md)
- [BOF](../../docs/02-sros-fundamentals/bof.md), for `admin show configuration bof`. The file-system page is not a step before `[/]`.
- [Access](../../docs/01-lab-setup/accessing-sros.md)

## Concepts

Operational mode looks like `[/]`. Private configuration mode looks like `[pr:/configure]`. A `*` means uncommitted edits. This lab discards those edits.

A successful `commit` prints no success text. The `*` leaves the prompt. An error line means the candidate did not commit, and the `*` stays. The first commit in these labs is lab 02.

## Topology

One node. No data link.

```text
r1
```

## On a physical router

Fill in [physical.md](physical.md). Use the console or the management address you were given. Do not reboot the router to get a clean prompt.

## On Containerlab

Link a license that matches `TiMOS-B-26.7.R1`, then deploy. The image tag and the license log line are in [Containerlab](../../docs/01-lab-setup/containerlab.md).

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

SSH to the address Containerlab prints. The username is `admin`. The password is the one published on the Containerlab Nokia SR OS page. Change it after this lab if the node is yours to keep. Do not copy the password into this repository. The first screen is a license banner. It does not wait for a key. Ignore it and wait for the MD-CLI operational root, `[/]`.

## Configure

You are not changing the router. You are entering private mode and leaving it.

Look at the prompt. It should be the operational root.

> Type:

```text
show version
show card
```

On SR-SIM `nokia_srsim:26.7.R1`, `show version` prints `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1`. Record that line in `physical.md`. `show card` lists the CPM and the IOM. It does not list the MDA. Lab 02 uses `show card state` for the MDA.

Read the BOF. Do not enter `bof private`. The output is longer than one screen and stops at `--(more)--`. Space continues. `q` leaves the pager without reading the rest. A paste that follows this command is eaten by the pager. `primary-location "cf3:\config.cfg"` is on the first screen, so you can press `q` as soon as you see it.

> Type:

```md-cli
admin show configuration bof
```

Enter private mode, look at the prompt, and leave without a commit.

> Type:

```md-cli
configure private
exit all
```

`configure private` prints `INFO: CLI #2070: Entering private configuration mode` and `INFO: CLI #2061: Uncommitted changes are discarded on configuration mode exit`. The prompt becomes `[pr:/configure]`. With no edits there is no `*`. `#2061` is a notice. `exit all` prints `INFO: CLI #2074: Exiting private configuration mode` and returns to `[/]`. A clean session does not ask you to discard.

## Verify

The prompt is `[/]`, and `show version` contains `TiMOS-B-26.7.R1`.

## Expected results

The license banner ends at `[/]` with no keypress. The prompt returns to `[/]` with no `*`. `show version` still prints `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1` on this SR-SIM image. `configure private` printed `#2070` and `#2061`, and `exit all` printed `#2074` without a discard question. Checked on that image on 2026-12-29. Status stays `draft`.

## If it fails

[Troubleshooting access](../../docs/01-lab-setup/troubleshooting-access.md).

If deploy never reaches SSH, the image tag or the license does not match 26.7.R1. If the screen is still the license banner, wait for `[/]`. If the next command after the BOF show seems to vanish, you are still in `--(more)--`. Press `q`. These labs assume model-driven mode and the MD-CLI.

## Check yourself

- What does `*` on the prompt mean, and did you see it?
- Which command reads the BOF without opening its candidate?

## Put it back

On SR-SIM:

```bash
containerlab destroy -t topology.clab.yml --cleanup
```

On hardware, log out. Do not save and do not reboot.

## Related pages

- [Configuration management](../../docs/02-sros-fundamentals/configuration-management.md)
- [Operational commands](../../docs/02-sros-fundamentals/operational-commands.md)
- [Lab 02](../lab-02-interface-configuration/README.md)

## References

- System Management Guide 26.7.R1, section 3.1 and the BOF region.
- MD-CLI User Guide 26.7, operational mode and `configure private`.

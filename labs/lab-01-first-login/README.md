---
title: "Lab 01 — First login"
slug: lab-01-first-login
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ../../docs/02-sros-fundamentals/cli-overview.md
  - ../../docs/02-sros-fundamentals/classic-vs-mdcli.md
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

## What you will learn

How to open the MD-CLI, read the prompt, read the BOF without writing it, and leave a private candidate without a commit.

## Why this matters

Every later lab starts from this prompt. If you cannot say which engine you are in, stop and redo this lab.

## Before you start

- [CLI overview](../../docs/02-sros-fundamentals/cli-overview.md)
- [Classic CLI and MD-CLI](../../docs/02-sros-fundamentals/classic-vs-mdcli.md)
- [Access](../../docs/01-lab-setup/accessing-sros.md)

## Concepts

Operational mode looks like `[/]`. Private configuration mode looks like `[pr:/configure]`. A `*` means uncommitted edits. This lab discards those edits.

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

SSH to the address Containerlab prints. The username is `admin`. The password is the one published on the Containerlab Nokia SR OS page. Change it after this lab if the node is yours to keep. Do not copy the password into this repository.

Stay in the MD-CLI for every later lab. `//` switches to the classic engine and back. These labs do not type classic configuration.

## Configure

You are not changing the router. You are entering private mode and leaving it.

Look at the prompt. It should be the operational root.

```text
show version
show card
```

On SR-SIM `nokia_srsim:26.7.R1`, `show version` prints `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1`. Record that line in `physical.md`. `show card` lists the CPM and the IOM. It does not list the MDA. Lab 02 uses `show card state` for the MDA.

Read the BOF. Do not enter `bof private`. The output is longer than one screen and stops at `--(more)--`. Press space to continue, or `q` to leave the pager, before you type the next command. A paste that follows this command is eaten by the pager. One line that shows the read worked is `primary-location "cf3:\config.cfg"`.

```md-cli
admin show configuration bof
```

Enter private mode, look at the prompt, and leave without a commit.

```md-cli
configure private
exit all
```

`configure private` prints `INFO: CLI #2070` and the prompt becomes `[pr:/configure]`. With no edits there is no `*`. `exit all` prints `INFO: CLI #2074: Exiting private configuration mode` and returns to `[/]`. A clean session does not ask you to discard.

```classic
# Recognition only. Do not type this lab in the classic engine.
# // switches engines. Walking into a context is allowed and creates nothing.
# A value is refused while configuration-mode is model-driven:
# MINOR: CLI Modification of the configuration is not allowed - 'model-driven' management interface configuration mode active.
```

## Verify

You can say, out loud:

- the TiMOS release from `show version`
- whether the first prompt line was `[/]`
- that you read the BOF and did not open `bof private`
- that you entered private mode and left it without a commit

## Expected results

The prompt returns to `[/]` with no `*`. `show version` still prints `TiMOS-B-26.7.R1 both/x86_64 Nokia 7750 SR-1` on this SR-SIM image. Checked on that image on 2026-12-29. Status stays `draft`.

## If it fails

[Troubleshooting access](../../docs/01-lab-setup/troubleshooting-access.md).

If deploy never reaches SSH, the image tag or the license does not match 26.7.R1. If the next command after the BOF show seems to vanish, you are still in `--(more)--`. Press `q`. These labs assume model-driven mode and the MD-CLI.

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

- [Lab 02](../lab-02-interface-configuration/README.md)
- [Configuration management](../../docs/02-sros-fundamentals/configuration-management.md)

## References

- System Management Guide 26.7.R1, sections 3.1, 3.5.2, and the BOF region.
- MD-CLI User Guide 26.7, operational mode and `configure private`.
- Checked on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. Status stays `draft`.

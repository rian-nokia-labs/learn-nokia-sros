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

How to open the MD-CLI, read the prompt, switch engines, and read the BOF without writing it.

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

From this directory, with your license linked as `SR_SIM_license.txt`:

```bash
containerlab deploy -t topology.clab.yml
```

SSH to the address Containerlab prints. The password is the one published on the Containerlab Nokia SR OS page. Change it after this lab if the node is yours to keep.

## Configure

You are not changing the router. You are entering private mode and leaving it.

Look at the prompt. It should be the operational root.

```text
show version
show card
```

`show version` includes the TiMOS build. Record it in `physical.md`. `show card` shows the CPM and the line card. On SR-SIM type `sr-1` you should see a CPM and one card.

Switch engines and come back. Configuration commands in the classic engine should be refused. Show commands should still run.

```md-cli
//
show version
//
```

```classic
//
show version
//
```

Read the BOF. Do not enter `bof private`.

```md-cli
admin show configuration bof
```

Enter private mode, look at the prompt, and leave without a commit.

```md-cli
configure private
exit all
```

If the CLI asks whether to discard changes, answer yes. You should not have made any.

## Verify

You can say, out loud:

- the TiMOS release
- whether the first prompt line was `[/]`
- that `//` changed engines and a second `//` restored the MD-CLI
- that you did not commit

## Expected results

The prompt returns to `[/]` with no `*`. `show version` still prints the same TiMOS line as when you started.

## If it fails

[Troubleshooting access](../../docs/01-lab-setup/troubleshooting-access.md).

If `//` does nothing, you are not at a CLI prompt. If a classic configuration command is accepted, the node is not in model-driven mode. Stop and read [Classic CLI and MD-CLI](../../docs/02-sros-fundamentals/classic-vs-mdcli.md) before lab 02. These labs assume the default.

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
- This lab has not been executed in this repository. Status stays `draft`.

---
title: "CLI overview"
slug: cli-overview
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - ../00-getting-started/what-is-sros.md
docs:
  - title: "MD-CLI User Guide, Editing configuration"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html"
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# CLI overview

## What you will learn

How to read the MD-CLI prompt and how to ask the CLI for help.

## Why this matters

The first line of the prompt tells you whether you are allowed to edit the router. The second line tells you who you are logged in as.

## Concepts

An MD-CLI session starts in operational mode. You can look at the router. You cannot change it until you enter a configuration mode.

The user guide shows an operational prompt like this:

```text
[/]
A:admin@node-2#
```

`[/]` is the operational root. `A:` is the active CPM. The name after `@` is the router name, not the username. The username is the token before `@`.

Help on the current word is `?`. Help does not change configuration. Tab completes a keyword. Neither of those enters configuration mode.

`show version` is an operational command. It runs from the operational root and also from inside an implicit configuration session when it does not try to navigate away. The line you want includes the TiMOS build. A 26.7.R1 image uses `TiMOS-B-26.7.R1`. The chassis name on that line is the platform, which is why these lessons do not hard-code one chassis.

## Check yourself

- You see `[/]` on the first line. Are you allowed to type a port address yet?
- Which part of `A:admin@node-2#` is the username?

## Related pages

- [Classic CLI and MD-CLI](classic-vs-mdcli.md)
- [Configuration management](configuration-management.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)

## References

- MD-CLI User Guide 26.7, Editing configuration, session modes and the prompt examples.
- System Management Guide 26.7.R1, section 3.5.2.

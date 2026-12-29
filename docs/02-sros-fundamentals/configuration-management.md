---
title: "Configuration management"
slug: configuration-management
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - cli-overview.md
  - classic-vs-mdcli.md
docs:
  - title: "MD-CLI User Guide, Editing configuration"
    document: "Release 26.7"
    source: "https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html"
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# Configuration management

## What you will learn

How a change gets into the running configuration, and how to leave without keeping it.

## Why this matters

The MD-CLI edits a candidate. The router does not use that candidate until `commit`. Classic CLI does not have this step. A classic command changes the running configuration immediately, which is why these labs do not type classic configuration on a model-driven node.

## Concepts

Use private configuration mode. It gives you a candidate of your own. Other sessions keep theirs. Uncommitted edits are discarded when you leave, after the CLI asks you to confirm.

```md-cli
configure private
compare
commit
discard
exit all
```

What those commands do:

| Command | Effect |
| --- | --- |
| `configure private` | Enters private mode and moves you to `/configure`. The prompt starts with `[pr:`. |
| `compare` | Shows uncommitted edits. A line that starts with `+` is only in the candidate. A line that starts with `-` is only in the baseline. |
| `commit` | Validates the candidate and copies it to the running configuration. |
| `discard` | Drops uncommitted edits and stays in configuration mode. |
| `exit all` | Leaves configuration mode. If edits remain, the CLI asks before it discards them. |

A `*` in the prompt means the candidate has uncommitted edits. A `!` means someone else committed after your baseline was taken. These labs are single-user, so you should see `*` and you should not need `update`.

`commit comment "text"` stores a comment in the commit history. Read it with:

```text
show system management-interface commit-history
```

These labs type the MD-CLI only. Classic configuration has no candidate. On a model-driven node a classic context such as `configure router interface "to-peer"` is accepted and creates nothing. A value is refused:

```text
MINOR: CLI Modification of the configuration is not allowed - 'model-driven' management interface configuration mode active.
```

```classic
# Recognition only. Do not type this in the labs.
# address 192.0.2.0/31
# no shutdown
```

## Check yourself

- The prompt is `*[pr:/configure]`. Have you changed the running router yet?
- You typed `exit all` and answered yes to the discard question. Where did the edit go?

## Related pages

- [File system](file-system.md)
- [Lab 02](../../labs/lab-02-interface-configuration/README.md)

## References

- MD-CLI User Guide 26.7, Editing configuration. Private mode, `compare`, `commit`, and `exit all`.
- System Management Guide 26.7.R1, section 3.6. `show system management-interface commit-history` and `commit comment`.

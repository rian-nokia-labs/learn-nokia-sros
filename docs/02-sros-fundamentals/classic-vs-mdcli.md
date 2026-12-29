---
title: "Classic CLI and MD-CLI"
slug: classic-vs-mdcli
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - cli-overview.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# Classic CLI and MD-CLI

## What you will learn

How to tell the engines apart, and how to switch without changing the router's configuration mode.

## Why this matters

Release 26.7 defaults to model-driven configuration mode. The MD-CLI is the engine that can commit. The classic CLI is still authorized, and in that mode its configuration access is read-only.

## Concepts

| Configuration mode | Preferred engine at login | Classic CLI configuration |
| --- | --- | --- |
| model-driven (default) | MD-CLI | Read-only |
| mixed | Classic CLI | Read-write, and MD-CLI is also read-write |
| classic | Classic CLI | Read-write. MD-CLI configuration is read-only |

These labs leave the mode at model-driven and stay in the MD-CLI. Do not change the mode to practice a classic script. On SR-SIM 26.7.R1, `//` printed `INFO: CLI #2050: Classic CLI modification of the configuration is not allowed`. Entering `configure router interface "to-peer"` was allowed and created no interface. `address 192.0.2.0/31` was refused with `MINOR: CLI Modification of the configuration is not allowed - 'model-driven' management interface configuration mode active.`

`//` is the engine switch. It is not a comment. Type it alone at the prompt. Type it again to come back.

The engines are not the same language. MD-CLI uses `admin-state enable` inside a candidate. Classic CLI uses `no shutdown`, and the change is immediate. When a lesson shows both, they are in separate fences.

```md-cli
//
```

```classic
//
```

That one command is valid in both engines. It only switches the session. It does not commit.

## Check yourself

- You switched with `//` and a configuration command was refused. Which mode are you in, and which engine?
- Does `//` change the router's stored configuration mode?

## Related pages

- [CLI overview](cli-overview.md)
- [Configuration management](configuration-management.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.1 and section 3.5.2 Table 29.

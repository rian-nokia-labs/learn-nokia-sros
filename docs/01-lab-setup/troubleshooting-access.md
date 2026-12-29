---
title: "Troubleshooting access"
slug: troubleshooting-access
phase: "01-lab-setup"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites:
  - accessing-sros.md
docs:
  - title: "Containerlab Nokia SR OS"
    document: "containerlab kind nokia_srsim"
    source: "https://containerlab.dev/manual/kinds/sros/"
---

# Troubleshooting access

## What you will learn

The checks to make when SSH or the console does not present a CLI.

## Why this matters

Later labs assume you can open a session. Fix access before you debug a route.

## If it fails

| What you see | What to check |
| --- | --- |
| `containerlab deploy` fails immediately | The image tag `nokia_srsim:26.7.R1` is loaded, and `SR_SIM_license.txt` points at a real license. |
| Deploy succeeds, SSH times out | Use the management address Containerlab printed, not a data-port address. Data ports are unnumbered until lab 02. |
| SSH authenticates and then closes | You may have replaced the startup configuration with a full `.cfg`. These labs do not ship one. Destroy and deploy again. |
| Physical console is blank | Cable, baud rate, and which CPM you are on. Ask the router owner. Do not reboot the chassis as a first step. |
| You are in the classic CLI and configuration is refused | That is expected in model-driven mode. Type `//` to return to the MD-CLI. See [Classic CLI and MD-CLI](../02-sros-fundamentals/classic-vs-mdcli.md). |

## Related pages

- [Accessing SR OS](accessing-sros.md)
- [Containerlab](containerlab.md)

## References

- https://containerlab.dev/manual/kinds/sros/
- System Management Guide 26.7.R1, section 3.5.2. Classic configuration is read-only in model-driven mode.

---
title: "Physical hardware"
slug: physical-hardware
phase: "01-lab-setup"
release: "26.7.R2"
status: draft
clis: []
environments: [physical]
prerequisites:
  - ../00-getting-started/prerequisites.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# Physical hardware

## What you will learn

What to record before a lab, and what these labs will not ask you to do.

## Why this matters

The SR OS task is the same as on SR-SIM. The port identifier and the way you reach the node are not.

## Before you start

Fill in the lab's `physical.md`:

- How you connect (console, or SSH to a management address)
- The port the lesson calls the lab port, copied from `show port` after you can log in
- Whether that name contains a connector (`c`) or is a plain port

## Concepts

These labs do not ask you to change the BOF, reload the node, delete files, or return the router to factory defaults. If the router is not running 26.7, the command tree may differ. Write the release from `show version` at the top of `physical.md` and treat any mismatch as a stop, not as a reason to upgrade in the middle of a lesson.

A second SR OS router is required for labs 03 through 05. Lab 02 can ping any host on the far side of the lab port if you do not have a second router yet. OSPF and BGP need two SR OS nodes.

## Related pages

- [Accessing SR OS](accessing-sros.md)
- [Troubleshooting access](troubleshooting-access.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01. The BOF is a separate configuration region from `configure`.

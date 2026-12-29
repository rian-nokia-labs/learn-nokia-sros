---
title: "What SR OS is"
slug: what-is-sros
phase: "00-getting-started"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites:
  - prerequisites.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# What SR OS is

## What you will learn

What you are logging into, separate from the chassis name on the label.

## Why this matters

SR OS is the software on the 7450 ESS, 7750 SR, 7950 XRS, and the Virtualized Service Router. The same CLI model is what SR-SIM runs in Containerlab. A port name changes with the hardware. The candidate configuration does not.

## Concepts

SR OS has two CLIs. The MD-CLI is the one these lessons configure with. The classic CLI is still present. In Release 26.7 the default management interface configuration mode is model-driven: MD-CLI, NETCONF, and gNMI can change configuration, and the classic CLI is read-only for configuration.

Configuration in the MD-CLI is transactional. You edit a candidate. `commit` copies that candidate into the running configuration. Leaving the configuration mode without a commit drops the uncommitted edits.

The boot options file is a separate region from the router configuration. These labs read it and do not write it.

## Check yourself

- If two routers run the same SR OS release and different chassis, which of these should match: the way a commit works, or the port identifier?

## Related pages

- [Prerequisites](prerequisites.md)
- [Classic CLI and MD-CLI](../02-sros-fundamentals/classic-vs-mdcli.md)
- [Learning path](learning-path.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.1.
- MD-CLI User Guide 26.7, Editing configuration. https://documentation.nokia.com/sr/26-7/7x50-shared/md-cli-user/edit-configuration.html

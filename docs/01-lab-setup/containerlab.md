---
title: "Containerlab"
slug: containerlab
phase: "01-lab-setup"
release: "26.7.R2"
status: draft
clis: []
environments: [sr-sim]
prerequisites:
  - ../00-getting-started/prerequisites.md
docs:
  - title: "Containerlab Nokia SR OS"
    document: "containerlab kind nokia_srsim"
    source: "https://containerlab.dev/manual/kinds/sros/"
---

# Containerlab

## What you will learn

How the virtual labs in this repository are deployed.

## Why this matters

SR-SIM is SR OS in a container. The image and the license come from Nokia. This repository only holds the topology file.

## Before you start

Install Containerlab on a host that can run containers. Download SR-SIM 26.7.R1 from the Nokia Support Portal and tag it `nokia_srsim:26.7.R1`. Details and the license link are in [containerlab/README.md](../../containerlab/README.md).

## Concepts

| Lab | Topology |
| --- | --- |
| 01 | One `sr-1` node, no data link. [topology](../../labs/lab-01-first-login/topology.clab.yml) |
| 02–05 | Two `sr-1` nodes and one link. [topology](../../labs/lab-02-interface-configuration/topology.clab.yml) |

Kind is `nokia_srsim`. Type `sr-1` is one container. Do not start with a distributed chassis.

## On Containerlab

From the lab directory:

```bash
ln -s /path/to/your-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

When the lesson is finished:

```bash
containerlab destroy -t topology.clab.yml --cleanup
```

That destroy command is for the virtual lab only.

## If it fails

A missing license or a missing image stops the deploy before SSH exists. Fix that before you debug the CLI. See [Troubleshooting access](troubleshooting-access.md).

## Related pages

- [Accessing SR OS](accessing-sros.md)
- [Containerlab notes](../../containerlab/README.md)

## References

- https://containerlab.dev/manual/kinds/sros/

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

Install Containerlab. The install command is on the [Containerlab installation page](https://containerlab.dev/install/). Download SR-SIM 26.7.R1 from the Nokia Support Portal.

The topology looks up the image name `nokia_srsim:26.7.R1`. Load the portal tarball, then tag that name if the loaded image uses a different repository:

```bash
docker image load -i srsim.tar.xz
docker tag registry.srlinux.dev/pub/nokia_srsim:26.7.R1 nokia_srsim:26.7.R1
```

Skip the `docker tag` line when `docker images` already lists `nokia_srsim:26.7.R1`. Deploy does not create an SSH server until that tag and a matching license both exist. More detail is in [containerlab/README.md](../../containerlab/README.md).

## Concepts

| Lab | Topology |
| --- | --- |
| 01 | One `sr-1` node, no data link. [topology](../../labs/lab-01-first-login/topology.clab.yml) |
| 02–05 | Two `sr-1` nodes and one link. Leave this pair up through lab 05. [topology](../../labs/lab-02-interface-configuration/topology.clab.yml) |
| 06 | EVPN-VXLAN on its own pair. [topology](../../labs/lab-06-evpn-vxlan/topology.clab.yml) |
| 07 | One PE and two CEs. [topology](../../labs/lab-07-vpls-sap/topology.clab.yml) |
| 08 | VPRN on its own pair. [topology](../../labs/lab-08-vprn/topology.clab.yml) |
| 09–10 | PIM, then the IGMP stop, on one pair. [topology](../../labs/lab-09-pim/topology.clab.yml) |
| 11–12 | IS-IS, then iBGP, on one pair. Leave it up through lab 12. [topology](../../labs/lab-11-isis/topology.clab.yml) |

Kind is `nokia_srsim`. Type `sr-1` is one container. Do not start with a distributed chassis.

## On Containerlab

From the lab directory:

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
containerlab deploy -t topology.clab.yml
```

The license has to match the image. After deploy, the container log should contain:

```text
Loading TiMOS License for 'TiMOS-B-26.7.R1' ... OK
```

A key from another release logs `Could not find a license matching version for 'TiMOS-B-26.7.R1'` and `ERROR: System not compatible with license`. The node then reboot-loops and SSH never opens. Stop and link a 26.7 key. Do not wait through that loop.

Destroy only the topology named in that lab's Put it back. Labs 02–05 share one file. Leave it up through lab 05. Labs 11–12 share one file. Leave it up through lab 12.

```bash
containerlab destroy -t topology.clab.yml --cleanup
```

That destroy command is for the virtual lab only. Do not run it on hardware.

## If it fails

A missing image tag, or a license that does not match `TiMOS-B-26.7.R1`, stops the lab before SSH exists. Fix that before you debug the CLI. See [Troubleshooting access](troubleshooting-access.md).

## Related pages

- [Accessing SR OS](accessing-sros.md)
- [Containerlab notes](../../containerlab/README.md)

## References

- https://containerlab.dev/manual/kinds/sros/

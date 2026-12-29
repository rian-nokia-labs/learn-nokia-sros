# Containerlab and SR-SIM

Virtual labs use Containerlab kind `nokia_srsim` and integrated type `sr-1`. That type is one container. The 7750 SR-1s and distributed chassis are out of scope for the first five labs.

## What you bring

This repository does not contain the router image or a license.

1. Download the SR-SIM image for Release 26.7.R1 from the Nokia Support Portal.
2. Load it and tag it `nokia_srsim:26.7.R1`.
3. Put the license file outside the git tree and point the topology at it.

The topology files set:

```yaml
image: nokia_srsim:26.7.R1
license: SR_SIM_license.txt
```

From the lab directory, link your license without copying it into git:

```bash
ln -s /path/to/your-license.txt SR_SIM_license.txt
```

`SR_SIM_license.txt` and `*.lic` are gitignored.

The username and password Containerlab applies are published in the credentials section of the [Nokia SR OS kind page](https://containerlab.dev/manual/kinds/sros/). Change the password after the first login. Do not commit it.

## How a lab starts

Containerlab enables SSH, NETCONF, and gNMI, and programs the management address into the BOF. Data ports are not addressed. You configure those in the lesson.

```bash
containerlab deploy -t topology.clab.yml
containerlab destroy -t topology.clab.yml --cleanup
```

`destroy --cleanup` is the virtual reset. Do not tell someone on a physical router to run it.

A file named `*.partial.cfg` is appended to Containerlab's default startup configuration. A full `.cfg` replaces that default and can leave SSH closed. The first five labs ship no startup configuration. You type the commands.

## Port name in these labs

The shared topology connects `r1:1/1/c1/1` to `r2:1/1/c1/1` and sets MDA 1 to `me12-100gb-qsfp28`. The MD-CLI command reference lists `c1-100g` as a connector breakout. Lab 02 sets that breakout so `1/1/c1/1` exists. A physical router uses the port name you record in `physical.md`, which may not contain a `c`.

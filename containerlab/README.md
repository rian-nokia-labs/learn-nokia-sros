# Containerlab and SR-SIM

Virtual labs use Containerlab kind `nokia_srsim` and integrated type `sr-1`. That type is one container. The 7750 SR-1s and distributed chassis are out of scope for the first five labs.

## What you bring

This repository does not contain the router image or a license.

1. Download the SR-SIM image for Release 26.7.R1 from the Nokia Support Portal.
2. Load it with `docker image load -i srsim.tar.xz`. The topology looks up `nokia_srsim:26.7.R1`. If `docker images` shows 26.7.R1 under another repository, tag it:

   ```bash
   docker tag registry.srlinux.dev/pub/nokia_srsim:26.7.R1 nokia_srsim:26.7.R1
   ```

3. Put a license that matches `TiMOS-B-26.7.R1` outside the git tree and point the topology at it. A key from another release does not boot this image.

The topology files set:

```yaml
image: nokia_srsim:26.7.R1
license: SR_SIM_license.txt
```

From the lab directory, link your license without copying it into git:

```bash
ln -sfn /path/to/your-26.7-license.txt SR_SIM_license.txt
```

`SR_SIM_license.txt` and `*.lic` are gitignored. After deploy, success in the container log is `Loading TiMOS License for 'TiMOS-B-26.7.R1' ... OK`. `Could not find a license matching version for 'TiMOS-B-26.7.R1'` means the key is for another release. The node reboot-loops and port 22 stays closed. Link a matching key and deploy again.

The username and password Containerlab applies are published in the credentials section of the [Nokia SR OS kind page](https://containerlab.dev/manual/kinds/sros/). Change the password after the first login. Do not commit it.

## How a lab starts

Containerlab enables SSH, NETCONF, and gNMI, and programs the management address into the BOF. Data ports are not addressed. You configure those in the lesson.

```bash
containerlab deploy -t topology.clab.yml
containerlab destroy -t topology.clab.yml --cleanup
```

`destroy --cleanup` is the virtual reset. Do not tell someone on a physical router to run it.

A file named `*.partial.cfg` is appended to Containerlab's default startup configuration. A full `.cfg` replaces that default and can leave SSH closed. These labs ship no startup configuration. You type the commands.

## Port name in these labs

The labs 02–05 topology connects `r1:1/1/c1/1` to `r2:1/1/c1/1` and sets MDA 1 to `me12-100gb-qsfp28`. Lab 06 uses the same port pair on its own topology, `sros-evpn`. Lab 07 uses topology `sros-vpls` and connects `r1:1/1/c1/1` to `ce1:1/1/c1/1` and `r1:1/1/c2/1` to `ce2:1/1/c1/1`. Lab 08 uses topology `sros-vprn` and the same single pair as lab 06. Labs 09 and 10 use topology `sros-mcast` and that same single pair. Labs 11 and 12 use topology `sros-isis` and that same single pair. The MD-CLI command reference lists `c1-100g` as a connector breakout. Lab 02 sets that breakout so `1/1/c1/1` exists. The same option is what lab 07 sets under connector `1/1/c2`. A physical router uses the port name you record in `physical.md`, which may not contain a `c`.

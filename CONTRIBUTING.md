# Contributing

Add a lesson by copying [docs/_template.md](docs/_template.md). Keep the headings in that order. A concept page may omit the topology and configuration sections. A lab keeps every section.

## Audience

The reader understands basic networking and has never operated SR OS. Define a Nokia term the first time you use it. Do not explain what an IP address, OSPF adjacency, or BGP session is.

## Commands

- New configuration is MD-CLI, in a fence tagged `md-cli`.
- Put the Classic CLI equivalent in a separate fence tagged `classic`.
- Put show output in a fence tagged `text`.
- Do not mix the two command languages in one fence.
- On a node whose management interface configuration mode is model-driven (the SR OS 26.7 default), Classic CLI can show state and cannot change configuration. Say that next to every classic block.
- Check the command in the SR OS 26.7 book listed in the lesson front matter before you publish it. Do not invent a leaf.
- `status: lab-verified` requires a `verified` date and the image tag or chassis release that was actually used. A doc check alone is `reviewed`.

## What does not go in git

- Nokia software images
- License files (`*.lic`, `SR_SIM_license.txt`)
- Real passwords, tokens, or customer configurations
- Text or figures copied from the SR OS Starter Pack or from a Nokia manual

Point at the book by document number and section. Quote only the command you are teaching.

## Labs

Labs 02 through 05 use [labs/lab-02-interface-configuration/topology.clab.yml](labs/lab-02-interface-configuration/topology.clab.yml). Change that file once. Do not add a second pair topology.

Startup files, if a later lab needs them, are `*.partial.cfg`. A full `.cfg` replaces the Containerlab default and can leave SSH closed.

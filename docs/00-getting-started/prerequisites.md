---
title: "Prerequisites"
slug: prerequisites
phase: "00-getting-started"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites: []
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# Prerequisites

## What you will learn

Where general networking knowledge stops and SR OS knowledge starts.

## Why this matters

The lessons use addresses, ping, static routes, OSPF, and eBGP as tasks you already know how to judge. They spend the pages on the SR OS objects that implement those tasks.

## Before you start

You should already be comfortable with:

- IPv4 addresses, prefix lengths, and ping
- A connected route versus a static route
- One OSPF area and what an adjacency is
- One eBGP session between two autonomous systems
- SSH, or a serial console, as a way to reach a device

You do not need:

- Nokia CLI experience
- Containerlab experience
- A specific chassis

## Concepts

| Term you will meet | Means |
| --- | --- |
| MD-CLI | Model-driven CLI. Configuration sits in a candidate until you commit it. |
| Classic CLI | The older CLI. In the default model-driven mode it can show state and cannot change configuration. |
| BOF | Boot Options File. Read it in these labs. Do not edit it. |
| Base router | The default routing instance, named `Base`. |
| Router interface | The IP object. It is not the same thing as a port. |
| Connector | A cage on the faceplate. A breakout creates the ports inside it. |

## Check yourself

- Which of those six terms did you already know from another vendor, and which are names you had not used?

## Related pages

- [What SR OS is](what-is-sros.md)
- [Learning path](learning-path.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, sections 3.1 and 3.5.2. Model-driven is the default configuration mode.

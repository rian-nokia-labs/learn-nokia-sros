---
title: "BOF"
slug: bof
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli, classic]
environments: [physical, sr-sim]
prerequisites:
  - file-system.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
---

# BOF

## What you will learn

What the boot options file is, and how to read it.

## Why this matters

The BOF is its own configuration region. It holds the image location, the primary configuration file, and the license location. A mistake there is a boot problem, not a routing problem. These labs do not write it.

## Concepts

Read the BOF from the MD-CLI with an admin show. The classic engine can print it with `show bof`. Both are reads.

```md-cli
admin show configuration bof
```

On a 24-row terminal this output stops at `--(more)--`. Press space, or `q`, before the next command. A paste queued behind this show is consumed by the pager. `primary-location "cf3:\config.cfg"` is one line that shows the read worked.

```classic
show bof
```

You are looking for three locations: the primary configuration, the primary image, and the license. On SR-SIM, Containerlab has already filled the management address into this file. Leave it.

The BOF has its own candidate (`bof private` in the user guide's configuration regions). Opening that candidate is how an upgrade procedure edits boot options. It is not part of lab 01 through lab 05. If you open it by mistake, `discard` and leave. Do not `commit`.

## Check yourself

- Name the three locations a BOF is there to point at.
- Why is `commit` inside the BOF region out of scope for these labs?

## Related pages

- [File system](file-system.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)

## References

- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01. The BOF is a separate configuration region from `configure`.
- MD-CLI User Guide 26.7. Configuration regions include `bof`, `configure`, `debug`, and `li`.

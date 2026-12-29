---
title: "File system"
slug: file-system
phase: "02-sros-fundamentals"
release: "26.7.R2"
status: draft
clis: [md-cli]
environments: [physical, sr-sim]
prerequisites:
  - configuration-management.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
  - title: "MD-CLI Command Reference Guide"
    document: "3HE 22309 AAAD TQZZA 01"
    source: "nokia-sr-os-md-cli-command-reference-26.7.r1.pdf"
---

# File system

## What you will learn

Where the running configuration is stored, and how to list that directory without changing it.

## Why this matters

A commit updates the running configuration. `admin save` writes that configuration to the startup file on the compact flash, usually `cf3:\config.cfg`. These early labs commit. They do not have to save, and they do not delete files.

## Concepts

Compact flashes are named `cf1:`, `cf2:`, and `cf3:`. List a flash from the MD-CLI:

```md-cli
file list cf3:
```

```classic
# Classic configuration is refused in model-driven mode.
# The classic file command is under "file" in the Classic CLI Command Reference.
# Use the MD-CLI "file list" command in these labs.
```

In model-driven mode, stay in the MD-CLI and use `file list`. The command reference gives `file version` a mandatory URL, for example `file version cf3:\config.cfg`, when you need the build of a file rather than a directory listing.

Do not remove `bof.cfg`, `config.cfg`, or the license file. Do not copy an image onto the flash as part of these labs.

## Check yourself

- What is the difference between `commit` and `admin save`?

## Related pages

- [Configuration management](configuration-management.md)
- [BOF](bof.md)

## References

- MD-CLI Command Reference Guide 26.7.R1, 3HE 22309 AAAD TQZZA 01. `file` operational commands. `file version` takes a URL.
- System Management Guide 26.7.R1. The commit history records whether the commit was saved to `cf3:\config.cfg`.

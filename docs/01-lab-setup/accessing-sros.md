---
title: "Accessing SR OS"
slug: accessing-sros
phase: "01-lab-setup"
release: "26.7.R2"
status: draft
clis: []
environments: [physical, sr-sim]
prerequisites:
  - ../00-getting-started/prerequisites.md
docs:
  - title: "System Management Guide"
    document: "3HE 22326 AAAB TQZZA 01"
    source: "https://documentation.nokia.com/"
  - title: "Containerlab Nokia SR OS"
    document: "containerlab kind nokia_srsim"
    source: "https://containerlab.dev/manual/kinds/sros/"
---

# Accessing SR OS

## What you will learn

How to open a session. The prompt you should see is covered in [CLI overview](../02-sros-fundamentals/cli-overview.md).

## Why this matters

The management address is how you reach the node. It is not one of the lab data addresses.

## On a physical router

Use the console or the management address the router owner gave you. Write both in the lab's `physical.md` before you change anything. Do not assume a factory-default login, and do not reset the router to create one.

## On Containerlab

Follow [Containerlab](containerlab.md). After `containerlab deploy`, SSH to the address Containerlab prints for the node. The username and password are the ones in the Containerlab credentials section. Change the password after you are in. Do not put that password in git.

Containerlab has already enabled SSH and written the management address into the BOF. You do not repeat that work in lab 01.

## If it fails

Use [Troubleshooting access](troubleshooting-access.md).

## Related pages

- [Physical hardware](physical-hardware.md)
- [Lab 01](../../labs/lab-01-first-login/README.md)

## References

- Containerlab Nokia SR OS kind, credentials and management address. https://containerlab.dev/manual/kinds/sros/
- System Management Guide 26.7.R1, 3HE 22326 AAAB TQZZA 01, section 3.1. The default management interface configuration mode is model-driven.

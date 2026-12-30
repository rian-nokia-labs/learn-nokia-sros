# Learn Nokia SR OS

Hands-on lessons for people who already understand IP, static routes, a single-area OSPF adjacency, and a single eBGP session, and who have never operated Nokia SR OS.

The subject is the operating system. The same lessons run on a physical Nokia router and on a Containerlab SR-SIM node. Chassis type is a variable you write down, not the course.

## Start here

1. [Who this is for](docs/00-getting-started/prerequisites.md)
2. [What SR OS is](docs/00-getting-started/what-is-sros.md)
3. [Learning path](docs/00-getting-started/learning-path.md)
4. [CLI overview](docs/02-sros-fundamentals/cli-overview.md), then [Lab 01, first login](labs/lab-01-first-login/README.md)

If you already configure Cisco IOS-XE, read [From IOS-XE](docs/00-getting-started/from-ios-xe.md) before lab 01.

## Two ways to practice

| Environment | How you start |
| --- | --- |
| Physical router | [Reach the CLI](docs/01-lab-setup/accessing-sros.md) on the console or management address you were given. Do not assume the router is factory default. |
| Containerlab | [SR-SIM setup](docs/01-lab-setup/containerlab.md). Kind `nokia_srsim`, type `sr-1`. You bring the image and the license. This repository does not contain either. |

## Status

Every lesson is a draft until its commands have been checked against the SR OS 26.7 books and, for `status: lab-verified`, actually run. Nothing in this repository is lab-verified yet. Labs 01–06 were run on SR-SIM `nokia_srsim:26.7.R1` on 2026-12-29. They stay `draft`. Labs 07 and 08 have not been run. Lab 09 was run on that same image and stays `draft`. Lab 10 is a stop. There is no loopback line to type. The errors stay on that lab. Labs 11 and 12 are drafts and have not been run. They stay `draft`.

The image to run is `nokia_srsim:26.7.R1`. The front matter `release` is the book range. `26.7.R2` is the top of that range, not a second image. See [official documentation](references/official-documentation.md). How a lesson is counted done is in [Introduction](docs/00-getting-started/introduction.md).

## Layout

| Path | What it holds |
| --- | --- |
| `docs/` | Concept pages, in learning order. Phase 06 and phase 07 are map pages. What you will learn on those pages says nothing yet |
| `labs/` | Hands-on labs. Labs 02–05 share one two-node topology. Labs 09 and 10 share another. Labs 11 and 12 share another. Labs 06, 07, and 08 each have their own. |
| `containerlab/` | How to obtain the SR-SIM image and where the license file lives |
| `references/` | The Nokia books these lessons are checked against |
| `docs/_template.md` | The template for a new lesson |

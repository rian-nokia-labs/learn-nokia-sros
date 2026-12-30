# Changelog

## Unreleased

- Moved the guide from `nokia-sros-learning/` to the repository root.
- Added the lesson template, the documentation index, and draft pages for the first five labs.
- Lessons are `status: draft`.
- Labs 01–05 were run on SR-SIM `nokia_srsim:26.7.R1` (`TiMOS-B-26.7.R1`) on 2026-12-29. The lessons now include that output. The reader types MD-CLI.
- Added an operational-commands page for the show commands and `admin save`. These labs discard an uncommitted edit. They do not roll back or reboot.
- Lessons teach the MD-CLI only.
- Lab 02 explains the connector port name. `1/1/c1` is the connector. `1/1/c1/1` is the breakout port, set to Ethernet mode `network`. The lab does not set `encap-type`.
- Added lab 06, a draft EVPN-VXLAN VPLS on its own two-node topology. The check is the EVPN session and the VXLAN destination. The lab has not been run.
- Recorded the 2026-12-29 SR-SIM rerun of labs 01–06 in the lesson wording. Lab 06 reached `1/1/1 (Evpn)` and a VXLAN destination after about a minute, with no policy. Lessons stay `draft`. Added [From IOS-XE](docs/00-getting-started/from-ios-xe.md) and a show-reading section on the operational-commands page.
- Added lab 07, a draft local VPLS with two SAPs on topology `sros-vpls`, and lab 08, a draft VPRN on topology `sros-vprn`. Neither lab has been run. Lessons stay `draft`.
- Added lab 09, a draft PIM neighbor on topology `sros-mcast`, and lab 10, a draft static IGMP group on that same topology. Neither lab has been run. Lessons stay `draft`.
- Recorded the 2026-12-29 SR-SIM run of lab 09. The PIM neighbor on `"to-peer"` is the peer link address. Lab 10's empty `loopback { }` was rejected with CLI `#2002`. The fence now uses `loopback true`. The static group has not been committed. Lessons stay `draft`.
- Recorded the same day's rerun. `loopback true` was rejected with `MGMT_CORE #2201`. Lab 10 no longer pastes a loopback line. The `TiMOS-B-26.7.R1` banner is on the container console. SSH starts at the EULA. Lessons stay `draft`.
- The learning path is the only start order. Lab 10's path cell matches its stop. Concept-page command blocks say to paste the lab. The Containerlab page lists every topology and leaves the shared pair up through lab 05. Lessons stay `draft`.
- Lab 09 now calls lab 10 a stop. Each lab names its path row. The image to run is `nokia_srsim:26.7.R1`. Lessons stay `draft`.
- Added lab 11, a draft IS-IS adjacency on topology `sros-isis`, and lab 12, a draft iBGP session on that same pair. Neither lab has been run. Lessons stay `draft`.

`LICENSE` is still a placeholder. Do not treat the repository as licensed for reuse until that file is replaced.

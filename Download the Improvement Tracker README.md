# Learn Nokia SR OS: Improvement Tracker

> **Purpose:** Track, prioritize, validate, and document improvements to the customer-facing `learn-nokia-sros` repository. This is a maintainer document, not a customer lesson. Suggested repository location: `docs/IMPROVEMENTS.md` or `IMPROVEMENTS.md` at the root.

## Project goal

Help customers with networking fundamentals but **no prior Nokia SR OS experience** learn to operate SR OS using either physical evaluation hardware or Containerlab with SR-SIM. Teach the operating system first; explain hardware-specific differences only where needed.

## Current baseline (reviewed 2026-12-29)

- Five draft labs: first login, interface configuration, static routing, OSPF, BGP.
- Labs 02–05 reuse a two-node Containerlab topology.
- Lessons use MD-CLI, with Classic CLI comparisons, physical-hardware worksheets, and official documentation references.
- `.github/workflows/docs.yml` runs `scripts/check_docs.py` for structural checks.
- **No lab is marked `lab-verified`.** The repository `LICENSE` is a placeholder.

Source: OneDrive archive `learn-nokia-sros-main.zip`, reviewed 2026-12-29. These findings are a documentation review, not evidence of successful lab execution.

## Priority definitions

| Priority | Meaning |
| --- | --- |
| P0 | Blocks safe public/customer release or risks misleading operational instructions. |
| P1 | Blocks reliable self-service completion of the initial learning path. |
| P2 | Improves accessibility, maintenance, or expansion after core labs work. |

## Improvement backlog

| ID | Priority | Status | Files / area | Improvement | Acceptance criteria |
| --- | --- | --- | --- | --- | --- |
| IMP-001 | P0 | Open | `LICENSE`, `README.md` | Choose and publish an approved license; confirm Nokia branding and third-party content permissions before public distribution. | Actual license text committed; distribution and attribution reviewed. |
| IMP-002 | P0 | Open | `labs/lab-01-first-login/` through `lab-05-bgp/` | Execute each lab on the declared SR-SIM image/release; capture sanitized evidence and failures. | Each lab records tested release, image tag, date, commands, observed results, and reviewer; only then set `status: lab-verified`. |
| IMP-003 | P0 | Open | `labs/lab-05-bgp/README.md`, `docs/04-routing/bgp.md` | Validate advertised and received BGP prefixes; avoid assuming a broad accept policy alone advertises the loopback. Consider explicit export policy and prefix filtering. | Both peers establish; intended /32 is shown as advertised and received; route source is demonstrated; policy is scoped to lab prefixes. |
| IMP-004 | P1 | Open | `README.md`, `docs/00-getting-started/`, `docs/01-lab-setup/` | Provide one unmistakable beginner path: choose environment, prerequisites, deploy/access, first success, next lesson. | A first-time user can complete Lab 01 using only linked instructions and known prerequisites. |
| IMP-005 | P1 | Open | `containerlab/README.md`, `docs/01-lab-setup/containerlab.md` | Add host requirements, installation verification, image/license acquisition guidance, image-tag checks, SSH troubleshooting, and teardown examples. Do not distribute proprietary images or licenses. | Setup tested on a documented host/Containerlab version; expected outputs and recovery steps included. |
| IMP-006 | P1 | Open | `docs/01-lab-setup/physical-hardware.md`, `labs/*/physical.md` | Add explicit ownership/approval, isolated ports, pre-change snapshots, management-access protection, and per-lab rollback steps. | Physical instructions can be followed without changing BOF, rebooting, or affecting production connectivity; differences are clearly marked. |
| IMP-007 | P1 | Open | `labs/lab-02-interface-configuration/` through `lab-04-ospf/` | Verify port breakout/MDA mapping, MD-CLI syntax, OSPF activation and static-route removal on the selected release. | Two-node topology deploys; link ping, remote /32 static route, and OSPF Full adjacency each pass with captured outputs. |
| IMP-008 | P1 | Open | `assets/diagrams/`, relevant lessons | Add original, labeled diagrams: port vs router interface, candidate/commit workflow, two-node IP topology, route-source transition, eBGP policy flow. | Every initial lab has a readable topology/concept diagram with accessible alt text. |
| IMP-009 | P1 | Open | `scripts/check_docs.py`, `.github/workflows/docs.yml` | Extend CI with YAML parsing/schema checks, Markdown lint, local/external link checking, and metadata checks. Keep structural CI separate from actual router tests. | CI fails on invalid YAML, broken local links, missing required metadata, and secret-like files; does not claim to validate SR OS behavior. |
| IMP-010 | P2 | Open | `docs/`, `README.md` | Add a browsable docs site (for example MkDocs Material) after navigation and links are stable. | Searchable navigation and working links; published content clearly distinguishes draft from verified. |
| IMP-011 | P2 | Open | `docs/05-services/` through `07-automation/` | Keep placeholder pages labeled as planned, not completed; expand only after initial labs are verified. | Learning path distinguishes available lessons from future topics. |
| IMP-012 | P2 | Open | `CONTRIBUTING.md`, lesson template | Formalize review workflow and version matrix for Classic CLI/MD-CLI, SR-SIM, and physical variants. | Contributors can submit a lesson with sources, validation evidence, release, platform, and safety notes. |

## Suggested implementation order

### Milestone 1: Safe foundation
- [ ] IMP-001 License and distribution approval
- [ ] IMP-004 First-time onboarding path
- [ ] IMP-005 Reproducible Containerlab setup
- [ ] IMP-006 Physical-router safety checks

### Milestone 2: Verified core experience
- [ ] IMP-002 Run and document Labs 01–03
- [ ] IMP-007 Validate interface, static route, and OSPF steps
- [ ] IMP-008 Add initial diagrams

### Milestone 3: Routing and quality gates
- [ ] IMP-003 Validate BGP policy and route advertisement
- [ ] IMP-002 Complete verification of Labs 04–05
- [ ] IMP-009 Strengthen CI checks

### Milestone 4: Polish and expansion
- [ ] IMP-010 Documentation website
- [ ] IMP-011 Expand advanced curriculum
- [ ] IMP-012 Contributor validation workflow

## Standard improvement record

Copy this block for each new issue or pull request:

```markdown
### IMP-XXX: Short title
- **Priority:** P0 / P1 / P2
- **Status:** Open / In progress / Blocked / Ready for review / Done
- **Affected files:** `path/to/file.md`
- **Problem:** What a learner cannot do or might misunderstand.
- **Proposed change:** Concrete content, command, topology, or automation change.
- **Evidence:** Nokia documentation URL, release notes, or observed lab output.
- **Validation environment:** Physical platform or SR-SIM image tag; SR OS and Containerlab versions.
- **Test procedure:** Reproducible steps and expected results.
- **Actual result:** Sanitized output or link to test artifact.
- **Safety/compatibility:** CLI mode, platform differences, rollback and customer impact.
- **Acceptance criteria:** Observable conditions for closing this item.
- **Owner / PR:** TBD
- **Completed:** YYYY-MM-DD
```

## Lab verification checklist

- [ ] Record SR OS release and exact SR-SIM image tag or physical chassis/software version.
- [ ] Record Containerlab version and host environment when applicable.
- [ ] Confirm prerequisites, topology, license handling, and access.
- [ ] Execute all commands in the stated CLI mode, not just a syntax review.
- [ ] Save sanitized `show`/verification output proving the stated success condition.
- [ ] Test at least one common failure and its documented recovery.
- [ ] Confirm cleanup/reset instructions are safe for the environment.
- [ ] Review all external documentation links and release-specific claims.
- [ ] Have a second engineer review changes before setting `lab-verified`.

## Definition of done

An improvement is **Done** only when its acceptance criteria are met, source references are linked, documentation and CI checks pass, and any required hands-on lab results are recorded. **Documentation-reviewed is not lab-verified.**

## Change log

| Date | Improvement | Change | Evidence / PR |
| --- | --- | --- | --- |
| 2026-12-29 | Initial backlog | Created prioritized review tracker from uploaded repository archive. | `learn-nokia-sros-main.zip` |

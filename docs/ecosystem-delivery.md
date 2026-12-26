# Ecosystem delivery ledger

The ecosystem keeps independent project identities, version schemes and release
cadences. A delivery record makes the current state and evidence discoverable; it
does not synchronize versions or replace repository READMEs, manifests, Releases,
or Actions results.

## Native GitHub mechanism

This repository provides three labels:

| Label | Meaning |
| --- | --- |
| `ecosystem-delivery` | Version, compatibility, validation, or delivery evidence. |
| `delivery-needs-review` | New or changed record awaiting maintainer review. |
| `delivery-approved` | Maintainer reviewed the evidence and accepted the recorded state. |

Use the **Ecosystem delivery record** issue form in this repository. Keep one
current issue per repository when records are maintained individually. The initial
organization-wide issue is a consolidated 17-repository baseline and may link to
those per-repository records as they are created.

Current baseline: [ecosystem delivery issue #9](https://github.com/WPBase-MobileCore/.github/issues/9).
The related [UWP-2017 runner blocker #8](https://github.com/WPBase-MobileCore/.github/issues/8)
records unverified legacy runner capacity without claiming that a runner exists.

Required evidence:

- repository, classification, lifecycle and documented owner;
- default branch, full source commit and source manifest/package version;
- stable tag, source commit and Release URL, or an explicit `none`;
- supported platforms, minimum OS, architectures, package identity and migration
  constraints;
- active branches/candidate PRs with ahead/behind state and links;
- migration/deploy order, dependencies, rollback and previous known-good release;
- exact CI, signing, device and store state, including `not run` where applicable;
- owners, blockers and related issues;
- completed-but-not-merged or released work and the decision required;
- last verified date.

The issue form starts with `delivery-needs-review`. A maintainer checks the linked
evidence, then replaces that label with `delivery-approved`. Approval accepts the
record; it does not certify unrun device, signing or store validation.

## Source of truth

| Fact | Source of truth |
| --- | --- |
| Source version | Project manifest or build metadata. |
| Published binaries | Project GitHub Release assets and authorized store channels. |
| Build/test result | Exact Actions run and commit. |
| Compatibility | Project README, manifest and compatibility records. |
| Current ecosystem status | Approved delivery issue. |

Do not copy secrets, private repository URLs, signing material, personal data or
unreleased private capabilities into public records. Link to access-controlled
evidence without exposing it.

## Optional native project view

The same issues can be added to one organization GitHub Project table with text,
date and single-select fields for repository, manifest version, stable tag, CI,
signing, device validation, delivery channel and last verified date. This is
optional; no external service or separate database is required.

## Update cadence

Refresh a record when any of the following changes: default-branch release,
manifest version, supported architecture/minimum OS, CI health, signing state,
device/store validation, ownership, blocker, or completed-not-merged branch.
Records should link to evidence captured on the date stated; do not imply that an
old green run validates a newer commit.

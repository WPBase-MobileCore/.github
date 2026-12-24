# Repository baseline

## Required for active repositories

- `README.md`: purpose, real status, supported platforms and architectures, install,
  development, build, test, ecosystem integration, valid CI badge, release/docs links,
  contribution path, license, and third-party notices.
- `AGENTS.md`: project structure, commands, constraints, minimum OS, API/SDK rules,
  core entry points, acceptance checks, forbidden operations, and rollback boundary.
- `CONTRIBUTING.md`: development setup, validation, commit and PR expectations.
- `SECURITY.md`: supported versions and a private vulnerability reporting route.
- `CHANGELOG.md`: user-visible changes by the project's existing version scheme.
- `CODEOWNERS`: accountable maintainers or team; placeholders must be replaced.
- `.editorconfig` and `.gitignore`: consistent text handling and local/build exclusions.
- Issue forms and a pull request template: enough structure for reproducible reports.

`LICENSE` must reflect the actual license and copyright holders. Do not replace an
existing license with MIT or another license as part of a governance change. When
third-party code is bundled, retain its notice and document the applicable terms.

## Classification

Classify repositories by their primary deliverable: UWP client, Android client,
server, SDK, documentation, infrastructure, or archived. A mixed repository may
have multiple CI jobs but should have one clear primary classification.

Archived repositories should remain readable, identify their status and replacement
if known, and retain historical license and release records. Do not add active
product promises to archived READMEs.

## Information isolation

Public README files and organization profiles must not expose private repository
URLs as public source links, internal hostnames, deployment credentials, signing
material, private API internals, unapproved user data, or unreleased capabilities.
Private handoff and audit documents stay in access-controlled repositories.

## Ownership and review

Engineering infrastructure changes use dedicated branches and pull requests. For
repositories with concurrent product work, audit read-only first and check the
latest default branch immediately before opening or updating the PR. Do not merge
over unresolved conflicts or bypass required checks.

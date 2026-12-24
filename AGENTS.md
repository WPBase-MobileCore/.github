# MobileCore shared engineering rules

These rules apply to every WPBase-MobileCore repository. A repository-level
`AGENTS.md` may add stricter constraints but must not weaken security, licensing,
compatibility, or production-safety requirements.

## Start here

1. Read the repository `README.md`, `AGENTS.md`, `CONTRIBUTING.md`, and current
   handoff or compatibility documents before changing code.
2. Inspect the default branch, open pull requests, and recent Actions results.
   Other agents may be working in the same repository.
3. Use a dedicated governance or feature branch. Never force-push, reset a shared
   branch, or overwrite another agent's work.
4. Keep business logic out of engineering-governance changes unless the change is
   required to repair a build and has been explicitly assigned.

## Build and test

- Use the repository's documented toolchain and build scripts. Do not raise
  `minSdk`, `TargetDeviceFamily/MinVersion`, deployment target, or architecture
  requirements merely to make CI pass.
- Build every architecture the project actually supports. ARM64 and x64 are not
  implicit for Windows Phone clients.
- Run the documented unit, protocol, integration, lint, package, and compatibility
  checks that apply. Record checks that require Windows, a device, or production
  credentials as not run rather than implying success.
- Keep generated packages, caches, local configuration, certificates, and user
  data out of Git.

## API and SDK use

- Use the public developer reference for supported HTTP APIs and OAuth flows.
- Treat package contents and client configuration as readable by users. Never put
  passwords, private keys, access tokens, or service credentials in an app package.
- Preserve existing package identity, namespaces, migration paths, and minimum OS
  compatibility unless a reviewed project decision changes them.

## Pull requests and commits

- Use focused commits and conventional commit prefixes where the repository already
  does so: `docs:`, `ci:`, `build:`, `test:`, `fix:`, `feat:`, `chore:`.
- Explain the problem, evidence, validation performed, compatibility impact, and
  rollback path in the pull request.
- Rebase or merge the latest default branch only after checking for concurrent work.
- A green workflow is evidence for the exact commit and runner that produced it; it
  is not a substitute for device validation.

## Security and signing

- Report vulnerabilities through the repository's private security reporting path.
  Do not open a public issue containing exploit details or credentials.
- Production PFX, JKS, passwords, tokens, and deployment credentials belong only in
  GitHub Secrets or the approved signing infrastructure.
- Pull request builds must be unsigned and must not receive production secrets.
- Never generate a replacement production certificate. Verify Publisher, validity,
  architecture, package identity, signature, and SHA-256 before release.

## Production boundary

Production deployment, database migration, secret injection, DNS changes, and store
submission are outside ordinary CI authorization. They require the designated
maintainer, a reviewed release, an approved rollback plan, and the existing store or
service review process. Do not run recovery or migration scripts against production
while developing or testing.

## Definition of done

- The change is scoped to the assigned work and the final diff has been reviewed.
- Relevant local checks and GitHub Actions have actually run; links to results are
  recorded in the pull request or handoff.
- Documentation, changelog, compatibility notes, and version metadata are updated
  when affected.
- Unrun checks, external blockers, and required administrator actions are stated
  plainly.

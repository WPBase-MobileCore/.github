# Release management

## Versioning

Each project keeps its existing version scheme and release cadence. Do not synchronize
all repositories to one version. The package manifest or build metadata is the source
of truth; a release tag must match it.

Use the project's established tag prefix. For projects without a convention, prefer
`v<package-version>` for stable releases and an explicit prerelease suffix for beta
versions. Documentation releases may use a dated tag such as `docs-YYYY.MM.DD`.

## Release contents

A release should contain:

- architecture-specific install packages and required dependency packages;
- SHA-256 checksums covering every published binary;
- dependency and minimum-system notes;
- user-visible changes and upgrade caveats;
- the source commit or tag corresponding to the artifacts;
- signing status and any uncompleted device validation.

Release notes must not claim tests, compatibility, or downloads that were not
verified. Keep draft and prerelease status accurate.

## Separation from pull request CI

Pull request and ordinary push CI build unsigned packages with read-only permissions.
Formal signing and publication run only from an authorized tag, after required checks,
inside a protected environment. Store submission follows the existing developer API,
authorization, and review process; CI must not bypass store approval.

## Rollback

Before publication, identify the previous known-good release and whether the store
or update channel can withdraw or demote the new version. Rollback must preserve user
data and must not silently downgrade a package identity or database schema.

## Reusable UWP release contract and migration

The reusable UWP release workflow remains backward compatible with existing
callers. It derives the package version from every main APPX manifest and requires
the pushed tag to match `v<package-version>` exactly for a stable release or
`v<package-version>-<prerelease-suffix>` for a prerelease. A suffix automatically
marks the GitHub Release as a prerelease; an exact version tag marks it stable.
All main architectures must report the same package version.

Project-specific notes are preserved in this order:

1. existing Release body text outside the generated evidence markers;
2. repository-relative `RELEASE_NOTES.md`, when present;
3. generated evidence only.

The generated block is delimited by
`<!-- mobilecore-release-evidence:start -->` and
`<!-- mobilecore-release-evidence:end -->`. Reruns replace only that block. Notes
from the previous workflow version, which had no markers and used the legacy
`## MobileCore UWP release` heading, are replaced on the first upgraded rerun.

Callers may opt into dependency completeness with a JSON array of case-insensitive
APPX file-name wildcard patterns:

```yaml
with:
  required-dependencies: '["Microsoft.VCLibs.*.appx", "Microsoft.NET.CoreRuntime.*.appx"]'
  release-notes-file: RELEASE_NOTES.md
```

The default is `[]`, so existing callers do not gain a new required input. Every
produced APPX is still signed, verified, checksummed and uploaded; the new check
fails before signing when a declared dependency pattern has no match.

Legacy toolchains can select an exact MSBuild executable without changing shared
defaults:

```yaml
with:
  runner-labels: '["self-hosted","Windows","UWP-2017"]'
  msbuild-path: 'C:\Program Files (x86)\Microsoft Visual Studio\2017\Community\MSBuild\15.0\Bin\MSBuild.exe'
```

`msbuild-path` defaults to an empty string, which preserves `vswhere -latest`.
When supplied, the path must exist and name `MSBuild.exe`; the release workflow
passes it through to the unsigned build. This is preferable to changing the
shared default when a legacy runner also has newer Visual Studio installations.

### Migration steps

1. Merge the reviewed `.github` change after organization validation passes.
2. Publish a reviewed `.github` release/tag and update each caller to that immutable
   ref in a focused pull request. Do not use mutable `@main` for production release.
3. Create and protect the `release` environment, restrict it to approved tags and
   require maintainer review. A missing environment is auto-created without
   protection rules; the workflow name alone is not a security boundary.
4. Keep caller `secrets:` forwarding. Same-named environment secrets take
   precedence once the called publish job references `release`.
5. Add `RELEASE_NOTES.md` and project-specific `required-dependencies` patterns
   where applicable. Preserve specialized build scripts, tests and runner labels.
6. Run one authorized real tag through the upgraded workflow and inspect package
   version parity, prerelease state, notes, dependencies, signatures, checksums and
   assets. Governance validation alone does not prove the signing/publish path.

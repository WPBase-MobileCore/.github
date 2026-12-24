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

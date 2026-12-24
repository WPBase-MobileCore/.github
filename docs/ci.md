# CI architecture

## Reusable workflows

Shared workflows live in this repository under `.github/workflows`. Callers should
pin a reviewed commit or tag rather than tracking a mutable branch for production
release jobs.

| Workflow | Use |
| --- | --- |
| `uwp-ci.yml` | Windows UWP restore, tests, architecture matrix, APPX build, manifest/PE-compatible package checks, and unsigned artifacts |
| `dotnet-ci.yml` | .NET restore/build and an explicit list of test commands |
| `android-ci.yml` | Gradle Wrapper, Java/Android SDK, tests, lint, and APK/AAB artifacts |
| `docs-ci.yml` | Python documentation dependencies, generation, validation, and generated-output drift checks |
| `uwp-release.yml` | Protected tag-only signing, Publisher/certificate/signature verification, SHA-256, and GitHub Release assets |

Projects with a specialized, working build script pass it to the reusable workflow
or retain a dedicated workflow. Uniformity must not remove project-specific native
dependency, package-layout, or compatibility verification.

`build-script-args` accepts a JSON object of named parameters. An array of alternating
`-Name` and value pairs is also accepted for existing callers; both forms are converted
to a PowerShell hashtable before invocation so named script parameters bind correctly.

## Architecture and compatibility

- Build ARM32 and x86 when those are the declared UWP targets.
- Add ARM64 or x64 only when project metadata and documentation explicitly support
  them.
- When an architecture has a conditional minimum version, pass
  `architecture-min-versions` to `uwp-ci.yml` instead of raising the base manifest
  minimum for every architecture.
- Hosted `windows-2022` can build many legacy-minimum UWP projects with an installed
  newer UAP SDK, but it does not include every legacy extension SDK. Projects that
  require VS2017, UAP 15063, or the Windows Mobile Extension SDK must pass
  `runner-labels` for an approved self-hosted runner rather than changing project
  targets. The runner image, installed components, and native toolchain must be
  documented and kept available.
- Preserve the project's declared `TargetDeviceFamily/MinVersion` or Android
  `minSdk`. A CI toolchain change must not silently raise the minimum version.
- Verify the produced package architecture and minimum version, not only the input
  project configuration.
- Manifests may declare multiple `TargetDeviceFamily` entries. Validation checks that
  the required base or architecture-specific minimum is present without assuming a
  single node or rewriting the manifest.

## Permissions, caching, and artifacts

- Default to `contents: read`.
- Grant `contents: write` only to a separate release job running on an authorized
  tag and protected environment.
- Use dependency-aware Gradle and NuGet caching. Do not cache signing material.
- Name artifacts with project, architecture, configuration, and purpose, for example
  `maps-ARM-Release-unsigned`. Never upload PFX/JKS files or local secrets.
- Retain unsigned CI artifacts for a bounded period and release assets according to
  the repository's release policy.

## Acceptance

Creating YAML is not completion. A workflow is accepted only after a real run on the
target commit has been triggered and its jobs, logs, package checks, and artifacts
have been inspected. Business-code failures are reported to the project maintainer;
infrastructure failures are repaired in the governance change.

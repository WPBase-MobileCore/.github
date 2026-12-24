# Agent guide for {{REPOSITORY}}

Read this file and README.md before making changes. Repository-specific documentation
overrides generic examples, but security, licensing, compatibility, and production
safety requirements remain mandatory.

## Project structure

{{PROJECT_STRUCTURE_AND_CORE_ENTRY_POINTS}}

## Build and test

```text
{{DOCUMENTED_BUILD_COMMANDS}}
{{DOCUMENTED_TEST_COMMANDS}}
```

Required validation before completion:

{{PROJECT_ACCEPTANCE_CHECKS}}

## Technical constraints

- Supported platforms, architectures, and minimum OS: {{SUPPORTED_PLATFORMS}}
- Build and dependency constraints: {{BUILD_CONSTRAINTS}}
- API, SDK, package identity, and migration rules: {{API_SDK_RULES}}
- License and third-party notices: {{LICENSE_AND_NOTICES}}

## Do not

- Do not raise minimum OS or architecture requirements to make CI pass.
- Do not commit secrets, certificates, local configuration, build output, or user data.
- Do not overwrite concurrent work, force-push, or reset shared branches.
- Do not modify production, run migrations, rotate credentials, or submit store releases
  without the designated maintainer and an approved rollback plan.

## Commits and delivery

Use focused commits and the repository's established commit style. In the final
handoff, list changed files, checks actually run, Actions links, compatibility impact,
and any blocked or unrun validation.

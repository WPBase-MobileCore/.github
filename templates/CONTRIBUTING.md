# Contributing to {{REPOSITORY}}

Thanks for helping improve {{REPOSITORY}}. Before opening a pull request, read the
project README and AGENTS.md and check existing issues and pull requests.

## Development setup

{{DOCUMENTED_TOOLCHAIN_AND_SETUP}}

## Validation

Run the commands documented in the README and record which checks you ran. If a
check requires Windows, a physical device, a service account, or production access,
state that clearly instead of implying it passed.

## Pull requests

- Keep the change focused and explain the problem and solution.
- Include compatibility, licensing, and security impact where relevant.
- Update documentation and changelog when behavior or supported platforms change.
- Do not include secrets, local configuration, build output, or user data.
- Wait for required checks and resolve review comments before merging.

## Commit style

Use a short conventional prefix such as `docs:`, `ci:`, `build:`, `test:`, `fix:`,
`feat:`, or `chore:` unless the repository has an established alternative.

## Security

Report vulnerabilities privately using SECURITY.md. Do not open a public issue with
exploit details or credentials.

# MobileCore organization infrastructure

This repository is the public home for the WPBase-MobileCore organization profile,
shared engineering standards, templates, and reusable GitHub Actions workflows.

## Layout

| Path | Purpose |
| --- | --- |
| `profile/README.md` | Public organization profile shown on the GitHub organization page |
| `AGENTS.md` | Shared rules for human and automated contributors |
| `docs/` | CI, release, signing, security, ecosystem delivery, and repository governance standards |
| `templates/` | Opt-in repository foundation files; copy only after reviewing project facts and licensing |
| `.github/workflows/` | Reusable workflows and validation for this repository |

## Consuming a reusable workflow

Call a workflow from a repository's default branch and pin it to a reviewed commit
or release tag. A caller must declare the required permissions explicitly. Secrets
must stay in repository or environment secrets and must never be forwarded from an
untrusted pull request.

```yaml
jobs:
  uwp:
    uses: WPBase-MobileCore/.github/.github/workflows/uwp-ci.yml@main
    with:
      project: src/Example/Example.csproj
      expected-min-version: 10.0.10240.0
      architectures: '["ARM", "x86"]'
```

The workflows are intentionally composable. Projects with a proven specialized
build script should pass that script to the reusable workflow or retain a dedicated
workflow; do not replace a working build with a generic one merely for uniformity.

## Validation

Open a pull request to run the organization infrastructure checks. Workflow changes
must be validated against at least one real caller before they are considered ready
for general use.

See [ecosystem delivery](docs/ecosystem-delivery.md) for the native GitHub ledger,
evidence fields, review labels, and update process.

See [AGENTS.md](AGENTS.md) and the [engineering standards](docs/README.md).

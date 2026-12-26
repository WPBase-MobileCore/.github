# Contributing to MobileCore organization infrastructure

Read [README.md](README.md), [AGENTS.md](AGENTS.md), and the relevant standard in
[docs/](docs/README.md) before changing shared workflows or templates.

## Changes

- Use a dedicated branch and a focused pull request.
- Preserve existing project build scripts and compatibility constraints.
- Validate workflow syntax with actionlint and run `python scripts/validate.py`.
- Run `python scripts/validate_callers.py` to check known app callers against the
  reusable workflow input, secret, and immutable-reference contracts.
- Test a reusable workflow against at least one real caller before broad rollout.
- Never include credentials, private service configuration, user data, or signing
  material.

## Validation

```bash
python -m pip install PyYAML
python scripts/validate.py
python scripts/validate_callers.py
actionlint
```

Run actionlint with a configuration that declares any custom self-hosted runner
labels. A green organization validation run is required for workflow changes.

## Security

Report vulnerabilities privately through [SECURITY.md](SECURITY.md). Do not open a
public issue containing exploit details or credentials.

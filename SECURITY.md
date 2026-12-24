# Security policy

## Scope

This repository publishes organization infrastructure, reusable workflows,
templates, and documentation. It must not contain production credentials, signing
material, private service configuration, or user data.

## Reporting

Use [GitHub private vulnerability reporting](https://github.com/WPBase-MobileCore/.github/security/advisories/new).
Do not open a public issue with exploit details, tokens, certificates, or personal
data. Include the affected workflow or document, impact, and a minimal reproduction
using synthetic data.

## Workflow security

Use least-privilege permissions, protected environments for release writes, and
pinned reusable workflow references. Pull request jobs must not receive production
signing secrets. Report suspected secret exposure immediately so the credential can
be revoked or rotated; deleting a commit does not remove it from history.

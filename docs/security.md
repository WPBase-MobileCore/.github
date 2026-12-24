# Security baseline

## Private reporting

Every active repository should enable private vulnerability reporting or name a
private maintainer contact. Public issues and discussion threads are not appropriate
for credentials, exploit details, personal data, or unpublished vulnerabilities.

## Secret handling

- Scan Git history as well as the current tree. Deleting a secret in a later commit
  does not remove it from history; rotation is required when a real credential was
  exposed.
- Treat scanner findings as untriaged until reviewed. WebSocket sample nonces,
  sanitizer test strings, and file hashes are often false positives; client app keys
  and embedded app secrets still require a maintainer risk decision.
- Never commit `.env`, local service configuration, PFX/JKS files, tokens, database
  backups, or user data.
- Use least-privilege GitHub Actions permissions and protected environments for
  release credentials.

## Dependencies and changes

Review dependency sources and licenses. Run the project's vulnerability and package
checks where available. Do not upgrade a dependency solely to satisfy a generic
workflow if it changes minimum OS support or runtime behavior.

## Incident response

For a suspected exposed credential: stop distribution if necessary, notify the
maintainer privately, rotate or revoke the credential, inspect usage, remove the
value from the current tree, and coordinate any history rewrite. Do not force-push a
history rewrite onto shared development branches without an explicit recovery plan.

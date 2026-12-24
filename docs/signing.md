# Signing standard

## UWP

Production APPX signing requires the existing authorized PFX. If it has not been
provided, prepare the workflow and secret list but do not generate a substitute.

Required GitHub environment secrets:

| Secret | Purpose |
| --- | --- |
| `UWP_PFX_BASE64` | Base64 of the authorized PFX |
| `UWP_PFX_PASSWORD` | PFX password |

The protected environment should require maintainer approval and restrict deployment
branches and tags. The release workflow must:

1. build unsigned packages without access to production secrets;
2. write the PFX only to a temporary runner path immediately before signing;
3. verify certificate validity and Publisher against each main APPX manifest;
4. sign with SHA-256 and a trusted timestamp;
5. verify the resulting signature and package architecture/minimum version;
6. generate SHA-256 checksums;
7. delete the temporary PFX in an `always` cleanup step.

External pull requests must never receive production signing secrets. Unauthorized
branches must not execute formal signing or publication. Logs and artifacts must not
contain the PFX, password, or private key.

## Android

Release signing uses the existing authorized JKS and aliases through protected
environment secrets. Keep unsigned PR builds separate. Verify `versionName`,
`versionCode`, package identity, signature, and SHA-256 before publication. Delete
temporary keystores after use.

## Verification evidence

Record the signing identity, certificate validity dates, signature verification
result, artifact hashes, workflow run URL, and release URL. Do not record secret
values. Device installation and upgrade validation remain separate acceptance steps.

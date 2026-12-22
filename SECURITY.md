# Security Policy | سیاست امنیتی

## Supported versions

Security fixes are applied to the latest version available on the default branch. Older snapshots may not receive security updates.

## Reporting a vulnerability

Please do not publish exploitable vulnerabilities, credentials, API keys, or private data in a public issue.

Use GitHub's **Private vulnerability reporting** feature for this repository when it is available. If that option is unavailable, contact the repository maintainer privately through GitHub.

Include:
- A clear description of the issue and its potential impact
- Steps to reproduce, preferably with a minimal proof of concept
- Affected project path and relevant version or commit
- Any suggested mitigation

Please allow reasonable time for investigation and a fix before publicly disclosing the issue.

## Security hygiene

- Never commit secrets, tokens, passwords, or real user data.
- Keep dependencies and runtime versions reasonably up to date.
- Use environment variables for local secrets and provide only safe placeholders in `.env.example`.

# Security

## Credentials

This repository must never contain API keys, tokens, passwords, session data, private customer data, or completed prospect research.

Users must provide their own authorized service accounts and keep credentials outside the repository. Use protected environment variables or an authenticated connection supplied by the host application.

## Reporting a security concern

Do not paste a suspected credential or other sensitive value into a public issue. Use GitHub's private vulnerability-reporting feature when it is available. Otherwise, open a public issue that describes the affected file and risk without including the sensitive value.

If a real credential is ever committed, revoke and rotate it immediately. Removing it from the latest commit is not sufficient because it may remain in repository history.

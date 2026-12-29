# Contributing

Thank you for considering a contribution to RakuTools.

## Before You Start

1. Review existing project conventions and avoid unrelated changes.
2. For substantial changes, open an issue or discussion first.
3. Do not include credentials, API keys, private user data, or production configuration in commits.

## Pull Requests

A useful pull request should:
- Explain the problem and the proposed solution.
- Keep changes focused and reasonably small.
- Include reproduction or testing steps.
- Describe any security, privacy, or performance implications.
- Update relevant documentation when behavior changes.

## Code Quality

- Prefer clear, maintainable implementations over unnecessary dependencies.
- Validate and normalize untrusted input at the appropriate trust boundary.
- Enforce authorization on the server side; do not rely on client-side checks.
- Escape output according to its rendering context.
- Avoid logging secrets, authentication tokens, or personal data.

## Security Issues

Do not submit undisclosed vulnerabilities in public issues. Use the official reporting channel:

https://rakutools.web.id/report

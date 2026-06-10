# Security Policy

This repository contains agent instructions and helper scripts. Treat any repository-level agent skill as code that can influence agent behavior.

## Supported versions

Security fixes target the latest version on `main`.

## Reporting a vulnerability

Open a private security advisory on GitHub if available, or contact the maintainers through the repository issue tracker without posting secrets.

## Agent safety model

- Skills are guidance, not hard security boundaries.
- Do not trust skills from unreviewed repositories.
- Do not grant broad tool permissions without reviewing `SKILL.md`, scripts, hooks, and MCP configuration.
- Do not place credentials, API keys, session cookies, or private data in skill files, templates, examples, or reports.
- The audit script does not bypass authentication, CAPTCHA, rate limits, or bot protections.

## Sensitive website audits

For private sites, run audits in a controlled environment and redact:

- authentication tokens;
- cookies;
- customer data;
- internal URLs;
- server logs containing IP addresses or user identifiers;
- unpublished business information.

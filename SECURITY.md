# Security policy

Do not report credentials, tokens, personal MCP endpoints or private user data in public issues.

For a suspected vulnerability, contact the repository owner privately through GitHub rather than publishing exploit details.

Operators should:
- keep `.env` private and rotate exposed credentials;
- use least-privilege OAuth scopes;
- set `TOOL_ALLOWLIST` where practical;
- keep the server bound to localhost unless protected by authentication and TLS;
- review external write/delete actions before execution.

The current gateway does not provide multi-user authentication or tenant isolation. Do not deploy it as a public shared service yet.

# OpenToolbox

**A self-hostable, open-source toolbox that lets compatible AI apps use connected services through one MCP connection.**

OpenToolbox is an MCP gateway/proxy. It discovers the tools exposed by a user's Composio MCP connection and makes them available to MCP-compatible clients such as supported AI assistants and developer tools.

> OpenToolbox is software, not an app-account provider. Each operator supplies their own Composio MCP endpoint, connects their own apps, and controls which services/actions are enabled. No API keys or account credentials are included in this repository.

## What works in this release

- MCP server gateway using Streamable HTTP.
- Dynamic upstream tool discovery.
- Search connected-app tools by name or description.
- Execute a selected upstream tool by name.
- Optional exact-name tool allowlist.
- Local Docker and GitHub Codespaces development configuration.
- MIT-licensed public source code.

**Release status:** The source and launch configuration are published. A live upstream app connection and hosted multi-user service have not yet been verified. This release is intended for local/Codespaces self-hosting and developer testing, not as a public shared production endpoint.

## Architecture

`AI client -> OpenToolbox MCP server -> your Composio MCP endpoint -> your authorized app accounts`

OpenToolbox does not bypass app permissions or grant access by itself. The upstream provider and each app's OAuth scopes determine what can be done.

## Quick start: GitHub Codespaces

1. Open the repository: https://github.com/zaminreyaz265-creator/gemini-tool-hub
2. Choose **Code -> Codespaces -> Create codespace on main**.
3. Wait for the Python environment and dependencies to finish installing.
4. In the Codespaces terminal, run `cp .env.example .env`.
5. Add your personal MCP endpoint to `.env` as `COMPOSIO_MCP_URL`.
6. Run `python main.py`.
7. In the **Ports** tab, keep port 8000 **Private**. Connect an MCP-compatible client to the forwarded `/mcp` URL, following that client's official MCP setup guide.

Do not commit `.env`, publish the forwarded port, or paste your endpoint/token into public issues or chat. Codespaces is a development environment; it is not a permanent public hosting service.

## Quick start: local Python

Requirements: Python 3.11+ and your own Composio MCP endpoint.

```bash
git clone https://github.com/zaminreyaz265-creator/gemini-tool-hub.git
cd gemini-tool-hub
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
cp .env.example .env
```

Edit `.env` locally:

```env
COMPOSIO_MCP_URL=https://your-personal-provider-mcp-endpoint
COMPOSIO_MCP_AUTH_TOKEN=
TOOL_ALLOWLIST=
HOST=127.0.0.1
PORT=8000
```

The endpoint itself may contain a secret token. Keep the entire value private. Set `COMPOSIO_MCP_AUTH_TOKEN` only if your provider separately gives you a bearer token.

Start the server:

```bash
python main.py
```

The MCP endpoint is `http://127.0.0.1:8000/mcp` by default.

## Connect apps

1. Create your own account with an MCP integration provider such as Composio.
2. Create/enable its MCP server and copy your personal endpoint.
3. Authorize only the apps you want (for example GitHub, Gmail, Notion or YouTube).
4. Put the endpoint in your local `.env` file.
5. Restart OpenToolbox and call `list_available_tools` from your AI client.
6. Use `search_tools` to find an action, then `execute_tool` to run it.

The exact apps and actions available depend on the provider catalogue, account plan, region, OAuth scopes and app authorization. Provider usage may have limits or charges; OpenToolbox cannot make third-party services unlimited or free.

## Tool controls

`TOOL_ALLOWLIST` is an optional comma-separated list of exact upstream tool names. When set, only matching names can be executed. Leave it empty to allow all tools exposed by your upstream endpoint. Start with a small allowlist and grant minimum app permissions. Review external writes, messages, publishing and deletion actions before execution.

The gateway does not yet implement multi-user login, tenant isolation, per-user app connections, or a public authentication layer. Run it locally or in a private Codespace. **Do not expose port 8000 to the public internet or deploy this as a shared public service.**

## Docker

```bash
cp .env.example .env
# Edit .env, then:
docker compose up --build
```

Docker binds the host port to loopback only.

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

Contributions are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md).

## Roadmap

- [x] Dynamic upstream MCP tool discovery
- [x] Search and execute tools through one MCP endpoint
- [x] Environment-based secrets and optional allowlist
- [x] Docker and Codespaces setup
- [x] Basic CI workflow
- [ ] End-to-end test against a real authorized upstream MCP account
- [ ] Per-user authentication and isolated workspaces
- [ ] Web control panel for connected apps and permissions
- [ ] Native connectors beyond the upstream MCP provider
- [ ] Hosted public service with quotas, audit logs and abuse protections

## License

MIT. See [LICENSE](LICENSE).

## Disclaimer

OpenToolbox is an independent open-source project and is not affiliated with Google, OpenAI, Anthropic, Composio, GitHub, or the listed service providers. Provider names and trademarks belong to their respective owners.
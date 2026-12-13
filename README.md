# OpenToolbox

**A self-hostable, open-source toolbox that lets compatible AI apps use connected services through one MCP connection.**

OpenToolbox is an MCP gateway/proxy. It discovers the tools exposed by a user's Composio MCP connection and makes them available to MCP-compatible clients such as supported AI assistants and developer tools.

> OpenToolbox is software, not an app-account provider. Each operator supplies their own Composio MCP endpoint, connects their own apps, and controls which services/actions are enabled. No API keys or account credentials are included in this repository.

## What it does

- Exposes a single MCP server endpoint to compatible AI clients.
- Discovers upstream tools dynamically.
- Lets an AI search the tool catalogue before choosing an action.
- Executes a selected upstream tool and returns its result.
- Keeps provider credentials in environment variables, not source code.
- Supports a configurable tool-name allowlist.

Examples of possible connected services depend on the upstream provider's current catalogue and your authorizations: GitHub, Gmail, Google Drive, Google Calendar, YouTube, Notion, Slack, Discord, Linear, Jira, and more.

## Architecture

`AI client -> OpenToolbox MCP server -> your Composio MCP endpoint -> your authorized app accounts`

OpenToolbox does not bypass app permissions or grant access by itself. The upstream provider and each app's OAuth scopes determine what can be done.

## Quick start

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
COMPOSIO_MCP_URL=https://your-provider-mcp-endpoint
COMPOSIO_MCP_AUTH_TOKEN=
TOOL_ALLOWLIST=
HOST=127.0.0.1
PORT=8000
```

Put any endpoint token in `COMPOSIO_MCP_AUTH_TOKEN` only if your provider gives you one. Never commit `.env` or paste secrets into issues, screenshots, or chat.

Start the MCP server:

```bash
python main.py
```

The server uses Streamable HTTP at `http://127.0.0.1:8000/mcp` by default. Configure your MCP-compatible AI client to connect to that endpoint. Client setup formats differ; follow the client's official MCP configuration instructions.

## Connect apps

1. Create your own account with an MCP integration provider such as Composio.
2. Create/enable its MCP server and copy your personal endpoint.
3. Authorize only the apps you want to use (for example GitHub, Gmail, Notion or YouTube).
4. Put the endpoint in your local `.env` file.
5. Restart OpenToolbox and call `list_available_tools` from your AI client.
6. Use `search_tools` to find an action, then `execute_tool` to run it.

The exact apps and actions available depend on the provider catalogue, account plan, region, OAuth scopes and app authorization.

## Tool controls

`TOOL_ALLOWLIST` is an optional comma-separated list of exact upstream tool names. When set, only matching names can be executed. Leave it empty to allow all tools exposed by your upstream endpoint. For safer operation, start with a small allowlist and grant minimum app permissions. Review every action in the AI client before approving it. Avoid enabling broad write/delete permissions unless needed.

The gateway itself does not implement multi-user login, hosted tenant isolation, or a public authentication layer yet. Run it locally or behind an authenticated private network/reverse proxy. **Do not expose port 8000 to the public internet without adding authentication and TLS.**

## Docker

```bash
cp .env.example .env
# Edit .env, then:
docker compose up --build
```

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
- [x] Docker setup and basic tests
- [ ] Per-user authentication and isolated workspaces
- [ ] Web control panel for connected apps and permissions
- [ ] Native connectors beyond the upstream MCP provider
- [ ] Hosted public service with quotas, audit logs and abuse protections

## License

MIT. See [LICENSE](LICENSE).

## Disclaimer

OpenToolbox is an independent open-source project and is not affiliated with Google, OpenAI, Anthropic, Composio, GitHub, or the listed service providers. Provider names and trademarks belong to their respective owners.
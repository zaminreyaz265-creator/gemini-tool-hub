# Gemini Tool Hub

A starter local assistant that uses Google's Gemini model for reasoning and a Composio MCP server for connected-app tools. It is separate from the Gemini consumer app: tools run through this project, not inside gemini.google.com.

## Current status

- Private GitHub repository created.
- Starter Python bridge is being added.
- You must supply your own Gemini API key and a Composio MCP server URL. No credentials are stored in this repository.
- The bridge asks for confirmation before every external tool action.

## Requirements

- Python 3.10+
- A Gemini API key from Google AI Studio
- A Composio MCP endpoint configured in your Composio account
- Only connect services you trust; tool calls may send relevant prompt context to the connected service.

## Run locally

1. Clone this repository.
2. Create a virtual environment and install `requirements.txt`.
3. Copy `.env.example` to `.env` and fill in `GEMINI_API_KEY` and `COMPOSIO_MCP_URL`.
4. Run `python main.py`.
5. Type a request. Review each proposed tool call and enter `y` to approve or `n` to reject.

Never commit `.env`, API keys, OAuth tokens, or MCP URLs containing secrets.

## Important limitations

- This is a developer-side assistant, not an extension to the official Gemini Android app.
- Tool availability depends on what your Composio MCP endpoint exposes and which apps are connected.
- This is a starter, not a hosted always-on service. It runs on the computer where you start it.
- Use a private repository and keep credentials in environment variables.

## Next milestones

1. Verify the MCP endpoint and first read-only tool.
2. Add optional app allowlists and read-only mode.
3. Add a small web/voice interface only after the command-line bridge works.

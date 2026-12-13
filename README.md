# Gemini Tool Hub

A starter local assistant that uses Google's Gemini model for reasoning and Composio's MCP service for connected-app tools. It is separate from the Gemini consumer app: tools run through this project, not inside gemini.google.com.

## Current status

- Private GitHub repository created.
- Python bridge discovers tools exposed by the MCP endpoint at startup.
- The bridge asks for confirmation before every external tool action.
- You must supply your own Gemini API key. No credentials are stored in this repository.

## Requirements

- Python 3.10+
- A Gemini API key from Google AI Studio
- A Composio account and connected apps

## Run locally

1. Clone this repository.
2. Create a virtual environment and install `requirements.txt`.
3. Copy `.env.example` to `.env` and add your Gemini API key. The documented Composio Connect endpoint is already filled in.
4. Run `python main.py`.
5. Follow any Composio authorization prompts, then type a request. Review each proposed tool call and enter `y` to approve or `n` to reject.

Never commit `.env`, API keys, OAuth tokens, or MCP URLs containing private credentials. Do not paste secrets into chat.

## How it works

1. Gemini interprets your request.
2. The bridge exposes Composio MCP tools to Gemini as function declarations.
3. Gemini proposes a tool call.
4. The program displays the action and arguments and waits for your approval.
5. Only after approval does it call the MCP tool and return the result to Gemini.

## Important limitations

- This is a developer-side assistant, not an extension to the official Gemini Android app.
- Tool availability depends on the apps connected in Composio and the tools exposed by its MCP service.
- This is a local command-line starter, not a hosted always-on service. It runs on the computer where you start it.
- Gemini API usage and third-party services may have quotas, limits, or costs. Check current account limits before using them.

## Next milestones

1. Verify MCP authentication and a read-only tool.
2. Add app allowlists and a read-only mode.
3. Add a simple web/voice interface after the bridge works reliably.

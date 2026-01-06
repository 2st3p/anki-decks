# Anki MCP Server Evaluation

Source: https://github.com/ankimcp/anki-mcp-server

Summary
- High utility for Anki automation: note creation/editing, deck management, media uploads, and review actions exposed via MCP.
- Best suited for local STDIO mode; HTTP/ngrok mode adds security risk without built-in auth.
- Beta project; APIs and behavior may change.

Strengths
- Tool coverage for add/update/find notes, deck creation, media handling, and review flows.
- Works with AnkiConnect (standard Anki automation surface).
- Supports both local (STDIO) and remote (HTTP) MCP clients.

Risks / Limitations
- Beta status implies possible breaking changes.
- HTTP mode has no built-in auth; ngrok URL exposure is sensitive.
- Note updates fail if the note is open in Anki browser; must close first.
- AGPL license obligations apply if run as a service for others.

Fit for our workflow
- Good fit for automating deck creation and iterative editing from scripts or MCP clients.
- Use local mode for safety; reserve HTTP/ngrok only when needed and private.

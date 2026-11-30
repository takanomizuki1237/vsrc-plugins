# Security policy

## What this repository can do

- `bin/vsrc-mcp` (macOS/Linux) only `exec`s an already-installed VSRC server
  from `$VSRC_MCP`, `~/.local/bin`, `/usr/local/bin` or `/opt/homebrew/bin`.
  It downloads nothing, writes nothing and contains no network code.
- The manifests only declare that local MCP server and one skill. There are no
  hooks, no remote MCP endpoints and no binaries in this repository.

## What VSRC itself does

- Runs locally as an MCP server over stdio. It exposes screenshot, mouse,
  keyboard and microphone tools to the AI client that started it.
- Contacts `https://vsrc.pages.dev` only to check and renew the license
  (machine-bound, Ed25519-signed) and to check for signed updates.
- Screen images, keystrokes and recordings are never uploaded by VSRC.

## Reporting a vulnerability

Please open a private security advisory on this repository
(Security → Report a vulnerability). Do not file public issues for security
problems. We aim to respond within 7 days.

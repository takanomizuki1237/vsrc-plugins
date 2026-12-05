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
- For **local stdio use**, contacts `https://vsrc.pages.dev` to check or
  renew the machine-bound, Ed25519-signed license and to check for signed
  updates. Screenshots and local input travel to the AI client over stdio,
  not through the VSRC cloud remote-control relay. The AI provider may still
  receive content the user chooses to share with that AI.
- **VSRC Manage (remote MCP) is a separate cloud-relayed mode.** Authorized
  screen/window captures and remote input requests pass through VSRC's
  Cloudflare service to the connected AI client. A captured image may be
  available through a single-use, expiring URL. Handle that URL as sensitive.
  Review the [Privacy Policy](https://vsrc.pages.dev/legal/privacy.html)
  and remote access permissions before enabling cloud control.

## Reporting a vulnerability

Please open a private security advisory on this repository
(Security → Report a vulnerability). Do not file public issues for security
problems. We aim to respond within 7 days.

# Changelog

## 1.0.0 — 2026-11-30

- Official name (Vision Sound Remote Connector) in all manifests; README notes tested VSRC versions and VSRC+.


- First release: Agent Plugins v1 package (ChatGPT/Codex, Hermes), Claude Code
  plugin and marketplace, Gemini CLI extension, Grok Build plugin, OpenCode
  config snippet, VSRC safety skill and macOS/Linux launcher.

## 1.1.0
- Document window listing and per-app window capture (local_windows, window: targets) and the allowed/denied app rules. No code changes; VSRC itself provides the tools.
## 1.1.1 — 2026-12-05
- Fix portable MCP startup on Windows by resolving the installer-provided `vsrc-mcp` through the platform executable search instead of invoking the bundled POSIX launcher directly.
## 1.1.2 — 2026-12-05
- Claude 側の表示名と説明を ChatGPT と同じ内容にそろえた（VSRC | Vision Sound Remote Connector）。動作の変更はなし。

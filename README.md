# VSRC plugins for AI assistants

**VSRC — Vision Sound Remote Connector**

Let your AI assistant see and operate **your own computer screen** with
[VSRC](https://vsrc.pages.dev): screenshots, mouse, keyboard and microphone.

This repository contains **only plugin manifests, a skill and a small launcher
script — no VSRC program code.** The plugins start the copy of VSRC that the
official, signature-verified installer placed on your computer. VSRC requires a
paid license and device activation; without them it does not run.

| Client | How to install |
|---|---|
| Claude Code | `/plugin marketplace add takanomizuki1237/vsrc-plugins` then `/plugin install vsrc@vsrc` |
| Claude Desktop | The VSRC installer registers it automatically |
| ChatGPT desktop / Codex | `codex plugin marketplace add takanomizuki1237/vsrc-plugins`, restart ChatGPT, then Plugins → vsrc → Install |
| Gemini CLI | `gemini extensions install https://github.com/takanomizuki1237/vsrc-plugins` |
| Grok Build | `grok plugin install vsrc` (after catalog listing) or install from this repository |
| Hermes Agent | `hermes plugins install takanomizuki1237/vsrc-plugins --enable` |
| OpenCode | Add the snippet in [`opencode/opencode.json`](opencode/opencode.json) to your `opencode.json` |

## Step 1 — install VSRC itself

1. Subscribe and sign in at <https://vsrc.pages.dev/account> (Google or GitHub, plus a passkey).
2. Install:
   - **macOS**: download from <https://vsrc.pages.dev>
   - **Windows**: `powershell -ExecutionPolicy Bypass -c "irm https://vsrc.pages.dev/install.ps1 | iex"`
   - **Linux (X11)**: `curl -fsSL https://vsrc.pages.dev/install-linux.sh | bash`
3. Run `vsrc-activate` once and approve the code shown at <https://vsrc.pages.dev/device>.

The installer verifies the release signature (Ed25519 public key
`5A+OBc+SRwmhEdDwrFafkU6ditZ3raM3ouDTZGo4/M4=`) and the file hash before
installing, and keeps VSRC up to date automatically.

## Step 2 — add the plugin to your AI client

See the table above. On Windows the VSRC installer already registers VSRC with
Claude, Codex, Gemini CLI and Cursor, so the plugin is optional there.

## Tested versions

VSRC for macOS 1.3.6, Windows 1.4.3 and Linux 1.4.3. The macOS build has been
verified on real machines; Windows and Linux builds are tested in CI-like
environments and are still awaiting verification on physical PCs.

## VSRC+ for organizations

With a VSRC+ plan (1 seat = 5 devices), an administrator can allow or block
specific apps for all devices from <https://vsrc.pages.dev/account>. Devices
receive the signed policy within a minute and refuse actions on blocked apps.

## Safety

- **Local stdio plugin:** VSRC runs on your computer; this MCP connection does
  not route screenshots through the VSRC cloud relay. **VSRC Manage (remote
  MCP) is different:** after remote access is authorized, screen/window
  images and remote input requests pass through VSRC's Cloudflare service to
  the connected AI client. Images may also be provided using a one-use,
  expiring link. Treat captures and their links as sensitive; never share
  them or type passwords/codes through remote control. See the
  [Privacy Policy](https://vsrc.pages.dev/legal/privacy.html) for details.
- The included skill tells the assistant to ask before sending, deleting,
  paying or changing settings, and never to type passwords or codes.
- **Risk disclosure:** an assistant with VSRC can click and type on your
  computer like you can. Only enable it in AI clients you trust, and watch the
  first runs. Revoke a device any time at <https://vsrc.pages.dev/account>.
- Report security issues privately: see [SECURITY.md](SECURITY.md).

## Legal

[Terms](https://vsrc.pages.dev/legal/terms.html) ·
[Privacy](https://vsrc.pages.dev/legal/privacy.html) ·
[Refunds](https://vsrc.pages.dev/legal/refund.html) ·
[特定商取引法に基づく表記](https://vsrc.pages.dev/legal/tokushoho.html)

The files in this repository are MIT-licensed. VSRC itself is proprietary
software sold under the terms above.

---

## 日本語

AI アシスタントに **自分のPCの画面** を見せて操作させるための、VSRC 用プラグインです。
このリポジトリには **VSRC 本体のコードは含まれていません**（設定ファイル・スキル・起動用の
小さなスクリプトのみ）。本体は https://vsrc.pages.dev の署名付き公式インストーラーで導入し、
`vsrc-activate` で端末認証してから使います。ライセンスがないと動きません。

- **ローカルstdio接続**では、VSRCは利用者のPCで動作し、このMCP接続自体は画面をVSRCのクラウド中継へ送信しません。一方、**VSRC Manage（クラウド遠隔操作）**では、許可された画面・ウィンドウ画像と遠隔入力要求がVSRCのCloudflareサービスを経由して接続先AIへ渡されます。画像には1回限り・期限付きのリンクが発行される場合があります。画像やリンクを第三者へ共有せず、遠隔操作でパスワードや認証コードを入力しないでください。取り扱いは[プライバシーポリシー](https://vsrc.pages.dev/legal/privacy.html)を参照してください。
- 同梱スキルは、送信・削除・支払い・設定変更の前に必ず確認し、パスワード等は入力しないよう AI に指示します。
- AI がPCを操作できるようになるため、信頼できる AI クライアントでのみ有効にしてください。
  端末はいつでも https://vsrc.pages.dev/account から無効化できます。

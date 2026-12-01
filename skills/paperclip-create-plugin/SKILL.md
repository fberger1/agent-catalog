---
name: paperclip-create-plugin
description: >
  Create, scaffold, and iterate on external Paperclip plugins using the
  CLI-first workflow (paperclipai plugin init, local install, rebuild loop).
  Use when building a new Paperclip plugin, adding connector/UI/automation
  extensions, or debugging local plugin installation. Do not use for agent
  adapters (see create-agent-adapter) or agent heartbeat contracts (see
  paperclip-agent-contract).
license: MIT
compatibility: Requires Node.js, pnpm, and the paperclipai CLI for scaffolding and local plugin installs.
metadata:
  version: "0.2.0"
  tags: "paperclip, plugins, extensions"
---

# Create a Paperclip Plugin

Build external Paperclip plugins using the CLI-first workflow. The full upstream procedure is kept verbatim in `references/upstream-paperclip-create-plugin.md` (provenance in `references/SOURCES.json`).

## Core Workflow

1. **Build outside Paperclip core** — scaffold plugins in their own external directory (never inside Paperclip's `packages/plugins/` unless explicitly building a bundled core example).
2. **Scaffold with the CLI:**
   ```bash
   paperclipai plugin init @scope/my-plugin --output <parent-dir>
   ```
   Optional flags: `--template <default|connector|workspace|environment>`, `--category <connector|workspace|automation|ui|environment>`, `--display-name`, `--description`, `--author`, `--sdk-path`.
3. **Iterate locally:**
   ```bash
   pnpm install
   pnpm dev
   paperclipai plugin install <absolute-path-to-plugin>
   ```
4. **Read `references/upstream-paperclip-create-plugin.md`** for runtime capability assumptions, SDK snapshot options, manifest conventions, and troubleshooting steps before modifying plugin build or registration code.

---
name: create-agent-adapter
description: >
  Create or modify Paperclip agent adapters across server, UI, and CLI
  registries (AdapterExecutionContext, AdapterExecutionResult, session codecs,
  stdout transcript parsers). Use when integrating a new CLI agent, API agent,
  or custom runtime adapter into Paperclip. Do not use for Paperclip plugins
  (see paperclip-create-plugin) or company packaging (see company-creator).
metadata:
  version: "0.2.0"
  tags:
    - paperclip
    - adapters
    - runtime
---

# Create a Paperclip Agent Adapter

Build or modify a Paperclip agent adapter package across its three consumers (server, UI, and CLI). The complete upstream guide—including TypeScript interfaces, registry wiring, session codecs, and testing checklists—is kept verbatim in `references/upstream-create-agent-adapter.md` (provenance in `references/SOURCES.json`).

## Core Architecture

Every adapter package under `packages/adapters/<name>/` exports three surfaces:

| Registry | Consumer | Responsibility |
|---|---|---|
| `ServerAdapterModule` | `server/src/adapters/registry.ts` | `execute(ctx)` runtime invocation, `sessionCodec`, stdout/result parsing, usage/cost extraction |
| `UIAdapterModule` | `ui/src/adapters/registry.ts` | `parseStdoutLine` transcript rendering and `buildConfig` agent creation form mapping |
| `CLIAdapterModule` | `cli/src/adapters/registry.ts` | `formatStdoutEvent` terminal output for `paperclipai run --watch` |

## Rules

1. Read `references/upstream-create-agent-adapter.md` before implementing `execute`, session persistence (`sessionParams` over legacy `sessionId`), or error/timeout reporting.
2. Pair with `paperclip-agent-contract` when the adapter drives an external agent or custom process so wake, checkout, and cost-reporting semantics stay compliant.
3. Run the adapter's unit tests and Paperclip's environment/conformance checks before finishing.

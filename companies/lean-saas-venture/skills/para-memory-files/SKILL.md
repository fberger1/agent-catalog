---
name: para-memory-files
description: >
  Use a file-based PARA memory system to store, retrieve, and organize durable
  knowledge across agent sessions. Use when saving durable facts, daily notes,
  entity records, weekly synthesis, tacit user preferences, or recalling prior
  context across sessions. Do not use for repository documentation (see
  doc-maintenance) or multi-step implementation plans (see plan-and-archive).
metadata:
  version: "0.2.0"
  tags:
    - common
    - memory
    - para
---

# PARA Memory Files

Persistent, file-based memory organized by Tiago Forte's PARA method so durable knowledge survives session restarts. Adapted from Paperclip's `para-memory-files` skill (MIT, verbatim copy and YAML schema in `references/` with `SOURCES.json`).

All paths below are relative to the agent's memory root (`$AGENT_HOME`, or the memory folder declared in the project's `AGENTS.md`).

## Three Memory Layers

### 1. Knowledge Graph (`$AGENT_HOME/life/` — PARA)

Entity-based storage with two files per entity (`summary.md` for quick context loaded first, `items.yaml` for atomic facts loaded on demand):

```text
$AGENT_HOME/life/
├── projects/          # Active work with clear goals/deadlines
│   └── <name>/
│       ├── summary.md
│       └── items.yaml
├── areas/             # Ongoing responsibilities, no end date
│   ├── people/<name>/
│   └── companies/<name>/
├── resources/         # Reference material, topics of interest
│   └── <topic>/
├── archives/          # Inactive items moved from the other three
└── index.md
```

Rules:
- Save durable facts immediately to `items.yaml` (see `references/schemas.md` for the atomic fact YAML schema and decay rules).
- Periodically refresh `summary.md` from active facts.
- Never delete facts — mark them `status: superseded` with `superseded_by`.
- Create an entity folder when a person, company, or project is mentioned 3+ times, has a direct relationship to the user, or is a major ongoing effort; otherwise log it in daily notes.
- Move completed projects or inactive entities to `archives/`.

### 2. Daily Notes (`$AGENT_HOME/memory/YYYY-MM-DD.md`)

Chronological timeline of events and session work. Write continuously during sessions and promote durable facts into Layer 1 during periodic review.

### 3. Tacit Knowledge (`$AGENT_HOME/MEMORY.md`)

Operating patterns, user preferences, and lessons learned — facts about *how the user works*, not general world facts.

## Core Discipline

- **No mental notes:** context does not survive restarts; write durable facts to disk immediately.
- **Recall:** if `qmd` is available in your environment, prefer `qmd query` / `qmd search` over plain `grep`; otherwise search `summary.md` and `MEMORY.md` first before drilling into `items.yaml` and daily notes.
- **Never store secrets, tokens, or credentials** in memory files.

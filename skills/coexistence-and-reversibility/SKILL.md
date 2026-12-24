---
name: coexistence-and-reversibility
description: >
  Analyse how a new collaboration platform can live next to an existing one, and how to leave it again: identity, mail and calendar, files, permissions, information protection, export, backup and exit. Use for coexistence, partial replacement, portability or exit questions. Do not use for a detailed migration plan or a target architecture.
license: MIT
metadata:
  version: "0.1.0"
  tags: "consulting, interoperability, exit"
---

# Coexistence and Reversibility

## Models

Complement (adds one capability), structured coexistence (uses or data are divided), targeted replacement (one capability is swapped), and self-hosted versus external service. Describe each with: who uses what, where the data lives, what connects them, what breaks first.

## Questions

| Area | Ask |
|---|---|
| Identity | Which system is the source of accounts? Federation protocol, multi-factor, groups, leaver process |
| Mail and calendar | Shared address space, free/busy, delegation, shared mailboxes, resource booking |
| Files | Links between systems, co-editing, version history, external sharing |
| Permissions | Which rights models exist, and what is lost when mapping them |
| Information protection | Do classification labels survive? Who can open encrypted files? Where does data loss prevention look? |
| Logs | What is recorded, where, for how long, who can read it |
| Export | Formats, metadata, rights, history, volume, tools, tested or only documented |
| Resilience | Backup, restore test, recovery time and data loss targets, dependencies |
| Exit | What stays behind, how long it takes, who can do it, contract terms |

## Rules

1. "Can be exported" needs three answers: which format, with which metadata, and whether someone has imported it elsewhere.
2. Encrypted or labelled files are the usual hard limit. Check them first.
3. Name the function that is lost, not only the one that works.
4. Put dependencies in order: what must exist before what.
5. Turn each unknown into a question for a workshop or a possible proof of concept.

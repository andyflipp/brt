# WORKLOG

This file records durable development changes for `brt`.

Use it for concise implementation, migration, deployment, and verification notes that every agent must see before continuing work.

## 2026-05-09 - AGENT-RAILS-0001 unified development stream

- Added shared agent development rails for `brt`.
- Repository type: `legacy`.
- Fixed workflow: Issue/Kanban -> Change ID -> branch -> code/migration/tests -> PR -> deploy -> WORKLOG/ADR.
- Prime rule: if a change cannot be restored from Git, it is not done.

# Change Control

## Purpose

This document keeps `brt` aligned with the shared Graph OS development stream across Codex, Hermes, OpenClaw, Claude, OpenCode, and human contributors.

## Canonical Flow

```text
idea / bug / request
-> GitHub Issue or Kanban task
-> Change ID
-> plan or ADR when needed
-> branch
-> code + migration/fixtures + tests
-> commit
-> PR
-> review
-> deploy
-> WORKLOG / Obsidian decision log
```

## Change ID

Every non-trivial change gets a stable Change ID.

Examples:

- `GOS-0001` for Graph OS platform/core work.
- `FRAPPE-0001` for Frappe implementation work.
- `SYNC-0001` for sync/tooling work.
- `CLIENT-ACME-0001` for client downstream work.

Use the Change ID in the branch name, issue, commit, PR body, and `WORKLOG.md`.

## Runtime Changes

Runtime-only changes are not durable implementation.

Examples:

- Frappe Desk/Builder edits;
- direct database updates;
- server edits outside this repo;
- manual workflow changes;
- agent memory edits.

Backport them to Git as code, migration, fixture, script, export, runbook, or ADR.

## ADR Requirement

Create an ADR for changes affecting architecture, data model, domain vocabulary, security, agent runtime boundaries, client delivery, or integration contracts.

Use `docs/decisions/ADR-0000-template.md`.

## Done Definition

A change is complete only when:

- implementation exists in Git;
- verification is recorded;
- `WORKLOG.md` is updated;
- migration/deploy notes exist if runtime state changes;
- PR or branch link is available when working with GitHub.

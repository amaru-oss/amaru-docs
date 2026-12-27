---
title: Store and recovery
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Durability
disposition: adapt
current_owner: Amaru Light, db module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env AMARU_STATE_DIR", "setting DaemonSettings.state_dir"]
issues: ["amaru-light#326", "amaru-light#435"]
---

# Store and recovery

## What it does

Saves every change before its effect, so that a restart goes on where it stopped.

## Evidence

- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `Store`, `together`, `save_with`
- [`src/db/migrate.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/migrate.rs): `migrate`, `MIGRATIONS`
- [`src/live.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/live.rs): `Live`

## Current behavior

SQLite with a list of migrations counted by `PRAGMA user_version`. Some migrations cannot be undone. Side effects are repeatable. There is one process per database.

## Rationale

The rule stays; the schema does not.

## Dependencies

All other capabilities.

## Migration impact

New schema with SQLx (ADR-0106, ADR-0120), Leases and an outbox. An importer reads a copy of a Light database and moves settings, workflows, roles, resources and history. It does not move unfinished runs: Light finishes or cancels them first.

## Regression plan

Port `picks_up_where_it_stopped_after_a_crash_during_checks` and `opens_one_pull_request_when_github_loses_the_answer`. Import a database made by Light at the pinned commit and compare counts.

## Acceptance gate

R2 restart suite passes. The importer is repeatable and leaves the source file unchanged.

## Progress

- The database of Runtime and its migrations are built, on SQLite and PostgreSQL ([amaru-light#692](https://github.com/amaru-oss/amaru-light/pull/692), [CI run](https://github.com/amaru-oss/amaru-light/actions/runs/52155404671)). See [Architecture of amaru-runtime](../08%20Engineering/amaru-runtime/architecture.md#database).
- There are no Executions to restart and no importer, so the gate is not passed.

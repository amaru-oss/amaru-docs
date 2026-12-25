---
title: Upgrade code for older Light data
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Durability
disposition: remove
current_owner: Amaru Light, lifecycle/graph and db modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: []
issues: []
---

# Upgrade code for older Light data

## What it does

Repairs records that older Light versions left behind.

## Evidence

- [`src/lifecycle/graph/older.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/older.rs): `give_runs`
- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `settle_kinds`
- [`src/ticket.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/ticket.rs): `awaiting_mode`

## Current behavior

At start the daemon gives old tickets a run and old rows a kind.

## Rationale

The target starts with a new schema, so there is nothing to repair.

## Dependencies

Store.

## Migration impact

The importer accepts only a database that the last Light release has opened, so Light has already done the repairs. Going from an older Light takes two steps.

## Regression plan

Import a database at an older `user_version` and expect a refusal that names the release to run first.

## Acceptance gate

The importer refuses old databases with that message.

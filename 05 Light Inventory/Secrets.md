---
title: Secrets
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Safety
disposition: replace
current_owner: Amaru Light, configure and db/config modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route DELETE /api/secrets/{name}", "route GET /api/secrets", "route PUT /api/secrets/{name}", "table secrets"]
issues: ["amaru-light#293"]
---

# Secrets

## What it does

Keeps tokens and keys that agents, checks and servers need.

## Evidence

- [`src/configure.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/configure.rs): `set_secret`, `delete_secret`, `check_secret_name`
- [`src/db/config.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/config.rs)
- [`support/src/process.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/support/src/process.rs): `share_env`

## Current behavior

Stored as plain text in SQLite and given to every child process as environment variables. The API never returns a value.

## Rationale

The write-only API stays. Giving every process every secret does not.

## Dependencies

Store, process execution.

## Migration impact

Encrypted at rest with a key outside the database. Each Assignment gets only the secrets it names, for the time of its Lease. The importer reads the values once from the local file and never prints them.

## Regression plan

Start a workload with one secret and look for all others in its environment, files and process list.

## Acceptance gate

LK-16 passes, and a copy of the database alone reveals no secret.

## Progress

- Runtime stores secrets encrypted, with the key in a file outside the database ([amaru-light#522](https://github.com/amaru-oss/amaru-light/issues/522)). See [Architecture of amaru-runtime](../08%20Engineering/amaru-runtime/architecture.md#secrets).
- The operator can list, set and delete secrets through the API ([amaru-light#522](https://github.com/amaru-oss/amaru-light/issues/522)).
- No workload gets a secret yet and there is no importer, so the gate is not passed.

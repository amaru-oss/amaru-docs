---
title: First setup and diagnostics
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Operations
disposition: preserve
current_owner: Amaru Light, setup and diagnostics modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru doctor", "route GET /api/setup", "route GET /api/setup/checks", "route GET /api/setup/repo", "route POST /api/setup/complete"]
issues: []
---

# First setup and diagnostics

## What it does

Leads a new user to a working installation and explains what is missing.

## Evidence

- [`src/diagnostics.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/diagnostics.rs): `run`, `Check`, `ready`
- [`src/web/setup.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/setup.rs)
- [`web/src/features/setup/setup-page.tsx`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/web/src/features/setup/setup-page.tsx)

## Current behavior

Checks tools, GitHub access, a signed-in agent, a project and the guard. `amaru doctor` prints the same checks.

## Rationale

A short way to the first pull request decides whether people stay.

## Dependencies

All settings.

## Migration impact

Adds checks for the container engine, rootless mode, the workload image and disk space.

## Regression plan

Run the checks on a machine without each part in turn.

## Acceptance gate

Each missing part gives one clear line and a non-zero exit.

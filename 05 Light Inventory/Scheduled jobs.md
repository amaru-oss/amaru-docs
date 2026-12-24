---
title: Scheduled jobs
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Scheduling
disposition: adapt
current_owner: Amaru Light, cron module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route DELETE /api/cron/{id}", "route GET /api/cron", "route GET /api/cron/{id}", "route GET /api/cron/{id}/logs", "route POST /api/cron", "route POST /api/cron/{id}/run", "route PUT /api/cron/{id}", "table cron_jobs", "table cron_logs"]
issues: ["amaru-light#288"]
---

# Scheduled jobs

## What it does

Runs a shell command or an agent session at set times.

## Evidence

- [`src/cron.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/cron.rs): `run`, `run_job_now`, `next_run`
- [`src/db/cron.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/cron.rs)
- [`src/web/cron.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/cron.rs)

## Current behavior

Cron expressions, checked every minute in the process. Output is kept for 7 days. A time that passes while the daemon is down is not made up. Jobs run one after another inside the check, so a long job also makes it miss minutes. The API also takes the type `workflow`, which can never run.

## Rationale

Useful for maintenance. The missed minutes and the third type are defects, not behavior to keep.

## Dependencies

Store, process execution.

## Migration impact

A schedule starts a workflow Execution. Shell and agent jobs become workflows with one step. The importer converts them and reports `workflow` jobs as not converted.

## Regression plan

Test time zones, daylight saving, a missed time and an overlap.

## Acceptance gate

One due time gives at most one Execution, also across a restart.

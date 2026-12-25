---
title: Run agents and commands
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Execution
disposition: replace
current_owner: Amaru Light, support/process module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["setting ProjectSettings.idle_timeout", "setting ProjectSettings.step_timeout"]
issues: ["amaru-light#270", "amaru-light#310", "amaru-light#322", "amaru-light#324", "amaru-light#331"]
---

# Run agents and commands

## What it does

Starts processes, streams their output, and stops the whole group on time limit or cancel.

## Evidence

- [`support/src/process.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/support/src/process.rs): `run_watched`, `kill_group`, `child_env`, `share_env`
- [`src/init.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/init.rs): `supervise`
- [`src/agent/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/mod.rs): `Workplace`

## Current behavior

Agents, checks and cron commands are children of the daemon and run as its user. They see the daemon's environment, with every secret set on the page. Limits are a total time and an idle time.

## Rationale

Timeouts, idle detection and group stop stay. Running as the daemon's user does not.

## Dependencies

All execution.

## Migration impact

A container per Assignment, Podman first (ADR-0057, ADR-0109). Native execution only for an approved Capability and never as a fallback. This is the largest change for users: the machine needs a container engine.

## Regression plan

Run the same scenarios with the container executor. Add: engine missing, image missing, out of memory, orphaned containers after a crash, no engine socket inside.

## Acceptance gate

Conformance cases LK-12 to LK-16 pass. With no engine Runtime refuses work and says why.

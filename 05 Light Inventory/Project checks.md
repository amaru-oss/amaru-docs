---
title: Project checks
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Verification
disposition: preserve
current_owner: Amaru Light, checks module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru skip-checks", "prompt fix_checks", "prompt second_opinion", "route POST /api/tickets/{id}/skip-checks", "setting CheckSettings.name", "setting CheckSettings.remote", "setting CheckSettings.run", "setting CheckSettings.timeout", "setting ProjectSettings.checks", "setting ProjectSettings.max_fix_rounds", "state Checking", "table check_skips"]
issues: ["amaru-light#274", "amaru-light#309", "amaru-light#352", "amaru-light#448"]
---

# Project checks

## What it does

Runs the project's own commands and sends failures back to the agent.

## Evidence

- [`src/checks.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/checks.rs): `run`, `run_one`, `Failure`, `Progress`
- [`src/lifecycle/steps.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/steps.rs): `check`, `forget_check_failure`
- [`src/lifecycle/opinion.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/opinion.rs): `second_opinion`
- [`src/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings.rs): `CheckSettings`

## Current behavior

Commands run with `sh -c` and a timeout. A failed local check runs once more before it costs a fix round. Results are kept per commit. After the last round another agent gets one try. A person can skip the next checks.

## Rationale

Verification by real commands is what makes unattended work acceptable.

## Dependencies

Workspaces, worker slots, process execution.

## Migration impact

Checks run as their own Steps in a container, with the project's image. Results bind to a commit SHA. Dependency caches need a decision, because containers start empty.

## Regression plan

Port `fixes_a_failing_check_in_the_same_session`, `picks_up_where_it_stopped_after_a_crash_during_checks` and `skipping_the_checks_resumes_a_blocked_workflow_ticket`.

## Acceptance gate

A check that passed for a commit does not run again for it, and no change is pushed unchecked unless a person skipped the checks.

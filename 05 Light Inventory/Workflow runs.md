---
title: Workflow runs
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Workflows
disposition: adapt
current_owner: Amaru Light, lifecycle/graph module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route GET /api/runs", "route GET /api/runs/{id}", "route GET /api/runs/{id}/steps/{step}", "route GET /api/tickets/{id}/runs", "route POST /api/runs", "route POST /api/runs/{id}/cancel", "route POST /api/runs/{id}/steps/{step}/retry", "route POST /api/tickets/{id}/runs", "table step_runs", "table workflow_runs"]
issues: ["amaru-light#301", "amaru-light#410"]
---

# Workflow runs

## What it does

Runs the published version a ticket started with, step by step, and survives a restart.

## Evidence

- [`src/lifecycle/graph.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph.rs): `run_graph`, `drive_graph`
- [`src/workflow/plan.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/plan.rs): `advance`, `eligible`
- [`src/workflow/entry.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/entry.rs): `can_start_at`
- [`src/lifecycle/graph/entry.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/entry.rs): `run_again`, `stopped_in`

## Current behavior

The planner is pure and each transition is one transaction. Parallel branches run one at a time. A retried ticket starts at the step that matches where it stopped, unless an approval or a needed output lies before it.

## Rationale

The pure planner is the best base for the target state machine.

## Dependencies

Store, workflow definitions, agent turns.

## Migration impact

A run becomes an Execution, a step run a StepExecution with attempts, Assignments and Leases (ADR-0042). Real parallel branches become possible.

## Regression plan

Port the planner's unit tests. Port `picks_up_where_it_stopped_after_a_crash_during_checks`. Add a kill at every transaction boundary.

## Acceptance gate

The restart suite of R2 passes on SQLite, and on PostgreSQL where that is offered.

---
title: Ticket record and operator actions
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Ticket lifecycle
disposition: adapt
current_owner: Amaru Light, ticket and actions modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru cancel", "cli amaru status", "cli amaru unblock", "route GET /api/tickets/counts", "route GET /api/tickets/{id}", "route POST /api/tickets/{id}/cancel", "route POST /api/tickets/{id}/retry", "route POST /api/tickets/{id}/unblock", "state Blocked", "state Cancelled", "state Done", "state Preparing", "state Waiting", "table tickets"]
issues: ["amaru-light#351", "amaru-light#368", "amaru-light#393", "amaru-light#452", "amaru-light#501"]
---

# Ticket record and operator actions

## What it does

Keeps what is known about one piece of work and lets a person unblock, retry or cancel it.

## Evidence

- [`src/ticket.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/ticket.rs): `State`, `Ticket`, `TicketData`, `Kind`
- [`src/actions.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/actions.rs): `cancel`, `retry`, `resume`
- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `save`, `save_with`, `Conflict`
- [`src/lifecycle/graph/shown.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/shown.rs): `go_on`, `disagreement`

## Current behavior

A ticket has one of 14 states and a version. A save of an older copy fails with a conflict. Both the ticket and its workflow run say how far the work got; the daemon logs when they disagree.

## Rationale

People think in tickets. The double record is the main source of state bugs.

## Dependencies

Store, workflow runs, forge access.

## Migration impact

The Execution becomes the only record of progress. A ticket keeps what identifies the work, and its state is calculated. `BLOCKED` becomes an Execution that waits for a named reason. This is the change of amaru-light#501, made once in the target.

## Regression plan

Port `a_ticket_cancelled_during_its_review_is_retried_there` and `guidance_reopens_a_cancelled_workflow_ticket_at_its_review`. Add a model test: no sequence of actions makes ticket and Execution disagree.

## Acceptance gate

No stored ticket state exists next to the Execution's.

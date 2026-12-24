---
title: Event history
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Observability
disposition: adapt
current_owner: Amaru Light, db module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route GET /api/projects/events", "route GET /api/tickets/{id}/events", "route GET /api/tickets/{id}/pending", "table events"]
issues: ["amaru-light#81", "amaru-light#101", "amaru-light#287", "amaru-light#294", "amaru-light#295", "amaru-light#296", "amaru-light#297", "amaru-light#320", "amaru-light#354"]
---

# Event history

## What it does

Records what happened to each ticket and shows it as a timeline.

## Evidence

- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `event`, `recent`, `insert_event`
- [`src/web/browse.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/browse.rs): `project_events`
- [`web/src/features/tickets/timeline.tsx`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/web/src/features/tickets/timeline.tsx)

## Current behavior

Over 70 kinds with free JSON payloads. They include prompts, tool calls and agent text. The page polls.

## Rationale

Every stop has to be explainable. The free payload is fine on one machine and not acceptable across products.

## Dependencies

Store.

## Migration impact

Two streams: detailed local history that stays in Runtime, and the closed source Events that managed mode reports (ADR-0114, ADR-0135). The page gets a stream instead of polling.

## Regression plan

Map every Light kind to a local record, a source Event or nothing, and test the table. Run a marked secret through a whole ticket.

## Acceptance gate

No prompt, tool data or secret leaves Runtime, and each stop shows its reason.

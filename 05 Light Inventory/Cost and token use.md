---
title: Cost and token use
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Observability
disposition: preserve
current_owner: Amaru Light, db/costs module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route GET /api/costs", "route GET /api/costs/tickets/{id}", "table session_costs"]
issues: []
---

# Cost and token use

## What it does

Shows what each ticket, project, agent and model cost.

## Evidence

- [`src/db/costs.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/costs.rs)
- [`src/agent/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/mod.rs): `TurnResult`
- [`src/web/costs.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/costs.rs): `costs_overview`, `ticket_costs`

## Current behavior

One row per turn. Claude Code reports running totals, so the difference is stored. Unknown usage stays empty and is not counted as zero.

## Rationale

People decide with it which agent to use.

## Dependencies

Agent CLI drivers.

## Migration impact

Usage belongs to an attempt. In managed mode it is reported with the result. Rows import as history.

## Regression plan

Port `a_resumed_session_is_counted_once_on_the_costs_api`.

## Acceptance gate

A resumed session is counted once, and unknown stays unknown in the API.

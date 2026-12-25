---
title: Take work from GitHub issues
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Intake
disposition: adapt
current_owner: Amaru Light, scheduler
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru claim", "route GET /api/resolve", "route GET /api/tickets", "route POST /api/tickets", "setting DaemonSettings.poll_interval", "setting IntakeSettings.analyze_label", "setting IntakeSettings.assignee", "setting IntakeSettings.labels", "setting IntakeSettings.priority_labels", "setting IntakeSettings.skip_labels", "setting ProjectSettings.intake", "state Queued"]
issues: ["amaru-light#95", "amaru-light#360", "amaru-light#361", "amaru-light#396", "amaru-light#446"]
---

# Take work from GitHub issues

## What it does

Claims issues by label, assignee or milestone, or when a person names an issue or pull request. Keeps one unfinished ticket per item.

## Evidence

- [`src/scheduler/intake.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/scheduler/intake.rs): `claim_new`
- [`src/actions.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/actions.rs): `claim`, `resolve_ref`, `ClaimOpts`
- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `claim_issue`, `is_held`, `release_held`
- [`forge/src/lib.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/lib.rs): `Selector`, `TicketSource`

## Current behavior

Polls every `poll_interval`. Labels select issues, `skip_labels` exclude them and `priority_labels` order them. An issue whose ticket a person cancelled is held until its label goes away and comes back. A unique index stops two claims of the same item. There are no webhooks.

## Rationale

This is the product's front door and works without an inbound port.

## Dependencies

Forge access, issue trackers, scheduler.

## Migration impact

The work source becomes a local intake of the standalone Runtime. In managed mode a dispatch starts work and local intake is off for that project. Selection settings move to the project settings.

## Regression plan

Port `takes_a_labelled_issue_to_a_merged_pull_request` and `a_cancelled_issue_is_claimed_again_when_its_label_comes_back`. Add: two intakes race for one issue, and a managed project ignores labels.

## Acceptance gate

The ported scenarios pass against simhub, and one item never gets two unfinished tickets.

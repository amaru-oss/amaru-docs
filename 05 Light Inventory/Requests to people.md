---
title: Requests to people
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Workflows
disposition: preserve
current_owner: Amaru Light, lifecycle/graph module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route GET /api/interventions", "route POST /api/interventions/{id}/answer", "table interventions"]
issues: ["amaru-light#75", "amaru-light#344", "amaru-light#345", "amaru-light#346", "amaru-light#347"]
---

# Requests to people

## What it does

Stops a run for an approval, a form or an essential question, and goes on with the answer.

## Evidence

- [`src/lifecycle/graph/human.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/human.rs): `suspend`, `answer`, `resume`, `end_review`
- [`src/workflow/records.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/records.rs): `Intervention`, `InterventionKind`

## Current behavior

The reason is posted on the issue. An approval is given only on the page: a comment, guidance or an unblock never counts as one. A rejected approval ends the run and is not asked again in it.

## Rationale

Human control is a product promise.

## Dependencies

Workflow runs, issue comments, web page.

## Migration impact

In standalone mode the local operator decides. In managed mode the Platform records the decision and Runtime applies the signed reference (ADR-0102).

## Regression plan

Port `a_reviewer_comment_does_not_approve_a_workflow_step` and `a_rejected_approval_stops_the_ticket_for_a_person`. Add: changed evidence needs a new decision.

## Acceptance gate

No path other than the answer operation can approve.

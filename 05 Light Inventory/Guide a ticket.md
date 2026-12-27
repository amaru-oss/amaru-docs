---
title: Guide a ticket
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Ticket lifecycle
disposition: preserve
current_owner: Amaru Light, lifecycle/guide module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru guide", "prompt guide", "route POST /api/tickets/{id}/guide", "table guidance"]
issues: []
---

# Guide a ticket

## What it does

Lets a person write directions that the agent receives in its session.

## Evidence

- [`src/lifecycle/guide.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/guide.rs): `guide`, `pending_guidance`
- [`src/actions.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/actions.rs): `guide`
- [`src/db.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db.rs): `Guidance`

## Current behavior

Stored apart from the ticket and marked when a turn has it in its prompt. It is given again when that turn failed before the agent did anything, or when the daemon stopped in the middle of it. It is the one text from a person that skips the prompt guard. It never approves a step.

## Rationale

The normal way to get a stuck ticket going.

## Dependencies

Agent turns, requests to people.

## Migration impact

Becomes a signal to the Execution with its own identity.

## Regression plan

Port `guidance_at_a_workflow_publish_step_is_checked_before_the_push` and `an_answer_lets_a_blocked_implement_step_go_on`.

## Acceptance gate

Guidance is delivered once, also across a restart.

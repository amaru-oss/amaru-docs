---
title: Agent turns and result file
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agent work
disposition: adapt
current_owner: Amaru Light, lifecycle/turn and contract modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt challenge", "prompt continue", "prompt implement", "prompt missing_result", "prompt repair", "prompt step", "prompt step_challenge", "prompt timeout", "state Implementing"]
issues: ["amaru-light#310", "amaru-light#312", "amaru-light#313", "amaru-light#409", "amaru-light#411", "amaru-light#413", "amaru-light#414", "amaru-light#415", "amaru-light#447"]
---

# Agent turns and result file

## What it does

Gives an agent one bounded task and accepts only a structured result.

## Evidence

- [`src/lifecycle/turn.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/turn.rs): `turn`, `step_turn`
- [`src/contract.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/contract.rs): `Report`, `StepReport`, `read_step`
- [`src/lifecycle/settle.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/settle.rs): `objection`, `settle`
- [`src/lifecycle/graph/agent.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/agent.rs): `agent_step`, `brief`
- [`src/prompts.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/prompts.rs): `Prompts`

## Current behavior

The agent writes `.amaru/result.json`. A missing or invalid file is asked for twice. A weak reason to block is challenged twice. A turn over its time limit is resumed twice. Five errors in a row block the ticket, with pauses of 1 to 60 minutes. Templates are compiled in and can be replaced per installation.

## Rationale

Results never depend on parsing prose. That rule stays.

## Dependencies

Agent drivers, context, checks, workspaces.

## Migration impact

The file becomes the output of an Assignment, checked against the step's schema before the result is accepted. Contract version 2 is the starting point. Retry limits become workflow settings.

## Regression plan

Port `every_driver_takes_an_issue_to_a_pull_request` and `an_implement_step_tells_the_agent_the_boundaries_of_the_project`. Add malformed, oversized and late results.

## Acceptance gate

No result is accepted without a schema check and a current Lease.

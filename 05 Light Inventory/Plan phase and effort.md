---
title: Plan phase and effort
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agent work
disposition: adapt
current_owner: Amaru Light, lifecycle/plan module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt plan", "prompt triage_plan", "route POST /api/tickets/{id}/effort", "setting EffortSettings.agents", "setting EffortSettings.default", "setting EffortSettings.escalate", "setting EffortSettings.max", "setting EffortSettings.risk_paths", "setting EffortSettings.triage", "setting PhaseAgents.implement", "setting PhaseAgents.plan", "setting PhaseAgents.review", "setting ProjectSettings.effort", "setting ProjectSettings.plan", "state Planning"]
issues: ["amaru-light#249", "amaru-light#336", "amaru-light#337", "amaru-light#339", "amaru-light#340", "amaru-light#342", "amaru-light#468"]
---

# Plan phase and effort

## What it does

Decides how much effort a ticket is worth, may write a plan first, and picks the agent for each phase.

## Evidence

- [`src/lifecycle/plan.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/plan.rs): `plan_phase`, `read_plan`
- [`src/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings.rs): `EffortSettings`, `Level`, `Adaptive`, `PhaseAgents`
- [`src/lifecycle/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/mod.rs): `phase_agent`, `effort_assessed`
- [`src/ticket.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/ticket.rs): `EffortSource`, `raise_effort`

## Current behavior

Off by default. Levels are lite, balanced and max. A person's choice wins, except that a risky path can force max. A triage turn may judge the level. If triage fails, the default level applies. With `effort.escalate`, a ticket whose fix rounds run out, or whose report stays refused, is redone once per level by the next level's agent, in a fresh session with a handover note.

## Rationale

The split between recommending and deciding is the one the target needs for Brain.

## Dependencies

Agent profiles, workflow runs.

## Migration impact

Deciding stays in Runtime. Brain becomes one more source of a recommendation, through the `Advice` contract. The triage agent remains as the built-in source.

## Regression plan

Port `the_effort_map_runs_the_phase_with_its_runtime` and `plans_a_vague_issue_before_implementing`. Add: Brain is slow, absent or returns nonsense.

## Acceptance gate

Work goes on at the default level whenever advice is missing or refused.

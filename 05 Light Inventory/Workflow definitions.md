---
title: Workflow definitions
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Workflows
disposition: preserve
current_owner: Amaru Light, workflow module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route DELETE /api/workflows/{id}", "route GET /api/projects/workflows", "route GET /api/workflows", "route GET /api/workflows/{id}", "route GET /api/workflows/{id}/versions/{v}", "route PATCH /api/workflows/{id}", "route POST /api/workflows", "route POST /api/workflows/validate", "route POST /api/workflows/{id}/versions/{v}/publish", "route PUT /api/projects/workflows", "route PUT /api/workflows/{id}/draft", "table project_workflows", "table workflow_versions", "table workflows"]
issues: ["amaru-light#300", "amaru-light#305", "amaru-light#410", "amaru-light#416", "amaru-light#430", "amaru-light#473"]
---

# Workflow definitions

## What it does

Projects define how their tickets run as a graph of steps, edited as a draft and published as a frozen version.

## Evidence

- [`src/workflow/model.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/model.rs): `Graph`, `NodeKind`, `SystemAction`, `Edge`
- [`src/workflow/validate.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/validate.rs): `validate`
- [`src/workflow/builtin.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/builtin.rs): `default_graph`, `adopt_graph`, `analysis_graph`
- [`src/db/workflows.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/workflows.rs): `seed_one`

## Current behavior

Seven kinds of node: agent, human, system, condition, fork, join and end. Edges follow outcomes or a condition, as data or in CEL. Publishing refuses a graph that cannot run. Labels choose the workflow of a ticket. Three workflows are built in.

## Rationale

It is the most developed part of Light and maps directly to the target `WorkflowGraph` contract.

## Dependencies

Store, web designer.

## Migration impact

Graphs convert to `WorkflowGraph`. Node and edge meaning stays the same. Built-in workflows are published again by the target, not copied.

## Regression plan

Run the validator's unit cases as shared fixtures. Convert the three built-in graphs and compare the plan of each step with Light's.

## Acceptance gate

Every Light graph fixture converts and validates, or is refused with a reason.

## Built in Runtime

- The model, the validator, the conditions, the planner and the built-in workflows are the crate `amaru-workflow`, which both programs use ([amaru-light#713](https://github.com/amaru-oss/amaru-light/pull/713)).
- Runtime has drafts, versions, publishing and the rows of a project ([amaru-light#526](https://github.com/amaru-oss/amaru-light/issues/526)), with the tests in [this CI run](https://github.com/amaru-oss/amaru-light/actions/runs/52232286389/job/161522629481). All eight built-in graphs convert to the contract and back without a difference.
- The gate is not passed: the importer is not built. It has to give a step that names an agent CLI and not a profile a profile, as the contract has only profiles.

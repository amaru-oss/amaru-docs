---
title: Roles and resources
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agents
disposition: preserve
current_owner: Amaru Light, agents module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt role", "route DELETE /api/resources/{id}", "route DELETE /api/roles/{id}", "route GET /api/resources", "route GET /api/resources/{id}", "route GET /api/resources/{id}/versions", "route GET /api/roles", "route GET /api/roles/{id}", "route POST /api/resources", "route POST /api/roles", "route PUT /api/resources/{id}", "route PUT /api/roles/{id}", "route PUT /api/roles/{id}/resources", "table resource_versions", "table resources", "table role_resources", "table roles"]
issues: ["amaru-light#409", "amaru-light#412"]
---

# Roles and resources

## What it does

Describes what an agent is responsible for and which skills, instructions, playbooks and knowledge it gets.

## Evidence

- [`src/agents.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agents.rs): `Role`, `Resource`, `ResourceVersion`, `role_prompt`
- [`src/db/agents.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/db/agents.rs)
- [`src/lifecycle/profile.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/profile.rs): `with_profile`

## Current behavior

Resources have versions. A role links resources and says what the agent may do with files and commands. That is text in the prompt; nothing enforces it.

## Rationale

Users have put their knowledge into these records.

## Dependencies

Store, context assembly.

## Migration impact

Role becomes the target Role, a resource becomes a Skill or knowledge reference pinned by digest. File and command access turns into Capabilities that the Host enforces.

## Regression plan

Import a Light database with all four kinds and compare each prompt that results.

## Acceptance gate

A role that forbids an action cannot do it, whatever the agent tries.

## Built in Runtime

- Runtime stores roles and resources with every field that Light has ([amaru-light#527](https://github.com/amaru-oss/amaru-light/issues/527)). What Light calls capabilities is text, and is `abilities` in the contract.
- The contract is narrower in two places: a description or an item of a list has at most 2000 characters, and a list at most 50 items. The importer has to refuse what is longer, with the reason.
- The gate is not passed: nothing enforces a role yet, and the prompt is not built.

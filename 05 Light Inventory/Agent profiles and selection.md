---
title: Agent profiles and selection
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agents
disposition: adapt
current_owner: Amaru Light, agents and lifecycle modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru agent", "cli amaru default-agent", "route DELETE /api/profiles/{id}", "route GET /api/profiles", "route GET /api/profiles/{id}", "route POST /api/profiles", "route POST /api/projects/agent", "route POST /api/tickets/{id}/agent", "route PUT /api/profiles/{id}", "setting ProjectSettings.agent", "table agent_choices", "table profile_resources", "table profiles"]
issues: ["amaru-light#437"]
---

# Agent profiles and selection

## What it does

Combines a role, a runtime, a model and an account, and lets a person choose one for a project or a ticket.

## Evidence

- [`src/agents.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agents.rs): `Profile`, `AgentKey`, `active_resources`
- [`src/lifecycle/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/mod.rs): `ticket_agent`, `default_agent`
- [`src/lifecycle/resolve.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/resolve.rs): `resolve_pinned`, `pin`
- [`src/actions.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/actions.rs): `choose_agent`, `choose_default_agent`

## Current behavior

A name or `profile:<id>` stands wherever an agent is chosen. A session keeps the agent it started with.

## Rationale

A good fit for the target Agent.

## Dependencies

Roles, drivers, accounts.

## Migration impact

A profile becomes an Agent definition. Agent names that point directly at a runtime end: the importer makes an Agent for each.

## Regression plan

Port `a_profile_gives_its_agent_exactly_its_mcp_servers`. Import both kinds of name and compare which driver, model and account each phase gets.

## Acceptance gate

The Agent of every Execution is pinned and shown.

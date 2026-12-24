---
title: MCP servers
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Tools
disposition: adapt
current_owner: Amaru Light, mcp module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env BOB_FILE", "route DELETE /api/mcp-servers/{id}", "route GET /api/mcp-catalog", "route GET /api/mcp-servers", "route GET /api/mcp-servers/{id}", "route POST /api/mcp-catalog/{key}", "route POST /api/mcp-servers", "route POST /api/mcp-servers/{id}/test", "route POST /api/mcp-test", "route PUT /api/mcp-servers/{id}", "route PUT /api/mcp-servers/{id}/roles", "route PUT /api/roles/{id}/mcp-servers", "table mcp_servers", "table profile_mcp_servers", "table role_mcp_servers"]
issues: ["amaru-light#271", "amaru-light#317", "amaru-light#318", "amaru-light#319", "amaru-light#321", "amaru-light#334"]
---

# MCP servers

## What it does

Gives agents tools through the Model Context Protocol, chosen by role and profile.

## Evidence

- [`src/mcp.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/mcp.rs): `McpServer`, `active_servers`, `redact`
- [`src/agent/mcp.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/mcp.rs): `claude`, `codex`, `opencode`
- [`src/lifecycle/mcp.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/mcp.rs): `mcp_choice`
- [`src/mcp/probe.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/mcp/probe.rs): `test`
- [`src/mcp/catalog.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/mcp/catalog.rs): `entries`

## Current behavior

Command or HTTP servers. Secrets are named, never written. A server that fails is left out and the turn goes on. A server can be tested from the page. A small catalog helps to set some up.

## Rationale

Needed for real work; the target must also limit it.

## Dependencies

Agent CLI drivers, secrets.

## Migration impact

A server becomes a Provider with named Capabilities. Command servers run in the Assignment's container or in one of their own. A step can require a server, and then a missing one stops the step.

## Regression plan

Port `a_profile_gives_its_agent_exactly_its_mcp_servers`. Add a required server that is down.

## Acceptance gate

An agent reaches only the servers its Assignment names.

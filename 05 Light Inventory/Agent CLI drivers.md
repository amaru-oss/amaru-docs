---
title: Agent CLI drivers
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agents
disposition: adapt
current_owner: Amaru Light, agent module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env BOB_SHELL_MODEL_TIER", "env CLAUDE_CONFIG_DIR", "env CODEX_HOME", "env OPENCODE_CONFIG_CONTENT", "env OPENCODE_CONFIG_DIR", "route DELETE /api/runtimes/{name}", "route GET /api/runtimes", "route GET /api/runtimes/{name}", "route POST /api/runtimes", "route PUT /api/runtimes/{name}", "setting AgentSettings.args", "setting AgentSettings.command", "setting AgentSettings.driver", "setting AgentSettings.endpoint", "setting AgentSettings.env", "setting AgentSettings.instructions", "setting AgentSettings.model", "setting AgentSettings.reasoning_effort", "setting AgentSettings.setup", "setting DaemonSettings.agents", "setting EndpointSettings.key_env", "setting EndpointSettings.models", "setting EndpointSettings.provider", "setting EndpointSettings.url", "table runtimes"]
issues: ["amaru-light#329", "amaru-light#374", "amaru-light#417", "amaru-light#431"]
---

# Agent CLI drivers

## What it does

Runs Claude Code, Codex, IBM Bob, OpenCode and oh-my-pi through one interface, with sessions that resume.

## Evidence

- [`src/agent/mod.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/mod.rs): `Driver`, `Agent`, `Turn`, `AgentEvent`
- [`src/agent/cli.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/cli.rs): `Cli`
- [`src/agent/claude.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/claude.rs): `Claude`
- [`src/agent/codex.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/codex.rs): `Codex`
- [`src/agent/bob.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/bob.rs): `Bob`
- [`src/agent/opencode.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/agent/opencode.rs): `OpenCode`
- [`src/setup.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/setup.rs): `prepare`

## Current behavior

Each driver starts a CLI, reads its event stream and returns text, usage and session. Runtimes are configured as command, arguments, environment and optional endpoint. Setup steps and an instructions file are applied at start.

## Rationale

Four working drivers and their parsing are hard-won knowledge.

## Dependencies

Process execution, accounts, MCP servers.

## Migration impact

A runtime becomes an *agent driver*, so that the word Runtime names the product (amaru-light#431). The CLI runs in the Assignment's container. A session needs storage that outlives one container and belongs to one account.

## Regression plan

Port `every_driver_takes_an_issue_to_a_pull_request`, `an_opencode_endpoint_reaches_the_agent_with_its_key` and `a_profile_reasoning_effort_reaches_the_agent`. Keep recorded CLI output as parser fixtures.

## Acceptance gate

All four drivers pass in a container, new and resumed.

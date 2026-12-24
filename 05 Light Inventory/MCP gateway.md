---
title: MCP gateway
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Tools
disposition: adapt
current_owner: Amaru Light, wanaku module and container image
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["env AMARU_WANAKU", "env AMARU_WANAKU_UI_PORT", "env AMARU_WANAKU_UI_URL", "setting DaemonSettings.wanaku", "setting WanakuSettings.api_url", "setting WanakuSettings.enabled", "setting WanakuSettings.mcp_url", "setting WanakuSettings.namespace", "setting WanakuSettings.ui_port", "setting WanakuSettings.ui_url"]
issues: ["amaru-light#366", "amaru-light#370", "amaru-light#371"]
---

# MCP gateway

## What it does

Sends every HTTP tool call through Wanaku, which keeps an audit log.

## Evidence

- [`src/wanaku.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/wanaku.rs): `Client`, `reconcile`, `unsupported`
- [`packaging/container-entrypoint.sh`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/packaging/container-entrypoint.sh)
- [`packaging/wanaku.yaml`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/packaging/wanaku.yaml)

## Current behavior

On in the container image, off elsewhere. All agents then see every enabled HTTP server, whatever their profile says. Its management API has no authentication. Command servers do not pass through it.

## Rationale

The audit is worth keeping. Losing the limits per profile is not acceptable in the target.

## Dependencies

MCP servers, packaging.

## Migration impact

An optional gateway Provider with one namespace per Assignment. Its management port is not published. Without the gateway, tools still work within their limits.

## Regression plan

Port `with_wanaku_every_agent_reaches_its_mcp_servers_through_the_gateway` and change what it expects: only the servers of the Assignment.

## Acceptance gate

With the gateway on, an agent sees no tool that its Assignment does not name.

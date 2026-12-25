---
title: Install agent CLIs
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agents
disposition: replace
current_owner: Amaru Light, install module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route GET /api/runtimes/{name}/install", "route POST /api/runtimes/{name}/install", "route POST /api/runtimes/{name}/install/cancel", "route POST /api/runtimes/{name}/uninstall", "setting AgentSettings.install", "setting AgentSettings.uninstall"]
issues: ["amaru-light#274"]
---

# Install agent CLIs

## What it does

Installs, updates and removes an agent CLI from the web page.

## Evidence

- [`src/install.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/install.rs): `start`, `uninstall`, `installed`

## Current behavior

Runs `npm install --global` or a configured command as the daemon's user. Amaru does not ship the CLIs because of their licences.

## Rationale

The licence reason stays. Changing the machine that runs the daemon does not fit container execution.

## Dependencies

Agent CLI drivers, workload images.

## Migration impact

The operator chooses or builds a workload image that has the CLI. Runtime offers a build recipe per driver, and the operator accepts the licence. Images are pinned by digest.

## Regression plan

Build an image per driver in a test and run one turn in it.

## Acceptance gate

A new installation gets a working agent without a CLI on the machine itself.

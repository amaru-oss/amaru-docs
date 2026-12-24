---
title: Coding bot runner
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Operations
disposition: adapt
current_owner: Amaru Light, amaru-bot crate
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru-bot amaru", "cli amaru-bot config", "cli amaru-bot forget", "cli amaru-bot init", "cli amaru-bot list", "cli amaru-bot logs", "cli amaru-bot new", "cli amaru-bot restart", "cli amaru-bot run", "cli amaru-bot status", "cli amaru-bot stop", "cli amaru-bot token", "env AMARU_BOT_CONFIG", "env AMARU_BOT_GH_TOKEN", "env AMARU_BOT_STATE", "env AMARU_BOT_TOKEN_WAIT", "env AMARU_BOT_WEB_TOKEN"]
issues: ["amaru-light#166"]
---

# Coding bot runner

## What it does

Runs several Amaru Light installations on one machine, one container and port each.

## Evidence

- [`bot/src/runtime.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/bot/src/runtime.rs)
- [`bot/src/commands.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/bot/src/commands.rs)
- [`bot/src/scaffold.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/bot/src/scaffold.rs)
- [`bot/src/ports.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/bot/src/ports.rs)

## Current behavior

Drives Podman or Docker by command line. Makes a folder for a new bot. Waits for the container's web token.

## Rationale

Teams run one bot per account with it. Its engine code is the only container code in Light.

## Dependencies

Container image.

## Migration impact

The runner stays as an operator tool that starts Runtime containers. Runtime inside a container must itself start containers; how to do that without the host's engine socket has to be proven first.

## Regression plan

Keep the crate's tests. Run it with the new image.

## Acceptance gate

Two bots on one machine share no volume, port or credential.

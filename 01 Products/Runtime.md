---
title: Runtime
type: product
status: active
owner: Runtime
products: ["runtime"]
---

# Runtime

## Purpose

Runtime turns a request into verified, delivered work. One person can install it and get a pull request from an issue, without any other Amaru product.

## Users

- A developer or maintainer who runs it on a laptop, home server or VM.
- An organization that connects it to a Platform.

## What it does

| Capability | From Light | Milestone |
|---|---|---|
| Projects, settings, local operators, first setup | adapt | R1 |
| Workflow definitions: draft, validate, publish, choose by label | preserve | R1 |
| Agents: roles, resources, drivers, accounts | preserve, adapt | R1 |
| Durable Executions, requests to people, schedules | adapt | R2 |
| Intake from GitHub, Jira and other repositories | adapt, preserve | R2 |
| Verification, self review, delivery, follow-up on reviews | preserve | R2 |
| Container per Assignment, workspaces, tools | replace, adapt | R3 |
| Import from Amaru Light, backup, packaging | new | R4 |
| Reports to a Platform | new | I2 |
| Work on other machines | new | I1 |

The [Light inventory](../05%20Light%20Inventory/Index.md) has the detail and the regression plan of each.

## What it does not do

It has no organizations, tenants or central policy. It does not merge pull requests. It never decides on advice alone and never gives a workload the container engine's socket.

## Interfaces

- HTTP and event stream: `openapi/runtime.yaml`, for the Console and scripts.
- WebSocket for Hosts: `amaru.worker.v2`.
- gRPC client to a Platform: `amaru.control.v1`. Runtime opens the connection.
- Forges and issue trackers, agent CLIs, MCP servers.

## Rules it must keep

1. A change of state is stored before its effect [0042](../03%20Decisions/0042-durable-execution-with-explicit-restart-semantics.md), [0087](../03%20Decisions/0087-runtime-owns-durable-execution-and-restart-recovery.md).
2. A result counts only under the current Lease and fencing token [0044](../03%20Decisions/0044-restart-semantics-clarifications-from-the-m1-spike.md).
3. Every Assignment runs in a container. Podman comes first, Docker is the alternative. Without an engine Runtime refuses the work [0109](../03%20Decisions/0109-runtime-standalone-and-podman-first-environment-workers.md).
4. SQLite is a full database for it; PostgreSQL is a choice [0108](../03%20Decisions/0108-runtime-supports-first-class-sqlite-and-optional-postgresql.md).
5. A workload gets only the secrets, tools and files that its Assignment names.
6. Each stop says why, where the person looks for it.

## Done when

The release gate R4: installs without other products, survives a kill at any moment, imports a Light installation, and passes the ported Light scenarios.

## Risks

- **Nested containers.** Today's users run Light *in* a container. Runtime must start containers from there without the host's engine socket. Prove this in R3 before other R3 work.
- **Agent CLI sessions.** They live in files. A session must outlive its container and stay private to one account.
- **Subscription terms** of agent CLIs in containers and on remote Hosts have not been checked.

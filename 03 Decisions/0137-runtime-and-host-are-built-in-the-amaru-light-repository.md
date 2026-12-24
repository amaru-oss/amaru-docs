---
title: Runtime and Host are built in the Amaru Light repository
type: adr
status: accepted
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
---

# 0137. Runtime and Host are built in the Amaru Light repository

## Context

[ADR-0112](0112-greenfield-rewrites-do-not-inherit-legacy-compatibility-obligations.md) frees the products from old code but does not say where the new code goes. Runtime can use much of Light as it is: the workflow planner, agent drivers, forge and Jira adapters, worktrees, the guard, the web page and 75 end-to-end scenarios. In another repository all of it would be copied, and each fix would be made twice.

The Host runs containers with the same code as Runtime ([Architecture](../02%20Architecture/Architecture.md#isolation)).

## Decision

1. Runtime, its Console and the Environment Host are built in `amaru-oss/amaru-light`, as new crates in the same Cargo workspace: `runtime/`, `host/` and `execution/` (containers, shared by both).
2. Platform, Brain, the Platform web client and Contracts stay in `amaru-oss/amaru`.
3. Runtime takes contracts from a tagged release of `packages/contracts`, pinned by digest. It never points at a branch.
4. Code that both need moves out of the daemon into a crate, and both use it. A copy is allowed only when the behavior must differ, and the pull request says why.
5. The Light daemon keeps working and is released until gate R4. Then it gets fixes only. It is removed two minor releases later.
6. The repository gets the name `amaru-runtime` at R4, when Runtime is the product in it. GitHub redirects the old name.

## Consequences

- The scenarios of Light can run against both programs.
- Two programs share a workspace for a time. A crate boundary test forbids `runtime/` to use the daemon's store or settings.
- A contract change needs a release of Contracts before Runtime can use it. That is slower and keeps the boundary honest.

## Migration impact

Users change program and state folder, see the [transition plan](../06%20Migration/Transition%20plan.md). Nothing changes for them before R4.

## Alternatives considered

- **Everything in `amaru`.** Rejected: loses history and contributors, and copies code.
- **A new repository for each product.** Rejected for now: no second team or release rhythm needs it.
- **Change the Light daemon in place.** Rejected: its store, state model and API all change, and every release on the way would break users.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

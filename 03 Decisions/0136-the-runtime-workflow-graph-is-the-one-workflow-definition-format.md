---
title: The Runtime workflow graph is the one workflow definition format
type: adr
status: accepted
owner: Contracts
products: ["contracts", "experience", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
---

# 0136. The Runtime workflow graph is the one workflow definition format

## Context

Two formats exist. Platform contracts have `Workflow` and `WorkflowSnapshot`, a list of Steps with dependencies. Amaru Light has a graph with conditions, forks, people and outcomes, and users have workflows in it. The Platform format cannot express an edge on `failed` or a condition.

## Decision

1. `WorkflowGraph.json`, taken from Light's model, is the only format for a workflow definition in every product.
2. Git, the Platform and Runtime store the same document and compute the same digest over its RFC 8785 form.
3. A dispatch pins that digest. `WorkflowSnapshot` will carry a `WorkflowGraph`. Until it does, Runtime refuses a managed dispatch of a workflow; single-Step dispatches are not affected.
4. Runtime's validator decides whether a graph can run. The Platform checks it before it authorizes a revision and Runtime checks again.

## Consequences

- The change of `WorkflowSnapshot` is work in Contracts and blocks managed workflows (I2). It does not block standalone Runtime.
- Workflows made for the Go Platform have no converter. No released installation has any.

## Migration impact

Light graphs convert one to one, see the capability [Workflow definitions](../05%20Light%20Inventory/Workflow%20definitions.md).

## Alternatives considered

- **Extend the Platform format.** Rejected: the result would be Light's graph under other names.
- **Convert at the boundary.** Rejected: a digest would then cover something else than what the author wrote.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

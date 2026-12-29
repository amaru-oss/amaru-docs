---
title: Stacked tickets
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Delivery
disposition: preserve
current_owner: Amaru Light, lifecycle/stack module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: []
issues: ["amaru-light#163", "amaru-light#254", "amaru-light#479"]
---

# Stacked tickets

## What it does

Starts a ticket on the branches of the tickets it depends on, and moves it when they change or merge.

## Evidence

- [`src/lifecycle/stack.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/stack.rs): `stack_on`, `refresh_integration`, `stackable_parents`
- [`src/worktree/integration.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/worktree/integration.rs): `merge_parents`, `push_integration`

## Current behavior

One parent: the branch starts there. Several: an integration branch joins them and is rebuilt each time. When two parents conflict, Git replays a resolution it remembers, or the agent gets one turn to merge them; the ticket waits when they stay unresolved.

## Rationale

Lets dependent work go on before the first review is done.

## Dependencies

Keep the branch current, scheduler.

## Migration impact

In managed mode the Platform owns dependencies between Work Items. Runtime keeps the Git part. Which product decides that a stacked dispatch may start is recorded in the dispatch.

## Regression plan

Port `a_ticket_stacks_on_two_parents_through_an_integration_branch` and `a_stacked_workflow_ticket_follows_its_parent_while_it_waits_for_review`.

## Acceptance gate

The scenarios pass, including a parent that is squash-merged.

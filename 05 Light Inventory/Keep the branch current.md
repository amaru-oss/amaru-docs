---
title: Keep the branch current
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Delivery
disposition: preserve
current_owner: Amaru Light, lifecycle/history and branch modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt catch_up", "prompt rebase", "setting ProjectSettings.delete_merged_branches"]
issues: ["amaru-light#461"]
---

# Keep the branch current

## What it does

Rebases on the base branch, takes in commits that other people pushed, and deletes merged branches.

## Evidence

- [`src/lifecycle/history.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/history.rs): `freshen`, `catch_up`, `repair_history`
- [`src/lifecycle/branch.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/branch.rs): `delete_merged`, `delete_owed`
- [`src/worktree.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/worktree.rs): `rebase_onto`, `foreign_commits`

## Current behavior

Git does what it can and an agent resolves conflicts. A contributor's commits are never dropped or forced over. A merged branch goes only when no other ticket needs it and its tip has not moved.

## Rationale

Losing someone's commit would end trust in the product.

## Dependencies

Workspaces, stacked tickets, forge access.

## Migration impact

Rules stay the same. Branch deletions that are owed become durable timers.

## Regression plan

Port `rebases_a_pull_request_that_conflicts_with_main`, `babysit_tells_the_agent_about_a_contributor_commit_taken_in` and `keeps_a_merged_branch_until_its_stacked_ticket_retargets`.

## Acceptance gate

A property test with pushes at any moment never loses a commit it did not write.

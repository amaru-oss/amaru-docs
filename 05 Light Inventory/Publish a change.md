---
title: Publish a change
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Delivery
disposition: preserve
current_owner: Amaru Light, lifecycle/steps and scope modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru publish", "prompt scope", "route POST /api/tickets/{id}/publish", "setting ProjectSettings.base_branch", "setting ProjectSettings.branch_prefix", "setting ProjectSettings.fork", "state Publishing"]
issues: ["amaru-light#162", "amaru-light#253", "amaru-light#307", "amaru-light#384", "amaru-light#447"]
---

# Publish a change

## What it does

Commits, pushes and opens the pull request, with only the files that belong to the change.

## Evidence

- [`src/lifecycle/steps.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/steps.rs): `publish`, `decisions`
- [`src/lifecycle/scope.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/scope.rs): `keep_to_the_change`, `commit_leftovers`
- [`src/lifecycle/graph/publish.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/graph/publish.rs): `take_stopped`
- [`src/worktree.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/worktree.rs): `push`, `force_push`

## Current behavior

The agent never pushes. It lists its files; what it does not list is questioned twice and then left out. Assumptions go into the pull request text. A person can publish the work of a stopped run. Amaru never merges.

## Rationale

Keeps credentials and the last step away from the agent.

## Dependencies

Workspaces, checks, forge access.

## Migration impact

Runtime publishes from a commit SHA that the attempt returned, not from a shared folder. The push credential never enters the workload's container.

## Regression plan

Port `opens_one_pull_request_when_github_loses_the_answer` and `publishing_a_blocked_workflow_ticket_opens_its_pull_request`. Add: a workload cannot reach the push credential.

## Acceptance gate

One change gives one pull request, also after a crash between push and answer.

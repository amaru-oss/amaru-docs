---
title: Workspaces and disk use
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Execution
disposition: adapt
current_owner: Amaru Light, worktree and cleanup modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru clean", "route GET /api/worktrees", "route GET /api/worktrees/size", "route POST /api/worktrees/clean", "setting ProjectSettings.workspace", "setting WorkspaceSettings.keep_blocked"]
issues: ["amaru-light#325", "amaru-light#435"]
---

# Workspaces and disk use

## What it does

Gives each ticket its own Git worktree from a shared mirror and frees disk space.

## Evidence

- [`src/worktree.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/worktree.rs): `Workspace`, `create`, `adopt`, `sync`
- [`src/cleanup.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/cleanup.rs): `sweep`, `survey`
- [`src/web/disk.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/web/disk.rs)

## Current behavior

One mirror per repository and one worktree per ticket. Worktrees go when the ticket ends, or later for blocked ones. The page shows the size. A worktree separates changes but is no sandbox.

## Rationale

Mirrors and worktrees are fast and well tested.

## Dependencies

Store, process execution.

## Migration impact

Each Assignment gets a workspace at a commit SHA, mounted into its container without the mirror's credentials. Results come back as commits. On a remote Host the same rule holds.

## Regression plan

Port the CLI test for `clean`. Add: a container cannot write to the mirror or to another workspace.

## Acceptance gate

No workspace is left after its Execution ends and the retention time is over.

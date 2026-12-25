---
title: Context for a turn
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agent work
disposition: preserve
current_owner: Amaru Light, lifecycle/context module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt context"]
issues: ["amaru-light#341"]
---

# Context for a turn

## What it does

Collects the issue, comments, linked issues and pull request, so that the agent does not have to fetch them.

## Evidence

- [`src/lifecycle/context.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/context.rs): `prepare_agent_input`, `find_references`, `write_pr_diff`

## Current behavior

Written to `.amaru/context/` for each turn after screening. A linked issue that cannot be read is left out with a note.

## Rationale

Saves tokens and keeps forge credentials away from the agent.

## Dependencies

Forge access, prompt guard, roles and resources.

## Migration impact

Becomes the context package of an Assignment, with a digest and a list of what was left out. Brain may suggest an order and never adds a source.

## Regression plan

Compare the package for recorded issues with Light's files. Port the unit tests for references.

## Acceptance gate

The same inputs give the same digest.

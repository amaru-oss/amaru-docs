---
title: Analyze an issue
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Agent work
disposition: preserve
current_owner: Amaru Light, lifecycle/analyze module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt analyze", "state Analyzing"]
issues: ["amaru-light#97"]
---

# Analyze an issue

## What it does

Writes an analysis on the issue and changes no code.

## Evidence

- [`src/lifecycle/analyze.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/analyze.rs): `analyze`, `comment_analysis`
- [`src/workflow/builtin.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/builtin.rs): `analysis_graph`

## Current behavior

Chosen by label or at claim. The agent writes a file and the daemon posts it.

## Rationale

Small, safe first use of the product.

## Dependencies

Agent turns, issue comments.

## Migration impact

Stays a built-in workflow.

## Regression plan

Port `the_analysis_workflow_posts_the_analysis_and_finishes` and `claiming_an_issue_under_analysis_finds_the_analysis`.

## Acceptance gate

The analysis is posted once and no branch is pushed.

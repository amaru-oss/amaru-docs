---
title: Self review
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Verification
disposition: preserve
current_owner: Amaru Light, lifecycle/steps module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt address_self_review", "prompt self_review", "setting ReviewSettings.reviewer_agent", "setting ReviewSettings.self_review", "state SelfReview"]
issues: ["amaru-light#510"]
---

# Self review

## What it does

Has the change reviewed by an agent before it is published.

## Evidence

- [`src/lifecycle/steps.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/steps.rs): `self_review`
- [`src/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings.rs): `SelfReview`

## Current behavior

Off, by the same agent or by another one. Findings go back to the working agent, and the checks run again.

## Rationale

Cheap quality gate, already a workflow step.

## Dependencies

Agent turns, checks.

## Migration impact

Stays a system step. The reviewer must be another Agent when the project asks for it.

## Regression plan

Keep the lifecycle unit tests. `tests/serve.rs` has no scenario that names self review, so add one with a finding.

## Acceptance gate

A finding leads to a fix and a new check run before publishing.

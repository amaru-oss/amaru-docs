---
title: Adopt an existing pull request
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Delivery
disposition: preserve
current_owner: Amaru Light, actions and lifecycle modules
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["route DELETE /api/prs/{owner}/{name}/{number}/adopt"]
issues: ["amaru-light#205", "amaru-light#206", "amaru-light#207", "amaru-light#244", "amaru-light#245", "amaru-light#449"]
---

# Adopt an existing pull request

## What it does

Continues a pull request that someone else opened, on its own branch or in a new one.

## Evidence

- [`src/ticket.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/ticket.rs): `AdoptMode`
- [`src/actions.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/actions.rs): `claim`, `push_target`, `drop_pr`
- [`src/workflow/builtin.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/workflow/builtin.rs): `adopt_graph`
- [`forge/src/lib.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/lib.rs): `pr_addresses`

## Current behavior

Babysit pushes to the author's branch and needs access. Takeover opens a new pull request that names the old one. Amaru never chooses a mode for other people's work; it blocks and asks.

## Rationale

Maintainers use it for stale contributions.

## Dependencies

Publishing, keep the branch current, reviews.

## Migration impact

Same modes in the target API.

## Regression plan

Port the babysit and takeover scenarios, first `babysits_a_contributor_pull_request_on_its_own_branch`, `takes_over_a_stale_pull_request_it_cannot_push_to` and `a_claimed_issue_with_an_open_pr_waits_for_a_choice`.

## Acceptance gate

The scenarios pass, and without a person's choice nothing is pushed to another person's branch.

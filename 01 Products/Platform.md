---
title: Platform
type: product
status: active
owner: Platform
products: ["platform"]
---

# Platform

## Purpose

Platform lets an organization decide who and what may do which work, and proves afterwards what happened. It manages many Runtimes and executes nothing.

## Users

Administrators, project maintainers, approvers and auditors.

## What it does

| Capability | Milestone |
|---|---|
| Organizations, people, sign-in, roles, Teams [0028](../03%20Decisions/0028-identity-local-accounts-oidc-and-opaque-tokens.md), [0038](../03%20Decisions/0038-roles-teams-and-separation-of-duties.md) | P1 |
| Policy, Grants, configuration by scope [0037](../03%20Decisions/0037-one-policy-evaluates-capabilities-grants-and-approvals.md), [0039](../03%20Decisions/0039-configuration-scopes-and-resolution-order.md), [0090](../03%20Decisions/0090-platform-resolves-configuration-runtime-pins-execution-snapshots.md) | P1 |
| Projects, Work Packages, Work Items [0043](../03%20Decisions/0043-project-definitions-in-git-teams-and-operational-state-in-platform.md), [0070](../03%20Decisions/0070-project-scoped-work-command-contract.md), [0081](../03%20Decisions/0081-platform-project-work-ownership-and-runtime-workflow-snapshots.md) | P1 |
| Approvals bound to Evidence [0036](../03%20Decisions/0036-approvals-bind-to-evidence-and-gate-work.md), [0080](../03%20Decisions/0080-platform-owns-approval-decisions-runtime-owns-execution-gates.md) | P1 |
| Record of every change of authority [0086](../03%20Decisions/0086-platform-governs-audit-runtime-owns-operational-events.md), [0115](../03%20Decisions/0115-governance-audit-remains-platform-owned-and-internal-until-read-contract.md) | P1 |
| Project journal, Evidence, Artifact versions [0098](../03%20Decisions/0098-platform-project-journal-ingests-runtime-facts.md), [0099](../03%20Decisions/0099-evidence-reads-use-platform-captured-runtime-snapshots.md), [0017](../03%20Decisions/0017-content-addressed-artifact-store-filesystem-or-s3.md) | P2 |
| Runtime and Host registration, trust [0095](../03%20Decisions/0095-platform-owns-runtime-registration-and-versioned-trust-projections.md), [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md) | P3 |
| Signed dispatch to a chosen Runtime [0093](../03%20Decisions/0093-platform-work-dispatch-binds-immutable-execution-inputs.md), [0097](../03%20Decisions/0097-execution-dispatch-is-the-sole-platform-runtime-authority.md), [0101](../03%20Decisions/0101-platform-selects-a-stable-runtime-audience-before-dispatch.md) | P3 |
| View of all Runtimes | P3 |

## What it does not do

No scheduler, no Leases, no workflow engine, no agent CLIs, and no connection to Hosts. It does not show prompts, logs or answers [0135](../03%20Decisions/0135-runtime-reports-carry-no-text-that-a-person-or-a-model-wrote.md). It cannot make Runtime do anything except through a signed dispatch, a decision, a revocation or a cancel.

## Interfaces

- HTTP: `openapi/openapi.yaml`, for the web client and automation.
- gRPC server for Runtimes: `amaru.control.v1`.
- HTTPS for artifact bytes [0131](../03%20Decisions/0131-artifact-bytes-move-in-resumable-https-transfer-sessions.md).

## Rules it must keep

1. Rust, one modular process, PostgreSQL, SQLx [0084](../03%20Decisions/0084-rust-platform-modular-monolith-and-dependency-boundaries.md), [0120](../03%20Decisions/0120-use-sqlx-migrations-with-service-private-histories.md).
2. A state change, its journal entry and its outgoing message are one transaction [0106](../03%20Decisions/0106-event-integration-is-broker-neutral-and-outbox-backed.md).
3. A receipt is sent after the commit, never before.
4. A missing or changed Evidence makes an Approval invalid.
5. Reads and writes check the Project's scope on the server, whatever the client shows.

## Done when

P1 to P3 pass their gates and I2 shows a dispatch, a lost connection, a replay and a revocation with a real Runtime.

## Risks

- Issues M3 to M10 in `amaru` were written for a Go Platform that also executes. They need the split described in [Delivery order](../07%20Delivery/Delivery%20order.md).
- The security review of enrollment and key handling is not done [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md).

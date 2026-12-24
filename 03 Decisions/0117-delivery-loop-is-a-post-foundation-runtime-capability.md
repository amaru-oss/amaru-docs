---
title: Delivery Loop is a post-foundation capability with Platform governance and Runtime control
type: adr
status: accepted
owner: Runtime
products: ["platform", "runtime"]
date: 2026-12-21
deciders: Ricardo Lüders
reconciliation: preserve
source: amaru@511de5295c202ebe12028f729f0bb59748f6c912:docs/architecture/adr/0117-delivery-loop-is-a-post-foundation-runtime-capability.md
---

# 0117. Delivery Loop is a post-foundation capability with Platform governance and Runtime control

## Decision

- Delivery Loop is not required for the first usable Platform or standalone Runtime release. It is a later capability built only after ordinary Work/Execution dispatch, durable report handoff, Policy/Approval and recovery semantics are implemented and proven.
- Platform owns WorkPackage opt-in, sponsor, Policy/Approval, immutable governance decision history and the authorized desired control state.
- Runtime owns the Delivery Loop controller, per-item phases, scheduling, retries, restart recovery, side-effect coordination and actual applied state. Platform must never become the loop scheduler or infer applied state from its own command request.
- Enable/pause/resume/cancel are idempotent versioned commands bound to WorkPackage ID/version, sponsor, Policy revision, Authorization Context, command ID and expiry. Runtime acknowledges requested versus applied state separately and emits ordered reports with source stream identity and sequence.
- Runtime restart/recovery counters and attempt/restart ceilings are durable Runtime state and are bound to an immutable, versioned Policy snapshot/digest. Platform stores a governance projection with command, acknowledgement and report provenance.
- Conflicting WorkPackage versions fail with an explicit conflict; stale commands are rejected. Cancellation is a request until Runtime acknowledges and reaches a terminal applied state.
- Delivery Loop events are projected into the public Project journal only through the allowlisted mapping in ADR-0114.

## Consequences

Do not build the DeliveryLoopLedger write/control family during the foundation milestones. Preserve existing read schemas as provisional and do not claim they represent an implemented controller. Before Delivery Loop implementation, add the WorkPackage opt-in, command/ack/report schemas and replay/recovery conformance fixtures as one dedicated cross-service milestone.

## Approval

Accepted by: Ricardo Lüders on 2026-12-21 under the delegated architecture process.

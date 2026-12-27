---
title: Schedule tickets on worker slots
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Scheduling
disposition: adapt
current_owner: Amaru Light, scheduler module
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["cli amaru drain", "setting DaemonSettings.max_parallel"]
issues: ["amaru-light#311", "amaru-light#330", "amaru-light#386", "amaru-light#392", "amaru-light#462"]
---

# Schedule tickets on worker slots

## What it does

Decides which ticket works next and keeps heavy work within the machine's limits.

## Evidence

- [`src/scheduler/slots.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/scheduler/slots.rs): `Slots`, `acquire`, `outranked`
- [`src/scheduler/run.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/scheduler/run.rs): `dispatch`, `resting`
- [`src/scheduler/maintain.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/scheduler/maintain.rs): `maintain`
- [`src/scheduler/sign_in.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/scheduler/sign_in.rs): `can_work`

## Current behavior

At most 4 slots. The ticket nearest to done goes first, and waiting raises the rank every 20 minutes, up to the rank of the checks. No work is taken for an agent that is signed out. `drain` works until nothing is left and stops.

## Rationale

Order by step gets work finished instead of started.

## Dependencies

Store, project checks.

## Migration impact

A slot becomes capacity of a Host. Placement looks at Capability, resources and account. The rank rule stays. The limit of 4 goes, because capacity is declared.

## Regression plan

Port `a_review_round_gets_the_slot_before_a_new_ticket` and `an_unblocked_ticket_that_waits_for_a_slot_asks_nobody`. Add starvation and two-Host cases.

## Acceptance gate

With more work than capacity, every ticket ends and near-done work goes first.

---
title: Take work from another repository
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Intake
disposition: preserve
current_owner: Amaru Light, amaru-forge
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: ["prompt test", "setting ProjectSettings.tickets_from", "setting ProjectSettings.tickets_work"]
issues: ["amaru-light#403"]
---

# Take work from another repository

## What it does

Works on issues of one GitHub repository and opens the pull request in another, to write tests or to implement.

## Evidence

- [`forge/src/provider.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/forge/src/provider.rs): `ExternalIssues`
- [`src/settings.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/settings.rs): `TicketsWork`, `tests_for`
- [`src/lifecycle/turn.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/src/lifecycle/turn.rs): `tested_repo`

## Current behavior

`tickets_work: tests` writes tests, closes nothing and outlives the issue. `implement` closes the issue on merge and ends with it.

## Rationale

Used by projects with a separate test repository.

## Dependencies

Issue tracker interface, publishing.

## Migration impact

Same settings, stored in the target project record.

## Regression plan

Port `implements_an_issue_of_another_repository`. Add one for `tests`: the unit tests cover it, but `tests/serve.rs` has no scenario with that name.

## Acceptance gate

Both kinds of work pass end to end.

---
title: Stand-in GitHub, Jira and agent for tests
type: capability
status: active
owner: Runtime
products: ["runtime"]
workflow: Quality
disposition: preserve
current_owner: Amaru Light, simhub crate
target_owner: Runtime
evidence_commit: amaru-light@db1ac39c652dc33641d956cfd8239a6607856164
covers: []
issues: ["amaru-light#243", "amaru-light#278"]
---

# Stand-in GitHub, Jira and agent for tests

## What it does

Plays GitHub, Jira, Wanaku and an agent, so that whole tickets run in tests.

## Evidence

- [`simhub/src/lib.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/simhub/src/lib.rs): `Simhub`
- [`simhub/src/model.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/simhub/src/model.rs)
- [`tests/serve.rs`](https://github.com/amaru-oss/amaru-light/blob/db1ac39c652dc33641d956cfd8239a6607856164/tests/serve.rs)

## Current behavior

75 scenarios drive the real `amaru serve`. It can fail on purpose, and it counts requests.

## Rationale

The scenarios are the best description of what Light does. They decide whether the target can take over.

## Dependencies

None at run time.

## Migration impact

Simhub moves to the target repository. Scenarios are ported against the new API and keep their names, so that progress can be counted.

## Regression plan

Run ported scenarios against both products while both exist.

## Acceptance gate

Each of the 75 scenarios is ported, or listed with the reason why it no longer applies.

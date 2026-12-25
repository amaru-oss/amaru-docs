---
title: Contracts
type: contract
status: active
owner: Contracts
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Contracts

The wire contract is in [`amaru/packages/contracts`](https://github.com/amaru-oss/amaru/tree/main/packages/contracts). This note says what is there and where its meaning is explained. The parts of M0 are in pull requests that are not merged yet.

| Part | Files | Pull request | Meaning |
|---|---|---|---|
| Platform HTTP | `openapi/openapi.yaml` | main, [#605](https://github.com/amaru-oss/amaru/pull/605) | [0105](../03%20Decisions/0105-openapi-is-the-canonical-contract-for-http-apis.md), [0133](../03%20Decisions/0133-each-product-has-its-own-http-contract-and-the-host-has-none.md) |
| Runtime HTTP | `openapi/runtime.yaml` | [#603](https://github.com/amaru-oss/amaru/pull/603), [#605](https://github.com/amaru-oss/amaru/pull/605) | [Route map](../05%20Light%20Inventory/Route%20map.md) |
| Brain HTTP | `openapi/brain.yaml`, `schemas/brain` | [#603](https://github.com/amaru-oss/amaru/pull/603) | [0121](../03%20Decisions/0121-brain-owns-external-inference-providers.md) |
| Workflow graph | `schemas/WorkflowGraph.json` | [#603](https://github.com/amaru-oss/amaru/pull/603) | [0136](../03%20Decisions/0136-the-runtime-workflow-graph-is-the-one-workflow-definition-format.md) |
| Machine identity | `schemas/identity`, `vectors` | [#604](https://github.com/amaru-oss/amaru/pull/604) | [0096](../03%20Decisions/0096-machine-identity-enrollment-and-proof-of-possession.md), [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md), [0134](../03%20Decisions/0134-amaru-signatures-cover-a-domain-separated-byte-string.md) |
| Platform and Runtime | `proto/amaru/control/v1` | [#605](https://github.com/amaru-oss/amaru/pull/605) | [0113](../03%20Decisions/0113-platform-runtime-transport-uses-outbound-mutual-tls-grpc.md) |
| Runtime and Host | `proto/amaru/worker/v2` | [#605](https://github.com/amaru-oss/amaru/pull/605) | [0029](../03%20Decisions/0029-worker-protocol-over-websocket-and-protobuf.md), [0094](../03%20Decisions/0094-worker-v2-carries-scoped-assignment-authority.md), [0110](../03%20Decisions/0110-standalone-runtime-issues-bounded-assignment-authority-to-remote-workers.md), [Worker protocol](WORKER_PROTOCOL.md) |
| Artifact bytes | `schemas/artifact` | [#605](https://github.com/amaru-oss/amaru/pull/605) | [0131](../03%20Decisions/0131-artifact-bytes-move-in-resumable-https-transfer-sessions.md) |
| Reports and events | `schemas/report`, `event-projection.json` | [#606](https://github.com/amaru-oss/amaru/pull/606) | [0111](../03%20Decisions/0111-evidence-uses-a-dedicated-redacted-execution-projection.md), [0114](../03%20Decisions/0114-runtime-source-events-use-an-allowlisted-platform-projection.md), [0135](../03%20Decisions/0135-runtime-reports-carry-no-text-that-a-person-or-a-model-wrote.md) |
| Behavior | `conformance.json` | all four | Below |

The [boundary catalog](CONTRACT_BOUNDARY_CATALOG.md), [envelope design](CROSS_PRODUCT_CONTRACT_DESIGN.md) and [versioning](CONTRACT_VERSIONING.md) describe the state before these pull requests. Read them for background.

## Rules for every message

1. JSON is validated against its schema before anything else is done with it.
2. Unknown fields are refused where a message carries authority, and ignored where it only informs [0132](../03%20Decisions/0132-receivers-handle-unknown-fields-enum-values-and-versions-in-one-fixed-way.md).
3. A command has an `idempotencyKey`. The same key with other content is a conflict.
4. A change of a stored record names the `expectedRevision`.
5. No secret and no storage address in a body, except the few fields made for a one-time code or a transfer credential. Those are never logged.

## What a schema cannot prove

`conformance.json` lists 71 cases with stable ids: `ID` identity, `LK` links and Leases, `AR` artifacts, `RP` reports and `EV` events. A service quotes the id in the test that proves the case. No service does this yet, so none of these cases is proven.

## Missing

| Gap | Blocks | Issue |
|---|---|---|
| `WorkflowSnapshot` cannot carry `WorkflowGraph` | Managed workflows (I2) | amaru #597 |
| No check for breaking changes in OpenAPI and JSON Schema | First stable release of an API | amaru #597 |
| No Rust types or client | R1 can start; needed for its API | amaru #597 |
| Signature vector has flat ASCII payloads only | First signer in P3 or R2 | amaru #598 |
| Security review of enrollment | Production use of a Host or Platform | amaru #598 |

---
title: Each product has its own HTTP contract and the Host has none
type: adr
status: accepted
owner: Contracts
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
related: ["0105", "0112", "0121", "0131"]
---

# 0133. Each product has its own HTTP contract and the Host has none

## Context

[ADR-0105](0105-openapi-is-the-canonical-contract-for-http-apis.md) makes OpenAPI 3.1 the contract for every supported HTTP API. Only the Platform has a document. Amaru Light serves about 116 operations under `/api` without one, and [ADR-0112](0112-greenfield-rewrites-do-not-inherit-legacy-compatibility-obligations.md) allows breaking changes to them.

## Decision

1. `packages/contracts/openapi` holds one document per product: `openapi.yaml` for the Platform (its name stays, tools depend on it), `runtime.yaml` and `brain.yaml`.
2. The Runtime API is a new `/v1`, written contract first. It uses the target words (Execution, Agent Driver) and not Light's (`run`, `runtime`). Light's `/api` stays as it is until the Console moves, and is not a public contract.
3. Every operation says who may call it (`x-audience`), whether it is stable (`x-stability`) and which milestone serves it (`x-milestone`). Everything is `experimental` until a service passes the route check for it.
4. The Environment Host has **no HTTP API**. It connects out to Runtime. Status and diagnostics come from its command line and through Runtime.
5. The artifact transfer operations of [ADR-0131](0131-artifact-bytes-move-in-resumable-https-transfer-sessions.md) appear in the Platform and Runtime documents with the same schemas.
6. The Brain has one advisory operation plus health. It never has an operation that starts, approves or changes work.
7. Generated TypeScript and Rust clients come from these documents. Hand-written copies of their types are not allowed.

## Consequences

- The route check that exists for the Platform also works for Runtime and Brain.
- The Console can be written against `runtime.yaml` before the Rust API is complete.
- Every Light route needs a place in the new API or a recorded reason to drop it. The capability notes hold that mapping.

## Migration impact

Light's API has no promised external users. The Console and the `amaru` command line move with the server.

## Alternatives considered

- **Describe Light's `/api` as the Runtime contract.** Rejected: it would freeze words that [ADR-0112](0112-greenfield-rewrites-do-not-inherit-legacy-compatibility-obligations.md) and `amaru-light` issue 431 want to change.
- **One document for all products.** Rejected: it couples releases of independent products.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

---
title: Contracts and SDKs
type: product
status: active
owner: Contracts
products: ["contracts"]
---

# Contracts and SDKs

## Purpose

Contracts says what the products exchange, exactly enough that two teams can build both sides without talking.

## What it holds

In [`amaru/packages/contracts`](https://github.com/amaru-oss/amaru/tree/main/packages/contracts):

- JSON Schemas, three OpenAPI documents and two Protobuf packages;
- fixtures that must pass and fixtures that must fail, with the reason;
- a signature vector;
- conformance cases: behavior no schema can prove, with the products that must test it.

`packages/sdk` has TypeScript types generated from them. A Rust client does not exist yet.

## What it does not do

It has no business rules and no service code. The Go and TypeScript validators prove the fixtures. They are not libraries for production.

## Rules it must keep

1. One definition per message. An SDK is generated and never defines its own.
2. A released major only gains optional parts [0025](../03%20Decisions/0025-api-and-protocol-versioning-policy.md). Unknown parts are handled as [0132](../03%20Decisions/0132-receivers-handle-unknown-fields-enum-values-and-versions-in-one-fixed-way.md) says.
3. Each change has a fixture that fails without it.
4. No field for a secret, a storage address or free text in a report.
5. Products share these files and nothing else: no database, no library with rules inside.

## Done when

M0: every boundary has a contract and its fixtures run in CI. See [Contracts](../04%20Contracts/Contracts.md) for what is there and what is missing.

## Risks

- The contracts have no implementation yet. The first Rust implementation of each will find mistakes, so none is declared stable before a service passes its conformance cases.

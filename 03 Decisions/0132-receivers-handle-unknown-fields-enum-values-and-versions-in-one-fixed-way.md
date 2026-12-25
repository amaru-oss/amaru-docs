---
title: Receivers handle unknown fields, enum values and versions in one fixed way
type: adr
status: accepted
owner: Contracts
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
related: ["0025", "0094", "0110", "0114"]
---

# 0132. Receivers handle unknown fields, enum values and versions in one fixed way

## Context

[ADR-0025](0025-api-and-protocol-versioning-policy.md) says additive changes are allowed and that clients ignore unknown fields. Signed and authority-bearing messages cannot do that safely: an ignored field may be a restriction the receiver should have enforced. The open question for Worker v2 was the same one.

## Decision

Every contract belongs to one of two classes, and its schema shows which.

| Case | Authority class | Observation class |
|---|---|---|
| Members | Signed envelopes, Dispatch, Assignment, proofs, grants, trust, commands | API responses, client events, health, usage, capability lists |
| Unknown field | Reject the message | Ignore the field, keep the rest |
| Unknown enum value | Reject the message | Treat as `unknown`, never as a known value |
| Unknown `oneof` body or message type | Reject with `unsupported`, keep the session | Skip |
| Unknown major version | Reject | Reject |
| Missing required field | Reject | Reject |

1. JSON Schema shows the authority class with `additionalProperties: false`. A new field there needs a new `schemaVersion`.
2. Protobuf decoders must expose unknown fields. In the authority class, an unknown field anywhere in the message rejects it. A new authority field needs a new protocol major, or a version negotiated at the handshake.
3. An enum's zero value means "not set" and is invalid in the authority class.
4. API responses may have `additionalProperties: false` in the published schema. That describes what a server sends. Generated clients must still ignore unknown fields.
5. Source Events and reports from Runtime have their own rule: an unknown type or version is quarantined, not dropped or shown ([ADR-0114](0114-runtime-source-events-use-an-allowlisted-platform-projection.md)).
6. Worker v2 keeps `inputs_json` as bytes: the exact UTF-8 bytes that `inputs_digest` covers. A `Struct` would lose number precision and the byte identity.

## Consequences

- Sender and receiver must agree on a version before a new restriction can be used. Runtime does not send an Assignment to a Host that did not offer its protocol version.
- Rust needs a decoder that keeps unknown fields. `prost` drops them, so the implementer must check descriptors or use a library that keeps them. A conformance fixture covers this.

## Migration impact

Worker v1 is unchanged. Existing schemas already use `additionalProperties: false` for signed envelopes.

## Alternatives considered

- **Ignore unknown fields everywhere.** Rejected: a Host could run work while ignoring a new limit.
- **Reject everywhere.** Rejected: every added response field would break older clients.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

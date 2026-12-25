---
title: Amaru signatures cover a domain-separated byte string
type: adr
status: accepted
owner: Contracts
products: ["brain", "contracts", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
---

# 0134. Amaru signatures cover a domain-separated byte string

## Context

[ADR-0092](0092-platform-authorization-contexts-use-ed25519-and-revocable-records.md) asks that a signature covers the envelope type, version, canonicalization and key id besides the payload. It does not say in which bytes. Two implementations could each be right and still not verify each other.

## Decision

The signing input is these parts, joined by one newline byte (0x0A):

```text
amaru-signature-v1
<envelopeType>
<schemaVersion, decimal>
RFC8785
<keyId>
<payload as RFC 8785 bytes>
```

1. The signature is Ed25519 over exactly these bytes, without hashing them first.
2. The first line is the domain. Another layout gets another domain.
3. No header part may contain a newline. The schemas already forbid it. The payload comes last, so its bytes need no escape.
4. A verifier builds the input from the envelope it received and from the expected type. It never takes the input from the sender.
5. `packages/contracts/vectors/signatures.json` holds the test vector. Every implementation runs it.

## Consequences

- A proof for one purpose cannot be used as a dispatch, because the type is part of the bytes.
- Each language needs an RFC 8785 library that passes the vector. The current vector has flat string payloads only. Numbers and non-ASCII keys must be added before the first signer is written.

## Migration impact

Nothing signs yet.

## Alternatives considered

- **JWS.** Rejected: it brings algorithm choice and header parsing that Amaru does not need.
- **Sign the whole envelope as JSON.** Rejected: the signature would be inside the document it covers.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

---
title: Machines enroll against a pinned authority and use short-lived certificates
type: adr
status: accepted
owner: Contracts
products: ["contracts", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
related: ["0092", "0095", "0096", "0110", "0113"]
---

# 0130. Machines enroll against a pinned authority and use short-lived certificates

## Context

[ADR-0096](0096-machine-identity-enrollment-and-proof-of-possession.md) requires a Host or Runtime to authenticate the enrollment authority before it sends a token, and [ADR-0113](0113-platform-runtime-transport-uses-outbound-mutual-tls-grpc.md) requires mutual TLS. Neither says how a machine that has never connected knows it reached the right server. [ADR-0092](0092-platform-authorization-contexts-use-ed25519-and-revocable-records.md), [ADR-0095](0095-platform-owns-runtime-registration-and-versioned-trust-projections.md) and [ADR-0096](0096-machine-identity-enrollment-and-proof-of-possession.md) also ask for finite times and leave the numbers open. Without both, no two implementations can agree.

## Decision

**Bootstrap.**

1. The operator who approves a registration gets an *enrollment bundle*, shown once: endpoint, authority instance ID, mode, subject kind and ID, one-time token, token expiry, and a server trust anchor.
2. The trust anchor is the SHA-256 digest of the public key (SPKI) of the certificate authority that signs the endpoint's certificate. The machine checks the chain to that key and the endpoint name **before** it sends anything. A public CA is not enough on its own.
3. The bundle reaches the machine by a channel the operator trusts. It is a secret until it is used or expires.

**Enrollment.**

4. The machine creates its Ed25519 key locally. It asks for a challenge, then sends the token and a proof with the enrollment purpose. The private key never leaves the machine.
5. On success the authority activates the key in one transaction with token and challenge consumption, and returns the trust anchors to keep.

**Operation.**

6. A managed Runtime gets a client certificate for the same Ed25519 key, signed by the Platform's machine CA. Its URI name holds the Platform instance and Runtime ID. The certificate opens the connection. The session proof of [ADR-0096](0096-machine-identity-enrollment-and-proof-of-possession.md) is still needed, bound to that TLS connection.
7. A Host uses server-authenticated TLS with the pinned Runtime anchor plus the session proof. It needs no client certificate, because its transport is WebSocket and the proof already binds key, connection and audience.
8. The proof binds the connection with the TLS exporter value (RFC 9266 `tls-exporter`). An implementation that cannot read the exporter refuses to connect.
9. The authority announces a new trust anchor at least one overlap period before it uses it. A machine that missed the change enrolls again.

**Times.** An operator may choose shorter values, never longer than the maximum.

| Parameter | Default | Maximum |
|---|---|---|
| Enrollment token | 1 hour | 24 hours |
| Challenge | 60 seconds | 5 minutes |
| Runtime client certificate | 24 hours, renewed at half | 7 days |
| Machine key rotation overlap | 24 hours | 7 days |
| Trust anchor overlap | 30 days | 90 days |
| Trust projection freshness | 15 minutes | 1 hour |
| Authorization Context lifetime | 15 minutes | 1 hour |
| Artifact grant | 15 minutes | 1 hour |
| Accepted clock skew | 30 seconds | 2 minutes |
| Offline grace for new consequential work | none | none |

Work already authorized may finish inside its own Lease and expiry. When freshness ends, new sessions and Assignments stop.

## Consequences

- Contracts can state exact fields and negative fixtures for wrong anchor, wrong purpose, expired challenge and cross-mode proof.
- The Platform needs a machine CA whose key is held apart from the signing key of Authorization Contexts.
- Rust's `rustls` supports Ed25519 certificates and exporter values. A proxy that ends TLS in front of Platform or Runtime breaks the binding, so machine endpoints need TLS passthrough. Operators must be told.
- **To review before production:** a security review of these numbers and a fault test of each limit. They are design defaults, not measured values.

## Migration impact

None. No released product enrolls machines yet.

## Alternatives considered

- **Trust on first use.** Rejected: it gives the token to whoever answers first.
- **Public web CA only.** Rejected: standalone Runtimes often have no public name, and any public CA could issue for the endpoint.
- **Client certificates for Hosts too.** Deferred: a second credential for the same key adds rotation work and no authority.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

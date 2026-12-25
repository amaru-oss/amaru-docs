---
title: Artifact bytes move in resumable HTTPS transfer sessions
type: adr
status: accepted
owner: Contracts
products: ["contracts", "host", "platform", "runtime"]
date: 2026-12-24
deciders: Claude Code under the product owner's delegation
related: ["0017", "0029", "0113"]
---

# 0131. Artifact bytes move in resumable HTTPS transfer sessions

## Context

Artifact grants exist as schemas, but nothing says how bytes move. [ADR-0113](0113-platform-runtime-transport-uses-outbound-mutual-tls-grpc.md) asks for separate, resumable HTTPS with scoped capabilities, and [ADR-0029](0029-worker-protocol-over-websocket-and-protobuf.md) for a separate resumable HTTP transfer between Host and Runtime.

## Decision

1. Both links use the same HTTP operations. The Platform serves them to a managed Runtime. Runtime serves them to its Hosts. A Host never talks to the Platform.

| Operation | Meaning |
|---|---|
| `POST /artifact-transfers` | Open a session from a grant. The same `uploadId` returns the same session. |
| `GET /artifact-transfers/{transferId}` | State and `receivedBytes`, to resume. |
| `PUT /artifact-transfers/{transferId}/chunks/{offset}` | One chunk with its own SHA-256 digest. |
| `POST /artifact-transfers/{transferId}/complete` | Check the size and digest of the whole object, then commit. |
| `DELETE /artifact-transfers/{transferId}` | Abandon. |
| `GET /artifact-reads/{grantId}` | Read one object, with `Range`. |

2. Chunks are sent in order. A chunk whose offset is `receivedBytes` is accepted. One that was already received with the same digest succeeds again without effect. Any other offset or digest is a conflict.
3. A chunk is at most 8 MiB, and an object at most the size in its grant. The receiver stops reading at the limit.
4. The caller uses its machine identity, and the grant ID names the permission. A grant works only for the machine, attempt, digest, size and media type it names. Nothing in a payload is a storage URL, a signed URL or a storage credential.
5. Bytes become visible only after `complete` has verified them. Then the receiver stores the blob before it answers.
6. The result report names the upload. The Platform creates the Artifact version when it ingests the report, not when bytes arrive.
7. A session ends with its grant. Unfinished bytes are deleted within 24 hours. So are complete objects that no accepted report names within 7 days.
8. Revoked authority or a lost Lease stops new chunks and `complete`.

## Consequences

- A lost connection costs at most one chunk.
- An untrusted Host claim about a digest never becomes an Artifact without a check.
- The standalone Runtime uses the same operations with its own storage and no Platform.

## Migration impact

None. Amaru Light stores no build artifacts today. The Worker protocol's `OutputRef.upload_ref` holds the `transferId`.

## Alternatives considered

- **Frames in the control stream.** Rejected by [ADR-0113](0113-platform-runtime-transport-uses-outbound-mutual-tls-grpc.md): large bodies would block commands and heartbeats.
- **Presigned object-store URLs.** Rejected: they are bearer secrets that outlive revocation.
- **The IETF resumable upload draft.** Not chosen: it is still a draft and does not cover grants. Its offset model is the same, so a later change would be small.

## Approval

Decided by Claude Code under the product owner's delegation: the implementation-readiness mission and the plan approved on 2026-12-24 ("Everything else I decide and document"). The owner confirms it by merging the pull request that adds this note; until then, treat it as reviewable.

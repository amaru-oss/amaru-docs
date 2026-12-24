---
title: Architecture
type: architecture
status: active
owner: Architecture
products: ["brain", "contracts", "experience", "host", "platform", "runtime"]
---

# Architecture

This is the short, current description. The [target architecture](ECOSYSTEM_TARGET_ARCHITECTURE.md) has the reasoning behind it, and the [decisions](../03%20Decisions/Index.md) win when texts differ. None of it is built, except what [Amaru Light](../08%20Engineering/amaru-light/architecture.md) does today.

## Topology

```mermaid
flowchart LR
  person([Person]) --> console[Runtime Console]
  person --> web[Platform web client]
  console -->|HTTPS| runtime[Runtime]
  web -->|HTTPS| platform[Platform]
  runtime -->|gRPC, mutual TLS| platform
  runtime -->|HTTPS| brain[Brain]
  host[Environment Host] -->|WebSocket| runtime
  runtime --> forge[(Forge)]
  runtime --- rdb[(SQLite or PostgreSQL)]
  platform --- pdb[(PostgreSQL)]
  platform --- blobs[(Artifacts)]
```

An arrow starts at the side that opens the connection. Runtime opens the one to the Platform and the Host opens the one to Runtime, so neither needs an open port on the user's machine. Everything except Runtime and its database is optional.

## Who may do what

| Kind of authority | Comes from | Limits |
|---|---|---|
| Start managed work | `ExecutionDispatch`, signed by the Platform | One Runtime, one plan, fixed inputs, expiry, used once |
| Start standalone work | Runtime's local operator, schedule or intake | One installation |
| Run a Step | Assignment with a Lease | One Host, attempt, Capability and set of resources |
| Go on after a gate | Decision bound to a digest of the Evidence | That occurrence only |
| Move bytes | Grant for one object and one machine | Minutes |

A certificate, a session, a grant id, an agent's request and Brain's advice are never authority. Decisions: [0078](../03%20Decisions/0078-platform-issued-bounded-authorization-context.md), [0092](../03%20Decisions/0092-platform-authorization-contexts-use-ed25519-and-revocable-records.md), [0093](../03%20Decisions/0093-platform-work-dispatch-binds-immutable-execution-inputs.md), [0094](../03%20Decisions/0094-worker-v2-carries-scoped-assignment-authority.md), [0097](../03%20Decisions/0097-execution-dispatch-is-the-sole-platform-runtime-authority.md), [0110](../03%20Decisions/0110-standalone-runtime-issues-bounded-assignment-authority-to-remote-workers.md).

## Trust

1. A machine enrolls once with a one-time code and proves that it has its key. The bundle it gets from a person carries the pinned key of the other side [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md).
2. Each session starts with a new proof for one purpose, bound to the TLS connection. The six purposes are in `identity/MachinePurpose.json`.
3. The Platform sends managed Runtimes a signed trust snapshot and numbered changes. After a gap, or when the snapshot is too old, Runtime takes no new managed work [0095](../03%20Decisions/0095-platform-owns-runtime-registration-and-versioned-trust-projections.md).
4. Revocation stops new work at once and running work at the next check of its authority.
5. A signature covers its type and purpose [0134](../03%20Decisions/0134-amaru-signatures-cover-a-domain-separated-byte-string.md).

## Life of an Execution

```mermaid
stateDiagram-v2
  [*] --> queued
  queued --> running
  running --> waiting: approval, input, capacity
  waiting --> running
  running --> succeeded
  running --> failed
  queued --> cancelled
  running --> cancelled
  waiting --> cancelled
```

- The workflow graph, settings, agent and inputs are pinned by digest when the Execution starts.
- Each Step has attempts. An attempt runs under one Lease with a fencing number that only rises.
- A result under an old number is recorded and changes nothing [0044](../03%20Decisions/0044-restart-semantics-clarifications-from-the-m1-spike.md).
- After a restart, an attempt that may have had an effect is not repeated by itself. Its Step waits for a person, unless the Capability says that repeating is safe [0042](../03%20Decisions/0042-durable-execution-with-explicit-restart-semantics.md).

## From dispatch to record

```mermaid
sequenceDiagram
  participant P as Platform
  participant R as Runtime
  participant H as Host
  R->>P: connect, prove identity
  P->>R: Command: signed dispatch
  R->>R: verify, store dispatch and Execution
  R->>P: CommandResult: accepted
  R->>H: Assignment, Lease
  H->>R: AttemptStarted, events, result
  R->>R: store result, state and report in one transaction
  R->>P: Report
  P->>P: store facts, Evidence and receipt in one transaction
  P->>R: Receipt
  R->>R: delete report from the outbox
```

If either side stops at any arrow, the message is sent again and has no second effect. Each message has an identity that the receiver remembers.

## Four sequences that must stay apart

| Number | Counts | Given by |
|---|---|---|
| `message_id` | Messages in one session | Each sender |
| `executionSequence` | Events of one Execution | Runtime |
| `sourceSequence` | Reports of one Execution's stream | Runtime |
| Project cursor | Entries of one Project's journal | Platform |

None is calculated from another [0098](../03%20Decisions/0098-platform-project-journal-ingests-runtime-facts.md), [0100](../03%20Decisions/0100-runtime-result-report-streams-are-partitioned-per-execution.md).

## Events

Runtime keeps a detailed local history that never leaves it. For the Platform it writes events from a closed list with no free text. The Platform turns them into public events with `event-projection.json`. What it does not know it sets aside, without its data, and goes on [0114](../03%20Decisions/0114-runtime-source-events-use-an-allowlisted-platform-projection.md), [0135](../03%20Decisions/0135-runtime-reports-carry-no-text-that-a-person-or-a-model-wrote.md).

## Artifacts

Bytes travel over HTTPS in chunks, apart from the control connection. An object is visible only when all its bytes match the digest [0131](../03%20Decisions/0131-artifact-bytes-move-in-resumable-https-transfer-sessions.md). In managed mode a Host uploads to Runtime and Runtime to the Platform.

## Isolation

- A container per Assignment. Rootless Podman is the reference.
- Mounted: the Assignment's workspace, and the files of one agent account when it needs one.
- Not there: the engine's socket, other workspaces, the forge's push credential, secrets the Assignment does not name.
- Network access is one of none, restricted or outbound, and the Assignment says which.
- The Host reports what it applied. Weaker than asked means the attempt ends [0057](../03%20Decisions/0057-confine-agent-writes-to-the-worktree-with-landlock-in-a-launch-helper.md), [0109](../03%20Decisions/0109-runtime-standalone-and-podman-first-environment-workers.md).

## Storage

| Product | Database | Rule |
|---|---|---|
| Runtime | SQLite, or PostgreSQL by choice | Both pass the same tests |
| Platform | PostgreSQL | |
| Brain | None required in the foundation | Must work without one |
| Host | Small local state | Can be deleted; Runtime recovers |

No product reads another's database. Each has its own SQLx migrations [0108](../03%20Decisions/0108-runtime-supports-first-class-sqlite-and-optional-postgresql.md), [0120](../03%20Decisions/0120-use-sqlx-migrations-with-service-private-histories.md).

## When something is missing

| Missing | What happens |
|---|---|
| Brain | Defaults apply |
| Platform | Accepted work goes on until its authority ends. Reports wait. No new managed work |
| Host | Its Leases end. Steps wait, or go to another Host when that is safe |
| Container engine | Runtime starts, explains, and refuses work |
| Forge | Work goes on up to the next forge call, then waits and retries |
| Disk space | No new work. The outbox is never dropped |

## What is not decided

- Containers for GUI work on Windows.
- How Runtime starts containers when it runs in one.
- Numbers for freshness and expiry are defaults without a security review [0130](../03%20Decisions/0130-machines-enroll-against-a-pinned-authority-and-use-short-lived-certificates.md).
- Plugins, Delivery Loop, audit export and an asset library come after the foundation [0115](../03%20Decisions/0115-governance-audit-remains-platform-owned-and-internal-until-read-contract.md), [0116](../03%20Decisions/0116-plugin-execution-is-gated-by-versioned-host-authority-contracts.md), [0117](../03%20Decisions/0117-delivery-loop-is-a-post-foundation-runtime-capability.md), [0118](../03%20Decisions/0118-authored-binary-assets-remain-outside-the-initial-artifact-lifecycle.md).
